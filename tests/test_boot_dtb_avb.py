"""Tests for boot/vendor_boot unpacking, LZ4-legacy, CPIO, AVB0 vbmeta, and DTB/DTBO."""

from __future__ import annotations

import shutil
import struct
from pathlib import Path

from scripts.lib.boot_dtb import (
    AVB_MAGIC,
    BOOT_MAGIC,
    DTBO_MAGIC,
    FDT_MAGIC,
    LZ4_LEGACY_MAGIC,
    VENDOR_BOOT_MAGIC,
    _decompress_lz4_legacy_python,
    decompile_dtb_to_dts,
    decompress_payload,
    extract_fdt_blobs,
    iter_cpio_newc,
    parse_avb_vbmeta,
    parse_dts_tree,
    unpack_boot_image,
)


def _pad4(data: bytes) -> bytes:
    rem = len(data) % 4
    return data + (b"\0" * (4 - rem) if rem else b"")


def _make_cpio_newc(entries: list[tuple[str, int, bytes]]) -> bytes:
    buf = bytearray()
    for idx, (name, mode, data) in enumerate(entries, 1):
        name_b = name.encode("utf-8") + b"\0"
        hdr = (
            f"070701{idx:08x}{mode:08x}{0:08x}{0:08x}{1:08x}{0:08x}"
            f"{len(data):08x}{0:08x}{0:08x}{0:08x}{0:08x}{len(name_b):08x}{0:08x}"
        ).encode("ascii")
        buf.extend(_pad4(hdr + name_b))
        buf.extend(_pad4(data))
    trailer_b = b"TRAILER!!!\0"
    thdr = (
        f"070701{0:08x}{0:08x}{0:08x}{0:08x}{1:08x}{0:08x}"
        f"{0:08x}{0:08x}{0:08x}{0:08x}{0:08x}{len(trailer_b):08x}{0:08x}"
    ).encode("ascii")
    buf.extend(_pad4(thdr + trailer_b))
    return bytes(buf)


def _lz4_legacy_literal_stream(raw: bytes) -> bytes:
    """Wrap raw payload into a valid LZ4-legacy stream using literal-only blocks."""
    stream = bytearray(struct.pack("<I", LZ4_LEGACY_MAGIC))
    pos = 0
    while pos < len(raw):
        chunk = raw[pos : pos + 100]
        block = bytearray()
        lit_len = len(chunk)
        if lit_len < 15:
            block.append(lit_len << 4)
        else:
            block.append(15 << 4)
            rem = lit_len - 15
            while rem >= 255:
                block.append(255)
                rem -= 255
            block.append(rem)
        block.extend(chunk)
        stream.extend(struct.pack("<I", len(block)))
        stream.extend(block)
        pos += len(chunk)
    stream.extend(b"\x00\x00\x00\x00")
    return bytes(stream)


def _minimal_fdt(node_name: str = "soc") -> bytes:
    """Build a minimal valid FDT v17 binary blob."""
    strings = b"compatible\0"
    struct_blk = bytearray()
    struct_blk.extend(struct.pack(">I", 1))  # FDT_BEGIN_NODE
    struct_blk.extend(b"\x00\x00\x00\x00")  # root ""
    struct_blk.extend(struct.pack(">I", 1))  # FDT_BEGIN_NODE
    struct_blk.extend(_pad4(node_name.encode("ascii") + b"\0"))
    val = b"xiaomi,degas\0"
    struct_blk.extend(struct.pack(">III", 3, len(val), 0))  # FDT_PROP compatible
    struct_blk.extend(_pad4(val))
    struct_blk.extend(struct.pack(">I", 2))  # FDT_END_NODE
    struct_blk.extend(struct.pack(">I", 2))  # FDT_END_NODE
    struct_blk.extend(struct.pack(">I", 9))  # FDT_END

    rsv_map = struct.pack(">QQ", 0, 0)
    off_rsv = 40
    off_struct = off_rsv + len(rsv_map)
    off_strings = off_struct + len(struct_blk)
    totalsize = off_strings + len(strings)
    hdr = struct.pack(
        ">10I",
        FDT_MAGIC,
        totalsize,
        off_struct,
        off_strings,
        off_rsv,
        17,
        16,
        0,
        len(strings),
        len(struct_blk),
    )
    return hdr + rsv_map + bytes(struct_blk) + strings


def test_lz4_legacy_and_cpio_roundtrip() -> None:
    cpio_raw = _make_cpio_newc(
        [
            ("system", 0o040755, b""),
            ("system/etc/fstab.mt6897", 0o100644, b"/dev/block/by-name/system / ext4 ro 0 1\n"),
            ("init", 0o120777, b"/system/bin/init"),
        ]
    )
    compressed = _lz4_legacy_literal_stream(cpio_raw)
    out, codec = decompress_payload(compressed)
    assert codec == "lz4"
    assert out == cpio_raw
    assert _decompress_lz4_legacy_python(compressed) == cpio_raw

    entries = {e["path"]: e for e in iter_cpio_newc(out)}
    assert entries["system"]["type"] == "d"
    assert entries["init"]["type"] == "l"
    assert entries["init"]["target"] == "/system/bin/init"
    assert b"/dev/block/by-name/system" in entries["system/etc/fstab.mt6897"]["data"]


def test_unpack_boot_and_vendor_boot_v4_with_wrapped_fdt(tmp_path: Path) -> None:
    page = 4096
    kernel = _lz4_legacy_literal_stream(b"Linux version 6.1.138-android14-test (clang 17)\n")
    boot_img = bytearray(page + ((len(kernel) + page - 1) // page) * page)
    # os_version: android 16 (16 << 14) << 11 | ((2026-2000)<<4 | 10)
    os_ver_packed = ((16 << 14) << 11) | ((26 << 4) | 10)
    struct.pack_into("<8s9I", boot_img, 0, BOOT_MAGIC, len(kernel), 0, os_ver_packed, 1584, 0, 0, 0, 0, 4)
    boot_img[44 : 44 + 12] = b"console=tty0"
    boot_img[page : page + len(kernel)] = kernel

    bp = tmp_path / "boot.img"
    bp.write_bytes(bytes(boot_img))
    parsed_boot = unpack_boot_image(bp)
    assert parsed_boot["header_version"] == 4
    assert parsed_boot["os_version"] == "16.0"
    assert parsed_boot["os_patch_level"] == "2026-10"
    assert parsed_boot["cmdline"] == "console=tty0"
    kraw, _ = decompress_payload(parsed_boot["kernel"])
    assert b"Linux version 6.1.138-android14-test" in kraw

    # vendor_boot v4 with 64-byte MTK wrapper ahead of FDT.
    ramdisk = _lz4_legacy_literal_stream(_make_cpio_newc([("first_stage_ramdisk", 0o040755, b"")]))
    fdt = _minimal_fdt("mtk_test_node")
    wrapped_dtb = b"\xaa" * 64 + fdt
    bootconfig = b"androidboot.hardware=mt6897\n"

    def _align_p(n: int) -> int:
        return ((n + page - 1) // page) * page

    hdr_sz = 2128
    vram_off = _align_p(hdr_sz)
    dtb_off = vram_off + _align_p(len(ramdisk))
    tbl_off = dtb_off + _align_p(len(wrapped_dtb))
    tbl_entry_sz = 108
    bc_off = tbl_off + _align_p(tbl_entry_sz)
    vboot = bytearray(bc_off + _align_p(len(bootconfig)))

    struct.pack_into("<8s5I", vboot, 0, VENDOR_BOOT_MAGIC, 4, page, 0, 0, len(ramdisk))
    vboot[28:42] = b"bootopt=64S3\x00\x00"
    struct.pack_into("<IIQ", vboot, 2096, hdr_sz, len(wrapped_dtb), 0)
    struct.pack_into("<4I", vboot, 2112, tbl_entry_sz, 1, tbl_entry_sz, len(bootconfig))
    vboot[vram_off : vram_off + len(ramdisk)] = ramdisk
    vboot[dtb_off : dtb_off + len(wrapped_dtb)] = wrapped_dtb
    struct.pack_into("<3I", vboot, tbl_off, len(ramdisk), 0, 1)
    vboot[tbl_off + 12 : tbl_off + 19] = b"default"
    vboot[bc_off : bc_off + len(bootconfig)] = bootconfig

    vbp = tmp_path / "vendor_boot.img"
    vbp.write_bytes(bytes(vboot))
    parsed_vb = unpack_boot_image(vbp)
    assert parsed_vb["format"] == "vendor_boot"
    assert parsed_vb["bootconfig"] == "androidboot.hardware=mt6897"
    blobs = extract_fdt_blobs(parsed_vb["dtb"])
    assert len(blobs) == 1
    assert blobs[0]["offset"] == 64
    assert blobs[0]["dtb"] == fdt


def test_dtbo_and_dtc_decompile_and_avb_vbmeta(tmp_path: Path) -> None:
    fdt = _minimal_fdt("panel_dsi")
    dtbo_hdr_sz = 32
    entry_sz = 32
    fdt_off = dtbo_hdr_sz + entry_sz
    dtbo = bytearray(fdt_off + len(fdt))
    struct.pack_into(">8I", dtbo, 0, DTBO_MAGIC, len(dtbo), dtbo_hdr_sz, entry_sz, 1, dtbo_hdr_sz, 2048, 0)
    struct.pack_into(">4I", dtbo, dtbo_hdr_sz, len(fdt), fdt_off, 7, 2)
    dtbo[fdt_off:] = fdt

    extracted = extract_fdt_blobs(bytes(dtbo))
    assert len(extracted) == 1
    assert extracted[0]["dt_id"] == 7
    assert extracted[0]["dt_rev"] == 2

    if shutil.which("dtc"):
        dts = decompile_dtb_to_dts(extracted[0]["dtb"])
        assert dts is not None
        tree = parse_dts_tree(dts)
        assert "/panel_dsi" in tree
        assert '"xiaomi,degas"' in tree["/panel_dsi"]["compatible"]

    # AVB0 vbmeta with property descriptor + rollback index.
    key = b"com.android.build.system.security_patch"
    val = b"2026-10-01"
    prop_body = struct.pack(">QQ", len(key), len(val)) + key + b"\0" + val + b"\0"
    prop_desc = struct.pack(">QQ", 0, len(prop_body)) + prop_body
    prop_desc = prop_desc + b"\0" * ((8 - len(prop_desc) % 8) % 8)

    vb = bytearray(256 + len(prop_desc))
    struct.pack_into(
        ">4s2I2QI10QQII48s",
        vb,
        0,
        AVB_MAGIC,
        1,
        0,
        0,
        len(prop_desc),
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        len(prop_desc),
        5,  # rollback_index
        0,
        2,
        b"avbtool 1.3.0".ljust(48, b"\0"),
    )
    vb[256:] = prop_desc
    vbp = tmp_path / "vbmeta.img"
    vbp.write_bytes(bytes(vb))

    parsed_avb = parse_avb_vbmeta(vbp)
    assert parsed_avb["rollback_index"] == 5
    assert parsed_avb["algorithm"] == "SHA256_RSA2048"
    assert parsed_avb["descriptors"] == [
        {"type": "property", "key": "com.android.build.system.security_patch", "value": "2026-10-01"}
    ]

    # Fail soft on truncated/garbage AVB.
    bad = tmp_path / "bad.img"
    bad.write_bytes(b"NOT_AVB")
    assert "parse_error" in parse_avb_vbmeta(bad)
