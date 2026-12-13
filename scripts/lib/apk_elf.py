"""Fail-soft pure-Python parsers for APK/APEX manifests (AXML), ELF metadata, and MTK banners."""

from __future__ import annotations

import json
import re
import struct
import zipfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

RES_STRING_POOL_TYPE = 0x0001
RES_XML_RESOURCE_MAP_TYPE = 0x0180
RES_XML_START_ELEMENT_TYPE = 0x0102

ANDROID_ATTR_RES_IDS = {
    0x0101020C: "minSdkVersion",
    0x0101021B: "versionCode",
    0x0101021C: "versionName",
    0x01010270: "targetSdkVersion",
    0x01010572: "compileSdkVersion",
    0x01010573: "compileSdkVersionCodename",
}

ELF_MACHINE_NAMES = {
    0x03: "x86",
    0x28: "arm",
    0x3E: "x86_64",
    0xB7: "aarch64",
    0xF3: "riscv",
}

LINKER_BOUNDARY_SYMBOLS = frozenset(
    {
        "__bss_start",
        "__bss_start__",
        "__bss_end__",
        "_bss_end__",
        "_edata",
        "_end",
        "__end__",
        "__data_start",
        "_etext",
    }
)

_MODEM_MOLY_RE = re.compile(rb"(MOLY\.[A-Za-z0-9._-]+|XIAOMI-MT\d{4}-[A-Za-z0-9._-]+)")
_LK_TAG_RE = re.compile(rb"([0-9a-f]{7,12}_20\d{10})")
_PRELOADER_TS_RE = re.compile(rb"(20\d{6}-\d{6})")
_ASCII_TOKEN_RE = re.compile(rb"[\x20-\x7e]{4,120}")


def _read_len_utf8(buf: bytes, offset: int) -> tuple[int, int]:
    first = buf[offset]
    if first & 0x80:
        return ((first & 0x7F) << 8) | buf[offset + 1], offset + 2
    return first, offset + 1


def _read_len_utf16(buf: bytes, offset: int) -> tuple[int, int]:
    first = struct.unpack_from("<H", buf, offset)[0]
    if first & 0x8000:
        second = struct.unpack_from("<H", buf, offset + 2)[0]
        return ((first & 0x7FFF) << 16) | second, offset + 4
    return first, offset + 2


def parse_axml_manifest_attrs(raw_axml: bytes) -> dict[str, Any]:
    """Extract `<manifest>` and `<uses-sdk>` attributes from Android Binary XML (`AXML`)."""
    attrs: dict[str, Any] = {}
    if len(raw_axml) < 8:
        return attrs
    try:
        root_type, root_hdr_sz, _root_sz = struct.unpack_from("<HHI", raw_axml, 0)
        if root_type != 0x0003:
            return attrs

        strings: list[str] = []
        res_ids: list[int] = []
        pos = root_hdr_sz
        total = len(raw_axml)

        while pos + 8 <= total:
            ctype, chdr_sz, csize = struct.unpack_from("<HHI", raw_axml, pos)
            if csize < 8 or pos + csize > total:
                break

            if ctype == RES_STRING_POOL_TYPE and not strings and chdr_sz >= 28:
                str_count, _sty_count, flags, str_start, _sty_start = struct.unpack_from(
                    "<5I", raw_axml, pos + 8
                )
                is_utf8 = bool(flags & 0x100)
                offsets_base = pos + chdr_sz
                data_base = pos + str_start
                for i in range(str_count):
                    if offsets_base + (i + 1) * 4 > pos + csize:
                        break
                    rel_off = struct.unpack_from("<I", raw_axml, offsets_base + i * 4)[0]
                    s_pos = data_base + rel_off
                    if s_pos >= pos + csize:
                        strings.append("")
                        continue
                    if is_utf8:
                        _u16_len, s_pos = _read_len_utf8(raw_axml, s_pos)
                        byte_len, s_pos = _read_len_utf8(raw_axml, s_pos)
                        strings.append(raw_axml[s_pos : s_pos + byte_len].decode("utf-8", errors="replace"))
                    else:
                        u16_len, s_pos = _read_len_utf16(raw_axml, s_pos)
                        strings.append(
                            raw_axml[s_pos : s_pos + u16_len * 2].decode("utf-16-le", errors="replace")
                        )

            elif ctype == RES_XML_RESOURCE_MAP_TYPE and chdr_sz >= 8:
                id_count = (csize - chdr_sz) // 4
                res_ids = list(struct.unpack_from(f"<{id_count}I", raw_axml, pos + chdr_sz))

            elif ctype == RES_XML_START_ELEMENT_TYPE and strings and pos + chdr_sz + 20 <= total:
                ext_off = pos + chdr_sz
                _ns, name_idx, attr_start, attr_size, attr_count = struct.unpack_from(
                    "<IIHHH", raw_axml, ext_off
                )
                elem_name = strings[name_idx] if 0 <= name_idx < len(strings) else ""
                if elem_name in ("manifest", "uses-sdk") and attr_size >= 20:
                    a_base = ext_off + attr_start
                    for idx in range(attr_count):
                        ao = a_base + idx * attr_size
                        if ao + 20 > pos + csize:
                            break
                        _ans, a_name_idx, raw_val_idx, _vsz, _zero, val_type, val_data = struct.unpack_from(
                            "<IIIHBBi", raw_axml, ao
                        )
                        key = strings[a_name_idx] if 0 <= a_name_idx < len(strings) else ""
                        if not key and 0 <= a_name_idx < len(res_ids):
                            key = ANDROID_ATTR_RES_IDS.get(res_ids[a_name_idx], "")
                        if not key:
                            continue
                        if val_type == 0x03 and 0 <= raw_val_idx < len(strings):
                            val: Any = strings[raw_val_idx]
                        elif val_type == 0x03 and 0 <= val_data < len(strings):
                            val = strings[val_data]
                        elif val_type in (0x10, 0x11):  # int_dec / int_hex
                            val = str(val_data)
                        elif val_type == 0x12:  # bool
                            val = "true" if val_data != 0 else "false"
                        elif val_type == 0x01:
                            val = f"@0x{val_data & 0xFFFFFFFF:08x}"
                        else:
                            val = f"{val_type}:{val_data}"

                        if elem_name == "manifest" and key in (
                            "package",
                            "versionCode",
                            "versionName",
                            "compileSdkVersion",
                            "compileSdkVersionCodename",
                        ):
                            attrs[key] = val
                        elif elem_name == "uses-sdk" and key in ("minSdkVersion", "targetSdkVersion"):
                            attrs[key] = val

            pos += csize
    except (struct.error, IndexError, ValueError):
        return attrs
    return attrs


def inspect_package_file(path: Path) -> dict[str, Any]:
    """Inspect an `.apk` or `.apex` archive without invoking `aapt2` or `apktool`."""
    kind = "apex" if path.suffix.lower() == ".apex" else "apk"
    result: dict[str, Any] = {"kind": kind}
    try:
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            if "AndroidManifest.xml" in names:
                parsed = parse_axml_manifest_attrs(zf.read("AndroidManifest.xml"))
                for key in ("package", "versionCode", "versionName", "minSdkVersion", "targetSdkVersion"):
                    if key in parsed:
                        result[key] = parsed[key]

            if kind == "apex":
                if "apex_manifest.json" in names:
                    try:
                        meta = json.loads(zf.read("apex_manifest.json").decode("utf-8", errors="replace"))
                        if "name" in meta:
                            result.setdefault("package", str(meta["name"]))
                        if "version" in meta:
                            result.setdefault("versionCode", str(meta["version"]))
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        pass
                elif "apex_manifest.pb" in names:
                    pb = zf.read("apex_manifest.pb")
                    toks = [t.decode("ascii", errors="ignore") for t in _ASCII_TOKEN_RE.findall(pb)]
                    for tok in toks:
                        if "." in tok and "package" not in result:
                            result["package"] = tok
                            break
                if "apex_payload.img" in names:
                    info = zf.getinfo("apex_payload.img")
                    result["payload_crc32"] = f"{info.CRC:08x}"
                    result["payload_size"] = info.file_size
    except (zipfile.BadZipFile, OSError, KeyError, struct.error) as exc:
        result["parse_error"] = str(exc)
    return result


def _extract_elf_dynsym(
    fh: Any,
    file_size: int,
    ei_class: int,
    endian: str,
    sections: list[tuple[int, ...]],
    dyn_entries: list[tuple[int, int]],
    dynstr_bytes: bytes,
    vaddr_to_offset: Callable[[int], int | None],
) -> tuple[bool, list[str], list[str]]:
    """Extract sorted dynamic imports and exports from `.dynsym` (with stripped `PT_DYNAMIC` fallback)."""
    sym_bytes = b""
    str_bytes = b""

    for sh in sections:
        sh_type, sh_offset, sh_size, sh_link = sh[1], sh[4], sh[5], sh[6]
        if sh_type == 11 and 0 < sh_size <= 32 * 1024 * 1024 and sh_offset + sh_size <= file_size:
            fh.seek(sh_offset)
            sym_bytes = fh.read(sh_size)
            if 0 <= sh_link < len(sections):
                st = sections[sh_link]
                if 0 < st[5] <= 32 * 1024 * 1024 and st[4] + st[5] <= file_size:
                    fh.seek(st[4])
                    str_bytes = fh.read(st[5])
            if not str_bytes:
                str_bytes = dynstr_bytes
            break

    if not sym_bytes and dyn_entries and dynstr_bytes:
        sym_vaddr = next((v for t, v in dyn_entries if t == 6), None)
        default_syment = 24 if ei_class == 2 else 16
        syment = next((v for t, v in dyn_entries if t == 11), default_syment)
        if sym_vaddr is not None and syment == default_syment:
            sym_off = vaddr_to_offset(sym_vaddr)
            nsyms: int | None = None
            hash_vaddr = next((v for t, v in dyn_entries if t == 4), None)
            if hash_vaddr is not None:
                hoff = vaddr_to_offset(hash_vaddr)
                if hoff is not None and hoff + 8 <= file_size:
                    fh.seek(hoff)
                    _nbuckets, nchain = struct.unpack_from(f"{endian}2I", fh.read(8), 0)
                    nsyms = nchain
            if nsyms is None:
                gnu_vaddr = next((v for t, v in dyn_entries if t == 0x6FFFFEF5), None)
                if gnu_vaddr is not None:
                    goff = vaddr_to_offset(gnu_vaddr)
                    if goff is not None and goff + 16 <= file_size:
                        fh.seek(goff)
                        nbuckets, symoffset, bloom_size, _bshift = struct.unpack_from(
                            f"{endian}4I", fh.read(16), 0
                        )
                        bloom_word = 8 if ei_class == 2 else 4
                        buckets_off = goff + 16 + bloom_size * bloom_word
                        if (
                            0 < nbuckets <= 2_000_000
                            and bloom_size <= 2_000_000
                            and buckets_off + nbuckets * 4 <= file_size
                        ):
                            fh.seek(buckets_off)
                            buckets = struct.unpack_from(f"{endian}{nbuckets}I", fh.read(nbuckets * 4), 0)
                            max_bucket = max(buckets, default=0)
                            if max_bucket < symoffset:
                                nsyms = symoffset
                            else:
                                chains_off = buckets_off + nbuckets * 4
                                idx = max_bucket
                                pos = chains_off + (max_bucket - symoffset) * 4
                                steps = 0
                                while pos + 4 <= file_size and steps < 500_000:
                                    fh.seek(pos)
                                    cval = struct.unpack_from(f"{endian}I", fh.read(4), 0)[0]
                                    if cval & 1:
                                        nsyms = idx + 1
                                        break
                                    idx += 1
                                    pos += 4
                                    steps += 1
            if (
                sym_off is not None
                and nsyms is not None
                and 0 < nsyms <= 500_000
                and nsyms * syment <= 32 * 1024 * 1024
                and sym_off + nsyms * syment <= file_size
            ):
                fh.seek(sym_off)
                sym_bytes = fh.read(nsyms * syment)
                str_bytes = dynstr_bytes

    if not sym_bytes or not str_bytes:
        return False, [], []

    sym_fmt = f"{endian}IBBHQQ" if ei_class == 2 else f"{endian}IIIBBH"
    step = struct.calcsize(sym_fmt)
    imports: set[str] = set()
    exports: set[str] = set()

    for off in range(step, len(sym_bytes) - step + 1, step):
        if ei_class == 2:
            st_name, st_info, st_other, st_shndx, _st_val, st_size = struct.unpack_from(
                sym_fmt, sym_bytes, off
            )
        else:
            st_name, _st_val, st_size, st_info, st_other, st_shndx = struct.unpack_from(
                sym_fmt, sym_bytes, off
            )
        st_bind = st_info >> 4
        st_type = st_info & 0xF
        st_vis = st_other & 0x3
        if st_bind not in (1, 2, 10) or st_type in (3, 4):
            continue
        if st_shndx == 0xFFF1 and st_size == 0:
            continue
        if st_name == 0 or st_name >= len(str_bytes):
            continue
        end_idx = str_bytes.find(b"\0", st_name)
        if end_idx < 0:
            end_idx = len(str_bytes)
        name = str_bytes[st_name:end_idx].decode("utf-8", errors="replace")
        if not name or name in LINKER_BOUNDARY_SYMBOLS:
            continue
        if st_type not in (0, 1, 2, 6, 10):
            continue
        if st_shndx == 0:
            imports.add(name)
        elif st_vis in (0, 3):
            exports.add(name)

    return True, sorted(imports), sorted(exports)


def inspect_elf_file(path: Path) -> dict[str, Any] | None:
    """Read ELF32/ELF64 arch, `SONAME`, `DT_NEEDED`, GNU Build-ID, and `.dynsym` symbols fail-softly."""
    try:
        file_size = path.stat().st_size
        if file_size < 64:
            return None
        with path.open("rb") as fh:
            ehdr = fh.read(64)
            if ehdr[:4] != b"\x7fELF":
                return None

            ei_class = ehdr[4]
            ei_data = ehdr[5]
            if ei_class not in (1, 2) or ei_data not in (1, 2):
                return {"parse_error": "Unsupported ELF class/endian"}
            endian = "<" if ei_data == 1 else ">"

            if ei_class == 2:
                e_machine = struct.unpack_from(f"{endian}H", ehdr, 18)[0]
                e_phoff, e_shoff = struct.unpack_from(f"{endian}QQ", ehdr, 32)
                e_phentsize, e_phnum, e_shentsize, e_shnum = struct.unpack_from(f"{endian}4H", ehdr, 54)
                sh_fmt = f"{endian}IIQQQQIIQQ"
                ph_fmt = f"{endian}IIQQQQQQ"
                dyn_fmt = f"{endian}qQ"
            else:
                e_machine = struct.unpack_from(f"{endian}H", ehdr, 18)[0]
                e_phoff, e_shoff = struct.unpack_from(f"{endian}II", ehdr, 28)
                e_phentsize, e_phnum, e_shentsize, e_shnum = struct.unpack_from(f"{endian}4H", ehdr, 42)
                sh_fmt = f"{endian}IIIIIIIIII"
                ph_fmt = f"{endian}IIIIIIII"
                dyn_fmt = f"{endian}iI"

            arch = ELF_MACHINE_NAMES.get(e_machine, f"0x{e_machine:x}")
            soname: str | None = None
            needed: list[str] = []
            build_id: str | None = None

            sections: list[tuple[int, ...]] = []
            if e_shoff and e_shnum and e_shentsize >= struct.calcsize(sh_fmt):
                if e_shoff + e_shnum * e_shentsize <= file_size:
                    fh.seek(e_shoff)
                    raw_sh = fh.read(e_shnum * e_shentsize)
                    for idx in range(e_shnum):
                        sections.append(struct.unpack_from(sh_fmt, raw_sh, idx * e_shentsize))

            # Locate PT_LOAD segments for vaddr -> file offset fallback (stripped ELFs).
            phdrs: list[tuple[int, ...]] = []
            if e_phoff and e_phnum and e_phentsize >= struct.calcsize(ph_fmt):
                if e_phoff + e_phnum * e_phentsize <= file_size:
                    fh.seek(e_phoff)
                    raw_ph = fh.read(e_phnum * e_phentsize)
                    for idx in range(e_phnum):
                        phdrs.append(struct.unpack_from(ph_fmt, raw_ph, idx * e_phentsize))

            def _vaddr_to_offset(vaddr: int) -> int | None:
                for ph in phdrs:
                    if ph[0] != 1:  # PT_LOAD
                        continue
                    p_offset = ph[2] if ei_class == 2 else ph[1]
                    p_vaddr = ph[3] if ei_class == 2 else ph[2]
                    p_filesz = ph[5] if ei_class == 2 else ph[4]
                    if p_vaddr <= vaddr < p_vaddr + p_filesz:
                        return p_offset + (vaddr - p_vaddr)
                return None

            dyn_bytes = b""
            dynstr_bytes = b""

            for sh in sections:
                sh_type, sh_offset, sh_size, sh_link = sh[1], sh[4], sh[5], sh[6]
                if sh_type == 6 and sh_size <= 4 * 1024 * 1024 and sh_offset + sh_size <= file_size:
                    fh.seek(sh_offset)
                    dyn_bytes = fh.read(sh_size)
                    if 0 <= sh_link < len(sections):
                        st = sections[sh_link]
                        if st[5] <= 16 * 1024 * 1024 and st[4] + st[5] <= file_size:
                            fh.seek(st[4])
                            dynstr_bytes = fh.read(st[5])
                    break

            if not dyn_bytes:
                for ph in phdrs:
                    if ph[0] == 2:  # PT_DYNAMIC
                        p_offset = ph[2] if ei_class == 2 else ph[1]
                        p_filesz = ph[5] if ei_class == 2 else ph[4]
                        if p_filesz <= 4 * 1024 * 1024 and p_offset + p_filesz <= file_size:
                            fh.seek(p_offset)
                            dyn_bytes = fh.read(p_filesz)
                        break

            dyn_entries: list[tuple[int, int]] = []
            if dyn_bytes:
                step = struct.calcsize(dyn_fmt)
                raw_dyn = [
                    struct.unpack_from(dyn_fmt, dyn_bytes, off)
                    for off in range(0, len(dyn_bytes) - step + 1, step)
                ]
                for d_tag, d_val in raw_dyn:
                    if d_tag == 0:
                        break
                    dyn_entries.append((d_tag, d_val))
                if not dynstr_bytes:
                    str_vaddr = next((v for t, v in dyn_entries if t == 5), None)
                    str_sz = next((v for t, v in dyn_entries if t == 10), 0)
                    if str_vaddr is not None and 0 < str_sz <= 16 * 1024 * 1024:
                        str_off = _vaddr_to_offset(str_vaddr)
                        if str_off is not None and str_off + str_sz <= file_size:
                            fh.seek(str_off)
                            dynstr_bytes = fh.read(str_sz)
                if dynstr_bytes:
                    for d_tag, d_val in dyn_entries:
                        if d_tag in (1, 14) and d_val < len(dynstr_bytes):
                            end_idx = dynstr_bytes.find(b"\0", d_val)
                            if end_idx < 0:
                                end_idx = len(dynstr_bytes)
                            s = dynstr_bytes[d_val:end_idx].decode("utf-8", errors="replace")
                            if d_tag == 14:
                                soname = s
                            else:
                                needed.append(s)

            has_dynsym, imports, exports = _extract_elf_dynsym(
                fh,
                file_size,
                ei_class,
                endian,
                sections,
                dyn_entries,
                dynstr_bytes,
                _vaddr_to_offset,
            )

            # Parse GNU Build-ID from SHT_NOTE or PT_NOTE.
            note_blobs: list[bytes] = []
            for sh in sections:
                if sh[1] == 7 and sh[5] <= 4096 and sh[4] + sh[5] <= file_size:
                    fh.seek(sh[4])
                    note_blobs.append(fh.read(sh[5]))
            if not note_blobs:
                for ph in phdrs:
                    if ph[0] == 4:  # PT_NOTE
                        p_offset = ph[2] if ei_class == 2 else ph[1]
                        p_filesz = ph[5] if ei_class == 2 else ph[4]
                        if p_filesz <= 4096 and p_offset + p_filesz <= file_size:
                            fh.seek(p_offset)
                            note_blobs.append(fh.read(p_filesz))
            for nblob in note_blobs:
                npos = 0
                while npos + 12 <= len(nblob):
                    namesz, descsz, ntype = struct.unpack_from(f"{endian}3I", nblob, npos)
                    npos += 12
                    name_end = npos + namesz
                    desc_start = ((name_end + 3) // 4) * 4
                    desc_end = desc_start + descsz
                    if desc_end > len(nblob):
                        break
                    if nblob[npos:name_end].rstrip(b"\0") == b"GNU" and ntype == 3:
                        build_id = nblob[desc_start:desc_end].hex()
                        break
                    npos = ((desc_end + 3) // 4) * 4
                if build_id:
                    break

            return {
                "arch": arch,
                "soname": soname,
                "needed": needed,
                "build_id": build_id,
                "symbols_extracted": has_dynsym,
                "imports": imports,
                "exports": exports,
            }
    except (OSError, struct.error, IndexError, ValueError) as exc:
        return {"parse_error": str(exc)}


def extract_firmware_blob_banners(filename: str, path: Path) -> list[str]:
    """Extract targeted version/build banners from MTK firmware blobs."""
    banners: list[str] = []
    lower = Path(filename).name.lower()
    try:
        if lower == "modem.img":
            # Read in chunks (modem.img is ~88 MiB) or scan full file cleanly.
            data = path.read_bytes()
            for m in _MODEM_MOLY_RE.finditer(data):
                tok = m.group(1).decode("ascii", errors="ignore")
                if tok not in banners:
                    banners.append(tok)
                    if len(banners) >= 5:
                        break
        elif lower == "lk.img":
            data = path.read_bytes()
            for m in _LK_TAG_RE.finditer(data):
                tok = m.group(1).decode("ascii", errors="ignore")
                if tok not in banners:
                    banners.append(tok)
                    if len(banners) >= 5:
                        break
        elif lower.startswith("preloader"):
            data = path.read_bytes()
            for m in _PRELOADER_TS_RE.finditer(data):
                tok = m.group(1).decode("ascii", errors="ignore")
                if tok not in banners:
                    banners.append(tok)
                    if len(banners) >= 5:
                        break
    except OSError:
        return banners
    return banners
