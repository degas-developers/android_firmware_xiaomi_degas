"""Tests for fail-soft pure-Python APK AXML manifest and ELF `.dynamic` metadata parsers."""

from __future__ import annotations

import struct
import zipfile
from pathlib import Path

from scripts.lib.apk_elf import (
    RES_STRING_POOL_TYPE,
    RES_XML_RESOURCE_MAP_TYPE,
    RES_XML_START_ELEMENT_TYPE,
    extract_firmware_blob_banners,
    inspect_elf_file,
    inspect_package_file,
    parse_axml_manifest_attrs,
)


def _build_synthetic_axml(
    package: str,
    version_name: str,
    version_code: int,
    *,
    utf8: bool = True,
) -> bytes:
    strings = [
        "package",
        "versionCode",
        "versionName",
        "manifest",
        "uses-sdk",
        "minSdkVersion",
        package,
        version_name,
    ]
    encoded: list[bytes] = []
    offsets: list[int] = []
    cur = 0
    for s in strings:
        offsets.append(cur)
        if utf8:
            sb = s.encode("utf-8")
            rec = bytes([len(s), len(sb)]) + sb + b"\0"
        else:
            sb = s.encode("utf-16-le")
            rec = struct.pack("<H", len(s)) + sb + b"\0\0"
        encoded.append(rec)
        cur += len(rec)

    str_blob = b"".join(encoded)
    while len(str_blob) % 4:
        str_blob += b"\0"

    sp_hdr_sz = 28
    str_start = sp_hdr_sz + len(offsets) * 4
    sp_size = str_start + len(str_blob)
    flags = 0x100 if utf8 else 0
    sp_chunk = (
        struct.pack("<HHI5I", RES_STRING_POOL_TYPE, sp_hdr_sz, sp_size, len(strings), 0, flags, str_start, 0)
        + b"".join(struct.pack("<I", o) for o in offsets)
        + str_blob
    )

    # <manifest package=... versionCode=... versionName=...>
    attrs_manifest = b"".join(
        [
            struct.pack("<IIIHBBi", 0xFFFFFFFF, 0, 6, 8, 0, 0x03, 6),  # package
            struct.pack("<IIIHBBi", 0xFFFFFFFF, 1, 0xFFFFFFFF, 8, 0, 0x10, version_code),  # versionCode
            struct.pack("<IIIHBBi", 0xFFFFFFFF, 2, 7, 8, 0, 0x03, 7),  # versionName
        ]
    )
    elem_manifest = struct.pack(
        "<HHI2I2IHHHHHH",
        RES_XML_START_ELEMENT_TYPE,
        16,
        16 + 20 + len(attrs_manifest),
        1,
        0xFFFFFFFF,
        0xFFFFFFFF,
        3,  # "manifest"
        20,
        20,
        3,
        0,
        0,
        0,
    ) + attrs_manifest

    # <uses-sdk minSdkVersion=34 />
    attrs_sdk = struct.pack("<IIIHBBi", 0xFFFFFFFF, 5, 0xFFFFFFFF, 8, 0, 0x10, 34)
    elem_sdk = struct.pack(
        "<HHI2I2IHHHHHH",
        RES_XML_START_ELEMENT_TYPE,
        16,
        16 + 20 + len(attrs_sdk),
        2,
        0xFFFFFFFF,
        0xFFFFFFFF,
        4,  # "uses-sdk"
        20,
        20,
        1,
        0,
        0,
        0,
    ) + attrs_sdk

    body = sp_chunk + elem_manifest + elem_sdk
    return struct.pack("<HHI", 0x0003, 8, 8 + len(body)) + body


def test_parse_axml_utf8_and_utf16_and_fail_soft(tmp_path: Path) -> None:
    for use_utf8 in (True, False):
        axml = _build_synthetic_axml("com.xiaomi.camera", "5.3.001200.1", 53001200, utf8=use_utf8)
        apk = tmp_path / f"Camera_{use_utf8}.apk"
        with zipfile.ZipFile(apk, "w") as zf:
            zf.writestr("AndroidManifest.xml", axml)

        info = inspect_package_file(apk)
        assert info["kind"] == "apk"
        assert info["package"] == "com.xiaomi.camera"
        assert info["versionName"] == "5.3.001200.1"
        assert info["versionCode"] == "53001200"
        assert info["minSdkVersion"] == "34"

    # Malformed/truncated AXML and bad zip fail soft.
    assert parse_axml_manifest_attrs(b"\x03\x00\x08\x00\xff\xff\xff\xff") == {}
    bad_apk = tmp_path / "broken.apk"
    bad_apk.write_bytes(b"not a zip")
    res = inspect_package_file(bad_apk)
    assert res["kind"] == "apk"
    assert "parse_error" in res


def test_inspect_elf64_dynamic_and_build_id_and_fail_soft(tmp_path: Path) -> None:
    # Build minimal ELF64 aarch64 shared object with .dynstr, .dynamic, .note.gnu.build-id, .shstrtab.
    dynstr = b"\0libfoo.so\0libc.so\0liblog.so\0"
    off_libfoo = 1
    off_libc = dynstr.index(b"libc.so")
    off_liblog = dynstr.index(b"liblog.so")

    dyn_entries = b"".join(
        [
            struct.pack("<qQ", 14, off_libfoo),  # DT_SONAME
            struct.pack("<qQ", 1, off_libc),  # DT_NEEDED
            struct.pack("<qQ", 1, off_liblog),  # DT_NEEDED
            struct.pack("<qQ", 0, 0),  # DT_NULL
        ]
    )
    build_id_raw = bytes.fromhex("deadbeefcafebabe0123456789abcdef")
    note = struct.pack("<3I", 4, len(build_id_raw), 3) + b"GNU\0" + build_id_raw
    shstrtab = b"\0.dynstr\0.dynamic\0.note.gnu.build-id\0.shstrtab\0"

    ehdr_sz = 64
    off_dynstr = ehdr_sz
    off_dyn = off_dynstr + len(dynstr)
    off_note = off_dyn + len(dyn_entries)
    off_shstr = off_note + len(note)
    off_shdr = off_shstr + len(shstrtab)

    ehdr = bytearray(ehdr_sz)
    ehdr[0:4] = b"\x7fELF"
    ehdr[4] = 2  # ELFCLASS64
    ehdr[5] = 1  # ELFDATA2LSB
    ehdr[6] = 1
    struct.pack_into("<HHI", ehdr, 16, 3, 0xB7, 1)  # ET_DYN, EM_AARCH64
    struct.pack_into("<QQ", ehdr, 32, 0, off_shdr)
    struct.pack_into("<6H", ehdr, 52, ehdr_sz, 0, 0, 64, 5, 4)

    shdrs = b"".join(
        [
            struct.pack("<IIQQQQIIQQ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            struct.pack("<IIQQQQIIQQ", 1, 3, 0, 0, off_dynstr, len(dynstr), 0, 0, 1, 0),
            struct.pack("<IIQQQQIIQQ", 9, 6, 0, 0, off_dyn, len(dyn_entries), 1, 0, 8, 16),
            struct.pack("<IIQQQQIIQQ", 18, 7, 0, 0, off_note, len(note), 0, 0, 4, 0),
            struct.pack("<IIQQQQIIQQ", 37, 3, 0, 0, off_shstr, len(shstrtab), 0, 0, 1, 0),
        ]
    )

    so_path = tmp_path / "libfoo.so"
    so_path.write_bytes(bytes(ehdr) + dynstr + dyn_entries + note + shstrtab + shdrs)

    meta = inspect_elf_file(so_path)
    assert meta == {
        "arch": "aarch64",
        "soname": "libfoo.so",
        "needed": ["libc.so", "liblog.so"],
        "build_id": "deadbeefcafebabe0123456789abcdef",
        "symbols_extracted": False,
        "imports": [],
        "exports": [],
    }

    txt_path = tmp_path / "plain.txt"
    txt_path.write_text("hello world" * 10, encoding="utf-8")
    assert inspect_elf_file(txt_path) is None


def test_axml_resource_id_map_and_modem_banner_filter(tmp_path: Path) -> None:
    # Collapsed string names ("") resolved via RES_XML_RESOURCE_MAP_TYPE (0x0180).
    strings = ["", "", "manifest", "uses-sdk", "", "com.miui.collapsed", "3.1.4"]
    encoded: list[bytes] = []
    offsets: list[int] = []
    cur = 0
    for s in strings:
        offsets.append(cur)
        sb = s.encode("utf-8")
        rec = bytes([len(s), len(sb)]) + sb + b"\0"
        encoded.append(rec)
        cur += len(rec)
    str_blob = b"".join(encoded)
    while len(str_blob) % 4:
        str_blob += b"\0"
    sp_hdr_sz = 28
    str_start = sp_hdr_sz + len(offsets) * 4
    sp_chunk = (
        struct.pack(
            "<HHI5I",
            RES_STRING_POOL_TYPE,
            sp_hdr_sz,
            str_start + len(str_blob),
            len(strings),
            0,
            0x100,
            str_start,
            0,
        )
        + b"".join(struct.pack("<I", o) for o in offsets)
        + str_blob
    )
    # Index 0 -> versionCode (0x0101021B), Index 1 -> versionName (0x0101021C), Index 4 -> minSdkVersion
    rmap_ids = [0x0101021B, 0x0101021C, 0, 0, 0x0101020C]
    rmap_chunk = struct.pack("<HHI", RES_XML_RESOURCE_MAP_TYPE, 8, 8 + 4 * len(rmap_ids)) + struct.pack(
        f"<{len(rmap_ids)}I", *rmap_ids
    )
    # Include unmapped "package" string? Actually test collapsed versionCode/versionName/minSdkVersion.
    attrs_m = b"".join(
        [
            struct.pack("<IIIHBBi", 0xFFFFFFFF, 0, 0xFFFFFFFF, 8, 0, 0x10, 30104),
            struct.pack("<IIIHBBi", 0xFFFFFFFF, 1, 6, 8, 0, 0x03, 6),
        ]
    )
    elem_m = (
        struct.pack(
            "<HHI2I2IHHHHHH",
            RES_XML_START_ELEMENT_TYPE,
            16,
            36 + len(attrs_m),
            1,
            0xFFFFFFFF,
            0xFFFFFFFF,
            2,
            20,
            20,
            2,
            0,
            0,
            0,
        )
        + attrs_m
    )
    attrs_s = struct.pack("<IIIHBBi", 0xFFFFFFFF, 4, 0xFFFFFFFF, 8, 0, 0x10, 35)
    elem_s = (
        struct.pack(
            "<HHI2I2IHHHHHH",
            RES_XML_START_ELEMENT_TYPE,
            16,
            36 + len(attrs_s),
            3,
            0xFFFFFFFF,
            0xFFFFFFFF,
            3,
            20,
            20,
            1,
            0,
            0,
            0,
        )
        + attrs_s
    )
    body = sp_chunk + rmap_chunk + elem_m + elem_s
    raw_axml = struct.pack("<HHI", 0x0003, 8, 8 + len(body)) + body
    parsed = parse_axml_manifest_attrs(raw_axml)
    assert parsed["versionCode"] == "30104"
    assert parsed["versionName"] == "3.1.4"
    assert parsed["minSdkVersion"] == "35"

    modem_bin = tmp_path / "modem.img"
    modem_bin.write_bytes(
        b"\x00XIAOMI_CALL_ANALYSIS_APP_ID\x00MOLY.NR17.R1.MP3\x00XIAOMI-MT6897-000N12A\x00"
    )
    banners = extract_firmware_blob_banners("modem.img", modem_bin)
    assert banners == ["MOLY.NR17.R1.MP3", "XIAOMI-MT6897-000N12A"]


def test_inspect_elf64_dynsym_and_stripped_gnu_hash_symbols(tmp_path: Path) -> None:
    # 1) Section-header ELF64 with .dynsym filtering (LOCAL, SECTION, ABS, boundary markers).
    strs = [
        b"",
        b"malloc",
        b"ALOGI",
        b"cam_open",
        b"g_hal_ops",
        b"local_helper",
        b"LIBC",
        b"__bss_start",
        b"sec_sym",
        b"hidden_fn",
    ]
    dynstr = b"\0".join(strs) + b"\0"

    def _s_off(tok: bytes) -> int:
        return dynstr.index(tok)

    dynsym = b"".join(
        [
            struct.pack("<IBBHQQ", 0, 0, 0, 0, 0, 0),  # STN_UNDEF
            struct.pack("<IBBHQQ", _s_off(b"malloc"), 0x12, 0, 0, 0, 0),  # import GLOBAL FUNC
            struct.pack("<IBBHQQ", _s_off(b"ALOGI"), 0x10, 0, 0, 0, 0),  # import GLOBAL NOTYPE
            struct.pack("<IBBHQQ", _s_off(b"cam_open"), 0x12, 0, 2, 0x1000, 64),  # export GLOBAL FUNC
            struct.pack("<IBBHQQ", _s_off(b"g_hal_ops"), 0x21, 0, 2, 0x2000, 32),  # export WEAK OBJECT
            struct.pack("<IBBHQQ", _s_off(b"local_helper"), 0x02, 0, 2, 0x1100, 16),  # STB_LOCAL ignored
            struct.pack("<IBBHQQ", _s_off(b"LIBC"), 0x11, 0, 0xFFF1, 0, 0),  # SHN_ABS size=0 ignored
            struct.pack("<IBBHQQ", _s_off(b"__bss_start"), 0x10, 0, 2, 0x3000, 0),  # linker marker ignored
            struct.pack("<IBBHQQ", _s_off(b"sec_sym"), 0x13, 0, 2, 0, 0),  # STT_SECTION ignored
            struct.pack("<IBBHQQ", _s_off(b"hidden_fn"), 0x12, 2, 2, 0x1200, 16),  # STV_HIDDEN ignored
        ]
    )
    shstrtab = b"\0.dynstr\0.dynsym\0.shstrtab\0"
    ehdr_sz = 64
    off_dynstr = ehdr_sz
    off_dynsym = off_dynstr + len(dynstr)
    off_shstr = off_dynsym + len(dynsym)
    off_shdr = off_shstr + len(shstrtab)

    ehdr = bytearray(ehdr_sz)
    ehdr[0:4] = b"\x7fELF"
    ehdr[4], ehdr[5], ehdr[6] = 2, 1, 1
    struct.pack_into("<HHI", ehdr, 16, 3, 0xB7, 1)
    struct.pack_into("<QQ", ehdr, 32, 0, off_shdr)
    struct.pack_into("<6H", ehdr, 52, ehdr_sz, 0, 0, 64, 4, 3)

    shdrs = b"".join(
        [
            struct.pack("<IIQQQQIIQQ", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            struct.pack("<IIQQQQIIQQ", 1, 3, 0, 0, off_dynstr, len(dynstr), 0, 0, 1, 0),
            struct.pack("<IIQQQQIIQQ", 9, 11, 0, 0, off_dynsym, len(dynsym), 1, 0, 8, 24),
            struct.pack("<IIQQQQIIQQ", 17, 3, 0, 0, off_shstr, len(shstrtab), 0, 0, 1, 0),
        ]
    )
    p1 = tmp_path / "libcam.so"
    p1.write_bytes(bytes(ehdr) + dynstr + dynsym + shstrtab + shdrs)
    m1 = inspect_elf_file(p1)
    assert m1 is not None
    assert m1["symbols_extracted"] is True
    assert m1["imports"] == ["ALOGI", "malloc"]
    assert m1["exports"] == ["cam_open", "g_hal_ops"]

    # 2) Stripped ELF64 (e_shnum=0) resolved strictly via PT_LOAD + PT_DYNAMIC + DT_GNU_HASH.
    sdynstr = b"\0libbar.so\0libm.so\0ext_sym\0exp_a\0exp_b\0"
    sdynsym = b"".join(
        [
            struct.pack("<IBBHQQ", 0, 0, 0, 0, 0, 0),
            struct.pack("<IBBHQQ", sdynstr.index(b"ext_sym"), 0x12, 0, 0, 0, 0),
            struct.pack("<IBBHQQ", sdynstr.index(b"exp_a"), 0x12, 0, 1, 0x100, 16),
            struct.pack("<IBBHQQ", sdynstr.index(b"exp_b"), 0x21, 0, 1, 0x200, 8),
        ]
    )
    gnu_hash = struct.pack("<4IQ2I2I", 2, 2, 1, 0, 0, 2, 0, 0, 1)

    off_sdynstr = 64 + 2 * 56
    off_sdynsym = off_sdynstr + len(sdynstr)
    off_sgnu = off_sdynsym + len(sdynsym)
    off_sdyn = off_sgnu + len(gnu_hash)

    dyn = b"".join(
        [
            struct.pack("<qQ", 14, sdynstr.index(b"libbar.so")),  # DT_SONAME
            struct.pack("<qQ", 1, sdynstr.index(b"libm.so")),  # DT_NEEDED
            struct.pack("<qQ", 5, off_sdynstr),  # DT_STRTAB
            struct.pack("<qQ", 10, len(sdynstr)),  # DT_STRSZ
            struct.pack("<qQ", 6, off_sdynsym),  # DT_SYMTAB
            struct.pack("<qQ", 11, 24),  # DT_SYMENT
            struct.pack("<qQ", 0x6FFFFEF5, off_sgnu),  # DT_GNU_HASH
            struct.pack("<qQ", 0, 0),  # DT_NULL
        ]
    )
    tot_sz = off_sdyn + len(dyn)
    sehdr = bytearray(64)
    sehdr[0:4] = b"\x7fELF"
    sehdr[4], sehdr[5], sehdr[6] = 2, 1, 1
    struct.pack_into("<HHI", sehdr, 16, 3, 0xB7, 1)
    struct.pack_into("<QQ", sehdr, 32, 64, 0)
    struct.pack_into("<6H", sehdr, 52, 64, 56, 2, 0, 0, 0)
    phdrs = b"".join(
        [
            struct.pack("<IIQQQQQQ", 1, 5, 0, 0, 0, tot_sz, tot_sz, 4096),  # PT_LOAD
            struct.pack("<IIQQQQQQ", 2, 6, off_sdyn, off_sdyn, off_sdyn, len(dyn), len(dyn), 8),  # PT_DYNAMIC
        ]
    )
    p2 = tmp_path / "libbar.so"
    p2.write_bytes(bytes(sehdr) + phdrs + sdynstr + sdynsym + gnu_hash + dyn)
    m2 = inspect_elf_file(p2)
    assert m2 is not None
    assert m2["soname"] == "libbar.so"
    assert m2["needed"] == ["libm.so"]
    assert m2["symbols_extracted"] is True
    assert m2["imports"] == ["ext_sym"]
    assert m2["exports"] == ["exp_a", "exp_b"]
