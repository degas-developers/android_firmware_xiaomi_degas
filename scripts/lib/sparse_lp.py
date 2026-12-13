"""Pure-Python streaming Android sparse image & logical partition (LP) extractor."""

from __future__ import annotations

import os
import struct
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

SPARSE_MAGIC = 0xED26FF3A
CHUNK_RAW = 0xCAC1
CHUNK_FILL = 0xCAC2
CHUNK_DONT_CARE = 0xCAC3
CHUNK_CRC32 = 0xCAC4

LP_GEOMETRY_MAGIC = 0x616C4467
LP_METADATA_MAGIC = 0x414C5030
LP_GEOMETRY_OFFSET = 4096
LP_PRIMARY_METADATA_OFFSET = 4096 + 4096 * 2
LP_SECTOR_SIZE = 512
DEFAULT_STREAM_CHUNK = 8 * 1024 * 1024


class PartStream:
    """Sequential file-like reader spanning multi-part `.partNN` files or a single image."""

    def __init__(self, paths: Sequence[Path]) -> None:
        if not paths:
            raise ValueError("No input files provided to PartStream")
        self._paths = [Path(p) for p in paths]
        self._idx = 0
        self._fh = self._paths[0].open("rb")

    def __enter__(self) -> PartStream:
        return self

    def __exit__(self, *_exc: object) -> None:
        self.close()

    def close(self) -> None:
        """Close the active underlying file handle."""
        if self._fh is not None:
            self._fh.close()
            self._fh = None

    def read(self, n: int) -> bytes:
        """Read up to `n` bytes seamlessly across part boundaries."""
        if n <= 0 or self._fh is None:
            return b""
        chunks: list[bytes] = []
        remaining = n
        while remaining > 0 and self._fh is not None:
            data = self._fh.read(remaining)
            if data:
                chunks.append(data)
                remaining -= len(data)
            else:
                self._fh.close()
                self._idx += 1
                if self._idx < len(self._paths):
                    self._fh = self._paths[self._idx].open("rb")
                else:
                    self._fh = None
        return b"".join(chunks)

    def skip(self, n: int) -> None:
        """Advance forward by `n` bytes without allocating large buffers."""
        remaining = n
        while remaining > 0 and self._fh is not None:
            cur = self._fh.tell()
            self._fh.seek(0, os.SEEK_END)
            end = self._fh.tell()
            avail = end - cur
            if remaining <= avail:
                self._fh.seek(cur + remaining, os.SEEK_SET)
                remaining = 0
            else:
                remaining -= avail
                self._fh.close()
                self._idx += 1
                if self._idx < len(self._paths):
                    self._fh = self._paths[self._idx].open("rb")
                else:
                    self._fh = None


def parse_lp_metadata(raw_head: bytes) -> dict[str, Any]:
    """Parse Android LP geometry and primary metadata from the first >=256 KiB of `super`."""
    if len(raw_head) < LP_PRIMARY_METADATA_OFFSET + 256:
        raise ValueError("Super header too small to contain LP metadata")

    geo = raw_head[LP_GEOMETRY_OFFSET : LP_GEOMETRY_OFFSET + 4096]
    geo_magic, geo_struct_size = struct.unpack("<II", geo[:8])
    if geo_magic != LP_GEOMETRY_MAGIC:
        raise ValueError(f"Invalid LP geometry magic: 0x{geo_magic:08x}")

    metadata_max_size, metadata_slot_count, logical_block_size = struct.unpack("<III", geo[40:52])

    meta_offset = LP_PRIMARY_METADATA_OFFSET
    hdr = raw_head[meta_offset : meta_offset + 256]
    meta_magic, major_ver, minor_ver, header_size = struct.unpack("<IHHI", hdr[:12])
    if meta_magic != LP_METADATA_MAGIC:
        raise ValueError(f"Invalid LP metadata magic: 0x{meta_magic:08x}")

    tables_size = struct.unpack("<I", hdr[44:48])[0]
    tables_start = meta_offset + header_size
    if len(raw_head) < tables_start + tables_size:
        raise ValueError("Super header truncated before end of LP metadata tables")

    (
        p_off,
        p_num,
        p_esz,
        e_off,
        e_num,
        e_esz,
        g_off,
        g_num,
        g_esz,
        b_off,
        b_num,
        b_esz,
    ) = struct.unpack("<12I", hdr[80:128])
    tables = raw_head[tables_start : tables_start + tables_size]

    groups: list[dict[str, Any]] = []
    for i in range(g_num):
        rec = tables[g_off + i * g_esz : g_off + (i + 1) * g_esz]
        name = rec[:36].split(b"\0", 1)[0].decode("ascii", errors="replace")
        flags, max_size = struct.unpack("<IQ", rec[36:48])
        groups.append({"name": name, "flags": flags, "max_size": max_size})

    block_devices: list[dict[str, Any]] = []
    for i in range(b_num):
        rec = tables[b_off + i * b_esz : b_off + (i + 1) * b_esz]
        first_sector, alignment, alignment_offset, dev_size = struct.unpack("<QIIQ", rec[:24])
        part_name = rec[24:60].split(b"\0", 1)[0].decode("ascii", errors="replace")
        block_devices.append(
            {
                "partition_name": part_name,
                "first_logical_sector": first_sector,
                "alignment": alignment,
                "alignment_offset": alignment_offset,
                "size_bytes": dev_size,
            }
        )

    extents: list[tuple[int, int, int, int]] = []
    for i in range(e_num):
        rec = tables[e_off + i * e_esz : e_off + (i + 1) * e_esz]
        num_sectors, target_type, target_data, target_source = struct.unpack("<QIQI", rec[:24])
        extents.append((num_sectors, target_type, target_data, target_source))

    partitions: dict[str, dict[str, Any]] = {}
    for i in range(p_num):
        rec = tables[p_off + i * p_esz : p_off + (i + 1) * p_esz]
        name = rec[:36].split(b"\0", 1)[0].decode("ascii", errors="replace")
        attrs, first_ext, num_exts, group_idx = struct.unpack("<IIII", rec[36:52])
        group_name = groups[group_idx]["name"] if group_idx < len(groups) else ""

        segments: list[tuple[int, int, int]] = []
        logical_off = 0
        for k in range(num_exts):
            num_sectors, target_type, target_data, _src = extents[first_ext + k]
            seg_len = num_sectors * LP_SECTOR_SIZE
            if target_type == 0:  # LP_TARGET_TYPE_LINEAR
                segments.append((logical_off, target_data * LP_SECTOR_SIZE, seg_len))
            logical_off += seg_len

        partitions[name] = {
            "name": name,
            "attributes": attrs,
            "group": group_name,
            "num_extents": num_exts,
            "size_bytes": logical_off,
            "segments": segments,
        }

    return {
        "geometry": {
            "struct_size": geo_struct_size,
            "metadata_max_size": metadata_max_size,
            "metadata_slot_count": metadata_slot_count,
            "logical_block_size": logical_block_size,
        },
        "metadata_version": f"{major_ver}.{minor_ver}",
        "groups": groups,
        "block_devices": block_devices,
        "partitions": partitions,
    }


def _select_partition_name(
    raw_name: str,
    *,
    slot_suffix: str,
    include_slotless: bool,
    want: set[str] | None,
) -> str | None:
    if slot_suffix and raw_name.endswith(slot_suffix):
        logical = raw_name[: -len(slot_suffix)]
    elif slot_suffix and (raw_name.endswith("_a") or raw_name.endswith("_b")):
        return None
    elif include_slotless:
        logical = raw_name
    else:
        return None

    if want is not None and raw_name not in want and logical not in want:
        return None
    return logical


def _head_bytes_needed() -> int:
    return 1024 * 1024


def inspect_super_lp(part_paths: Sequence[Path]) -> dict[str, Any]:
    """Read just the LP header of a sparse or raw `super.img` (without full extraction)."""
    want = _head_bytes_needed()
    with PartStream(part_paths) as stream:
        probe = stream.read(min(want, 64))
        if len(probe) < 28:
            raise ValueError("Super image is truncated")

        magic = struct.unpack("<I", probe[:4])[0]
        if magic != SPARSE_MAGIC:
            rest = stream.read(want - len(probe))
            return parse_lp_metadata(probe + rest)

        _magic, _maj, _min, fhs, chs, blk_sz, _total_blks, total_chunks, _ = struct.unpack(
            "<IHHHHIIII", probe[:28]
        )
        head = bytearray(probe[fhs:] if len(probe) > fhs else b"")
        if fhs > len(probe):
            stream.skip(fhs - len(probe))
            unsparse_buf = bytearray()
        else:
            unsparse_buf = bytearray()
            # Re-open cleanly to avoid partial chunk boundary offset math when fhs != 28.
        if head or fhs != 28:
            pass

    if magic == SPARSE_MAGIC:
        with PartStream(part_paths) as stream:
            hdr = stream.read(28)
            _m, _maj, _min, fhs, chs, blk_sz, _tb, total_chunks, _ = struct.unpack("<IHHHHIIII", hdr)
            if fhs > 28:
                stream.skip(fhs - 28)
            unsparse_buf = bytearray()
            for _ in range(total_chunks):
                if len(unsparse_buf) >= want:
                    break
                chdr = stream.read(chs)
                if len(chdr) < 12:
                    break
                ctype, _res, chunk_sz, total_sz = struct.unpack("<HHII", chdr[:12])
                out_len = chunk_sz * blk_sz
                payload_len = total_sz - chs
                if ctype == CHUNK_RAW:
                    need = min(payload_len, want - len(unsparse_buf))
                    unsparse_buf.extend(stream.read(need))
                    if payload_len > need:
                        stream.skip(payload_len - need)
                elif ctype == CHUNK_FILL:
                    fill_word = stream.read(4)
                    if payload_len > 4:
                        stream.skip(payload_len - 4)
                    need = min(out_len, want - len(unsparse_buf))
                    reps = (need + 3) // 4
                    unsparse_buf.extend((fill_word * reps)[:need])
                elif ctype == CHUNK_DONT_CARE:
                    if payload_len > 0:
                        stream.skip(payload_len)
                    need = min(out_len, want - len(unsparse_buf))
                    unsparse_buf.extend(b"\0" * need)
                else:
                    if payload_len > 0:
                        stream.skip(payload_len)
            return parse_lp_metadata(bytes(unsparse_buf))

    return {}


def stream_extract_super_partitions(
    part_paths: Sequence[Path],
    out_dir: Path,
    *,
    slot_suffix: str = "_a",
    include_slotless: bool = True,
    want: set[str] | None = None,
    on_partition: Callable[[str, Path, dict[str, Any]], None] | None = None,
) -> dict[str, Any]:
    """Stream sparse or raw `super.img` directly into logical partition images.

    If `on_partition` is provided, it is called as `(logical_name, img_path, meta)` once all
    logical partition images are written, allowing callers to process and unlink each file
    one at a time.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    head_limit = _head_bytes_needed()
    lp_meta: dict[str, Any] | None = None
    handles: dict[str, Any] = {}
    selected_meta: dict[str, dict[str, Any]] = {}
    targets: list[tuple[int, int, str, int]] = []
    out_paths: dict[str, Path] = {}

    def _init_lp(raw_head: bytes) -> None:
        nonlocal lp_meta
        lp_meta = parse_lp_metadata(raw_head)
        for raw_name, pmeta in lp_meta["partitions"].items():
            if pmeta["size_bytes"] <= 0 or not pmeta["segments"]:
                continue
            logical = _select_partition_name(
                raw_name,
                slot_suffix=slot_suffix,
                include_slotless=include_slotless,
                want=want,
            )
            if logical is None:
                continue
            img_path = out_dir / f"{logical}.img"
            fh = img_path.open("wb")
            fh.truncate(pmeta["size_bytes"])
            handles[logical] = fh
            out_paths[logical] = img_path
            selected_meta[logical] = {
                "raw_name": raw_name,
                "group": pmeta["group"],
                "size_bytes": pmeta["size_bytes"],
                "attributes": pmeta["attributes"],
            }
            for lo, po, seg_len in pmeta["segments"]:
                targets.append((po, po + seg_len, logical, lo))

    try:
        with PartStream(part_paths) as stream:
            first = stream.read(28)
            if len(first) < 28:
                raise ValueError("Super image is smaller than sparse header")
            magic = struct.unpack("<I", first[:4])[0]

            if magic != SPARSE_MAGIC:
                # Raw super image fallback.
                head_buf = bytearray(first)
                head_buf.extend(stream.read(head_limit - len(first)))
                _init_lp(bytes(head_buf))
                raw_pos = 0
                buf = bytes(head_buf)
                while buf:
                    a, b = raw_pos, raw_pos + len(buf)
                    for ps, pe, logical, lo in targets:
                        lo_i = max(a, ps)
                        hi_i = min(b, pe)
                        if lo_i < hi_i:
                            fh = handles[logical]
                            fh.seek(lo + (lo_i - ps))
                            fh.write(buf[lo_i - a : hi_i - a])
                    raw_pos = b
                    buf = stream.read(DEFAULT_STREAM_CHUNK)
            else:
                _m, _maj, _min, fhs, chs, blk_sz, _total_blks, total_chunks, _ = struct.unpack(
                    "<IHHHHIIII", first
                )
                if fhs > 28:
                    stream.skip(fhs - 28)

                head_buf = bytearray()
                raw_pos = 0

                for _ in range(total_chunks):
                    chdr = stream.read(chs)
                    if len(chdr) < 12:
                        break
                    ctype, _res, chunk_sz, total_sz = struct.unpack("<HHII", chdr[:12])
                    out_len = chunk_sz * blk_sz
                    payload_len = total_sz - chs

                    fill_word = b""
                    if ctype == CHUNK_FILL:
                        fill_word = stream.read(4)
                        if payload_len > 4:
                            stream.skip(payload_len - 4)
                    elif ctype != CHUNK_RAW and payload_len > 0:
                        stream.skip(payload_len)

                    remaining = out_len
                    while remaining > 0:
                        n = min(remaining, DEFAULT_STREAM_CHUNK)
                        if ctype == CHUNK_RAW:
                            buf: bytes | None = stream.read(n)
                        elif ctype == CHUNK_FILL:
                            buf = (fill_word * ((n + 3) // 4))[:n]
                        else:
                            buf = None

                        if lp_meta is None:
                            if buf is not None:
                                head_buf.extend(buf)
                            else:
                                head_buf.extend(b"\0" * n)
                            if len(head_buf) >= head_limit:
                                _init_lp(bytes(head_buf))
                                head_buf.clear()

                        if buf is not None and targets:
                            a, b = raw_pos, raw_pos + n
                            for ps, pe, logical, lo in targets:
                                lo_i = max(a, ps)
                                hi_i = min(b, pe)
                                if lo_i < hi_i:
                                    fh = handles[logical]
                                    fh.seek(lo + (lo_i - ps))
                                    fh.write(buf[lo_i - a : hi_i - a])

                        raw_pos += n
                        remaining -= n
    finally:
        for fh in handles.values():
            fh.close()

    if lp_meta is None:
        raise ValueError("Failed to parse LP metadata from super stream")

    if on_partition is not None:
        for logical in sorted(out_paths):
            on_partition(logical, out_paths[logical], selected_meta[logical])

    return {
        "lp": {
            "geometry": lp_meta["geometry"],
            "metadata_version": lp_meta["metadata_version"],
            "groups": lp_meta["groups"],
            "partitions": selected_meta,
        },
        "files": out_paths,
    }
