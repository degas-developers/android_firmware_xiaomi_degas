"""Tests for pure-Python Android sparse & LP metadata streaming extraction."""

from __future__ import annotations

import struct
from pathlib import Path

from scripts.lib.sparse_lp import (
    CHUNK_DONT_CARE,
    CHUNK_FILL,
    CHUNK_RAW,
    LP_GEOMETRY_MAGIC,
    LP_GEOMETRY_OFFSET,
    LP_METADATA_MAGIC,
    LP_PRIMARY_METADATA_OFFSET,
    SPARSE_MAGIC,
    inspect_super_lp,
    parse_lp_metadata,
    stream_extract_super_partitions,
)


def _build_synthetic_raw_super() -> tuple[bytes, bytes, bytes]:
    """Construct a minimal raw `super.img` with two logical partitions (`system_a`, `vendor_a`)."""
    blk_sz = 4096
    sys_payload = b"SYS_PAYLOAD_" + b"\x11" * (blk_sz * 2 - 12)
    ven_payload = b"VEN_PAYLOAD_" + b"\x22" * (blk_sz - 12)

    # Place partitions starting at 1 MiB (sector 2048).
    sys_sector = 2048
    ven_sector = sys_sector + (len(sys_payload) // 512)
    total_size = (ven_sector * 512) + len(ven_payload)
    raw = bytearray(total_size)

    # LP Geometry (4096B at offset 4096).
    geo = bytearray(4096)
    struct.pack_into("<II", geo, 0, LP_GEOMETRY_MAGIC, 52)
    struct.pack_into("<III", geo, 40, 65536, 2, blk_sz)
    raw[LP_GEOMETRY_OFFSET : LP_GEOMETRY_OFFSET + 4096] = geo

    # Tables: 2 partitions, 2 extents, 1 group, 1 block device.
    group_rec = b"main_a".ljust(36, b"\0") + struct.pack("<IQ", 0, 1024 * 1024)
    bdev_rec = struct.pack("<QIIQ", 2048, 4096, 0, total_size) + b"super".ljust(36, b"\0")
    ext_sys = struct.pack("<QIQI", len(sys_payload) // 512, 0, sys_sector, 0)
    ext_ven = struct.pack("<QIQI", len(ven_payload) // 512, 0, ven_sector, 0)
    part_sys = b"system_a".ljust(36, b"\0") + struct.pack("<IIII", 1, 0, 1, 0)
    part_ven = b"vendor_a".ljust(36, b"\0") + struct.pack("<IIII", 1, 1, 1, 0)
    part_b = b"system_b".ljust(36, b"\0") + struct.pack("<IIII", 1, 0, 0, 0)

    p_bytes = part_sys + part_ven + part_b
    e_bytes = ext_sys + ext_ven
    g_bytes = group_rec
    b_bytes = bdev_rec

    p_off = 0
    e_off = len(p_bytes)
    g_off = e_off + len(e_bytes)
    b_off = g_off + len(g_bytes)
    tables = p_bytes + e_bytes + g_bytes + b_bytes

    hdr = bytearray(256)
    struct.pack_into("<IHHI", hdr, 0, LP_METADATA_MAGIC, 10, 2, 256)
    struct.pack_into("<I", hdr, 44, len(tables))
    struct.pack_into(
        "<12I",
        hdr,
        80,
        p_off,
        3,
        len(part_sys),
        e_off,
        2,
        len(ext_sys),
        g_off,
        1,
        len(group_rec),
        b_off,
        1,
        len(bdev_rec),
    )

    raw[LP_PRIMARY_METADATA_OFFSET : LP_PRIMARY_METADATA_OFFSET + 256] = hdr
    raw[LP_PRIMARY_METADATA_OFFSET + 256 : LP_PRIMARY_METADATA_OFFSET + 256 + len(tables)] = tables

    raw[sys_sector * 512 : sys_sector * 512 + len(sys_payload)] = sys_payload
    raw[ven_sector * 512 : ven_sector * 512 + len(ven_payload)] = ven_payload
    return bytes(raw), sys_payload, ven_payload


def _to_sparse(raw: bytes, blk_sz: int = 4096) -> bytes:
    """Encode raw image into Android sparse format exercising RAW, FILL, and DONT_CARE."""
    assert len(raw) % blk_sz == 0
    total_blks = len(raw) // blk_sz
    chunks: list[bytes] = []
    idx = 0
    while idx < total_blks:
        block = raw[idx * blk_sz : (idx + 1) * blk_sz]
        if block == b"\0" * blk_sz:
            run = 1
            while (
                idx + run < total_blks
                and raw[(idx + run) * blk_sz : (idx + run + 1) * blk_sz] == b"\0" * blk_sz
            ):
                run += 1
            chunks.append(struct.pack("<HHII", CHUNK_DONT_CARE, 0, run, 12))
            idx += run
        elif block == block[:4] * (blk_sz // 4):
            chunks.append(struct.pack("<HHII", CHUNK_FILL, 0, 1, 16) + block[:4])
            idx += 1
        else:
            chunks.append(struct.pack("<HHII", CHUNK_RAW, 0, 1, 12 + blk_sz) + block)
            idx += 1

    fhdr = struct.pack("<IHHHHIIII", SPARSE_MAGIC, 1, 0, 28, 12, blk_sz, total_blks, len(chunks), 0)
    return fhdr + b"".join(chunks)


def test_parse_lp_and_stream_split_sparse_super(tmp_path: Path) -> None:
    raw, sys_payload, ven_payload = _build_synthetic_raw_super()
    parsed = parse_lp_metadata(raw)
    assert parsed["metadata_version"] == "10.2"
    assert set(parsed["partitions"]) == {"system_a", "vendor_a", "system_b"}

    sparse = _to_sparse(raw)
    mid = len(sparse) // 2
    p0 = tmp_path / "super.img.part00"
    p1 = tmp_path / "super.img.part01"
    p0.write_bytes(sparse[:mid])
    p1.write_bytes(sparse[mid:])

    inspected = inspect_super_lp([p0, p1])
    assert inspected["partitions"]["system_a"]["size_bytes"] == len(sys_payload)
    assert inspected["partitions"]["vendor_a"]["size_bytes"] == len(ven_payload)

    seen_callbacks: list[str] = []
    out_dir = tmp_path / "lp_out"
    res = stream_extract_super_partitions(
        [p0, p1],
        out_dir,
        slot_suffix="_a",
        on_partition=lambda name, _p, _m: seen_callbacks.append(name),
    )

    assert seen_callbacks == ["system", "vendor"]
    assert res["files"]["system"].read_bytes() == sys_payload
    assert res["files"]["vendor"].read_bytes() == ven_payload
    assert "system_b" not in res["lp"]["partitions"]


def test_stream_extract_raw_super_fallback(tmp_path: Path) -> None:
    raw, sys_payload, ven_payload = _build_synthetic_raw_super()
    raw_img = tmp_path / "super.img"
    raw_img.write_bytes(raw)

    res = stream_extract_super_partitions([raw_img], tmp_path / "raw_out", slot_suffix="_a")
    assert res["files"]["system"].read_bytes() == sys_payload
    assert res["files"]["vendor"].read_bytes() == ven_payload
