"""Pure-Python Android boot/vendor_boot/init_boot, CPIO, AVB vbmeta, and DTB/DTBO parsers."""

from __future__ import annotations

import gzip
import hashlib
import re
import shutil
import struct
import subprocess
from collections.abc import Iterator
from pathlib import Path
from typing import Any

BOOT_MAGIC = b"ANDROID!"
VENDOR_BOOT_MAGIC = b"VNDRBOOT"
AVB_MAGIC = b"AVB0"
DTBO_MAGIC = 0xD7B7AB1E
FDT_MAGIC = 0xD00DFEED
LZ4_LEGACY_MAGIC = 0x184C2102
LZ4_FRAME_MAGIC = 0x184D2204
CPIO_NEWC_MAGICS = (b"070701", b"070702")

AVB_ALGORITHMS = {
    0: "NONE",
    1: "SHA256_RSA2048",
    2: "SHA256_RSA4096",
    3: "SHA256_RSA8192",
    4: "SHA512_RSA2048",
    5: "SHA512_RSA4096",
    6: "SHA512_RSA8192",
}


def _align(val: int, boundary: int) -> int:
    if boundary <= 1:
        return val
    return ((val + boundary - 1) // boundary) * boundary


def _decode_os_version(packed: int) -> tuple[str | None, str | None]:
    if not packed:
        return None, None
    version_bits = (packed >> 11) & 0x1FFFFF
    patch_bits = packed & 0x7FF
    a = (version_bits >> 14) & 0x7F
    b = (version_bits >> 7) & 0x7F
    c = version_bits & 0x7F
    os_ver = f"{a}.{b}.{c}" if c else f"{a}.{b}"
    year = 2000 + ((patch_bits >> 4) & 0x7F)
    month = patch_bits & 0xF
    patch = f"{year:04d}-{month:02d}" if 1 <= month <= 12 else None
    return os_ver, patch


def _decompress_lz4_raw_block(src: bytes) -> bytes:
    """Decompress a single raw LZ4 block (pure-Python stdlib fallback)."""
    out = bytearray()
    i = 0
    n = len(src)
    while i < n:
        token = src[i]
        i += 1
        lit_len = token >> 4
        if lit_len == 15:
            while i < n:
                ext = src[i]
                i += 1
                lit_len += ext
                if ext != 255:
                    break
        if i + lit_len > n:
            raise ValueError("Truncated LZ4 literal run")
        out.extend(src[i : i + lit_len])
        i += lit_len
        if i >= n:
            break
        if i + 2 > n:
            raise ValueError("Truncated LZ4 match offset")
        offset = src[i] | (src[i + 1] << 8)
        i += 2
        if offset == 0 or offset > len(out):
            raise ValueError(f"Invalid LZ4 match offset {offset}")
        match_len = token & 0x0F
        if match_len == 15:
            while i < n:
                ext = src[i]
                i += 1
                match_len += ext
                if ext != 255:
                    break
        match_len += 4
        start = len(out) - offset
        for k in range(match_len):
            out.append(out[start + k])
    return bytes(out)


def _decompress_lz4_legacy_python(data: bytes) -> bytes:
    """Decompress Android LZ4-legacy (`0x184C2102`) streams, ignoring trailing zero padding."""
    out = bytearray()
    pos = 0
    length = len(data)
    while pos + 4 <= length:
        magic = struct.unpack_from("<I", data, pos)[0]
        if magic != LZ4_LEGACY_MAGIC:
            break
        pos += 4
        while pos + 4 <= length:
            word = struct.unpack_from("<I", data, pos)[0]
            if word == 0:
                return bytes(out)
            if word == LZ4_LEGACY_MAGIC:
                break
            if word > 16 * 1024 * 1024 or pos + 4 + word > length:
                return bytes(out)
            pos += 4
            out.extend(_decompress_lz4_raw_block(data[pos : pos + word]))
            pos += word
    return bytes(out)


def decompress_payload(data: bytes) -> tuple[bytes, str]:
    """Decompress gzip or LZ4-legacy/frame payloads; returns `(raw_bytes, codec)`."""
    if not data:
        return b"", "empty"
    if data[:2] == b"\x1f\x8b":
        try:
            return gzip.decompress(data), "gzip"
        except (OSError, EOFError, ValueError):
            pass

    magic4 = struct.unpack_from("<I", data, 0)[0] if len(data) >= 4 else 0
    if magic4 in (LZ4_LEGACY_MAGIC, LZ4_FRAME_MAGIC):
        lz4_bin = shutil.which("lz4")
        if lz4_bin:
            res = subprocess.run([lz4_bin, "-dc"], input=data, capture_output=True, check=False)
            if res.stdout and (res.returncode == 0 or magic4 == LZ4_LEGACY_MAGIC):
                return res.stdout, "lz4"
        if magic4 == LZ4_LEGACY_MAGIC:
            try:
                return _decompress_lz4_legacy_python(data), "lz4"
            except (ValueError, IndexError):
                pass
    return data, "raw"


def iter_cpio_newc(cpio_bytes: bytes) -> Iterator[dict[str, Any]]:
    """Iterate entries across one or more concatenated SVR4 `newc` CPIO archives."""
    pos = 0
    total = len(cpio_bytes)
    while pos + 110 <= total:
        # Skip NUL padding between concatenated CPIO streams.
        while pos < total and cpio_bytes[pos] == 0:
            pos += 1
        if pos + 110 > total:
            break
        hdr = cpio_bytes[pos : pos + 110]
        if hdr[:6] not in CPIO_NEWC_MAGICS:
            break
        try:
            fields = [int(hdr[6 + i * 8 : 6 + (i + 1) * 8], 16) for i in range(13)]
        except ValueError:
            break
        mode = fields[1]
        filesize = fields[6]
        namesize = fields[11]
        name_start = pos + 110
        name_end = name_start + namesize
        if name_end > total:
            break
        name = cpio_bytes[name_start : name_end - 1].decode("utf-8", errors="replace").lstrip("./")
        data_start = _align(name_end, 4)
        data_end = data_start + filesize
        if data_end > total:
            break
        payload = cpio_bytes[data_start:data_end]
        pos = _align(data_end, 4)

        if name == "TRAILER!!!":
            continue
        if not name:
            continue

        file_type_bits = mode & 0o170000
        if file_type_bits == 0o040000:
            etype = "d"
            yield {"path": name, "mode": oct(mode & 0o7777), "type": etype, "size": 0}
        elif file_type_bits == 0o120000:
            etype = "l"
            yield {
                "path": name,
                "mode": oct(mode & 0o7777),
                "type": etype,
                "size": filesize,
                "target": payload.decode("utf-8", errors="replace"),
            }
        else:
            etype = "f"
            yield {
                "path": name,
                "mode": oct(mode & 0o7777),
                "type": etype,
                "size": filesize,
                "data": payload,
            }


def unpack_boot_image(path: Path) -> dict[str, Any]:
    """Parse Android `boot.img`, `init_boot.img`, or `vendor_boot.img` headers & sections."""
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return {"parse_error": str(exc)}

    if len(raw) < 64:
        return {"parse_error": "Image too small"}

    if raw[:8] == BOOT_MAGIC:
        try:
            (
                kernel_size,
                ramdisk_size,
                os_version_raw,
                header_size,
                _reserved0,
                _reserved1,
                _reserved2,
                _reserved3,
                header_version,
            ) = struct.unpack_from("<9I", raw, 8)
            os_ver, patch = _decode_os_version(os_version_raw)

            if header_version in (3, 4):
                page_size = 4096
                cmdline = raw[44 : 44 + 1536].split(b"\0", 1)[0].decode("utf-8", errors="replace")
                sig_size = struct.unpack_from("<I", raw, 1580)[0] if header_version >= 4 else 0
                offset = _align(header_size or 1584, page_size)
                kernel = raw[offset : offset + kernel_size] if kernel_size else b""
                offset += _align(kernel_size, page_size)
                ramdisk = raw[offset : offset + ramdisk_size] if ramdisk_size else b""
                return {
                    "format": "boot",
                    "header_version": header_version,
                    "page_size": page_size,
                    "os_version": os_ver,
                    "os_patch_level": patch,
                    "cmdline": cmdline,
                    "kernel_size": kernel_size,
                    "ramdisk_size": ramdisk_size,
                    "signature_size": sig_size,
                    "kernel": kernel,
                    "ramdisks": [("ramdisk", ramdisk)] if ramdisk else [],
                }

            # Legacy header v0/v1/v2.
            kernel_sz, _ka, ramdisk_sz, _ra, second_sz, _sa, _ta, page_sz = struct.unpack_from("<8I", raw, 8)
            os_ver_raw, name_b, cmdline_b = struct.unpack_from("<I16s512s", raw, 48)
            os_ver, patch = _decode_os_version(os_ver_raw)
            extra_cmdline = raw[580 : 580 + 1024].split(b"\0", 1)[0]
            cmdline = (cmdline_b.split(b"\0", 1)[0] + extra_cmdline).decode("utf-8", errors="replace")
            offset = page_sz or 4096
            kernel = raw[offset : offset + kernel_sz] if kernel_sz else b""
            offset += _align(kernel_sz, offset)
            ramdisk = raw[offset : offset + ramdisk_sz] if ramdisk_sz else b""
            return {
                "format": "boot",
                "header_version": header_version if header_version <= 2 else 0,
                "page_size": page_sz,
                "os_version": os_ver,
                "os_patch_level": patch,
                "cmdline": cmdline,
                "name": name_b.split(b"\0", 1)[0].decode("utf-8", errors="replace"),
                "kernel_size": kernel_sz,
                "ramdisk_size": ramdisk_sz,
                "second_size": second_sz,
                "kernel": kernel,
                "ramdisks": [("ramdisk", ramdisk)] if ramdisk else [],
            }
        except (struct.error, IndexError, ValueError) as exc:
            return {"format": "boot", "parse_error": str(exc)}

    if raw[:8] == VENDOR_BOOT_MAGIC:
        try:
            header_version, page_size, _kaddr, _raddr, v_ramdisk_sz = struct.unpack_from("<5I", raw, 8)
            cmdline = raw[28 : 28 + 2048].split(b"\0", 1)[0].decode("utf-8", errors="replace")
            _tags_addr = struct.unpack_from("<I", raw, 2076)[0]
            name = raw[2080 : 2080 + 16].split(b"\0", 1)[0].decode("utf-8", errors="replace")
            header_size, dtb_size, _dtb_addr = struct.unpack_from("<IIQ", raw, 2096)

            offset = _align(header_size or 2128, page_size)
            ramdisk_blob = raw[offset : offset + v_ramdisk_sz] if v_ramdisk_sz else b""
            offset += _align(v_ramdisk_sz, page_size)
            dtb_blob = raw[offset : offset + dtb_size] if dtb_size else b""
            offset += _align(dtb_size, page_size)

            ramdisks: list[tuple[str, bytes]] = []
            bootconfig = ""

            if header_version >= 4 and len(raw) >= 2128:
                table_size, entry_num, entry_sz, bootconfig_size = struct.unpack_from("<4I", raw, 2112)
                offset += _align(table_size, page_size)
                if bootconfig_size > 0 and offset + bootconfig_size <= len(raw):
                    bootconfig = (
                        raw[offset : offset + bootconfig_size].decode("utf-8", errors="replace").strip()
                    )

                table_offset = (
                    _align(header_size, page_size)
                    + _align(v_ramdisk_sz, page_size)
                    + _align(dtb_size, page_size)
                )
                for idx in range(entry_num):
                    eo = table_offset + idx * entry_sz
                    if eo + 24 > len(raw):
                        break
                    r_size, r_off, r_type = struct.unpack_from("<3I", raw, eo)
                    r_name = raw[eo + 12 : eo + 28].split(b"\0", 1)[0].decode("utf-8", errors="replace")
                    label = f"vendor_ramdisk{idx:02d}" + (f"_{r_name}" if r_name else f"_type{r_type}")
                    ramdisks.append((label, ramdisk_blob[r_off : r_off + r_size]))
            elif ramdisk_blob:
                ramdisks.append(("vendor_ramdisk", ramdisk_blob))

            return {
                "format": "vendor_boot",
                "header_version": header_version,
                "page_size": page_size,
                "name": name,
                "cmdline": cmdline,
                "bootconfig": bootconfig,
                "vendor_ramdisk_size": v_ramdisk_sz,
                "dtb_size": dtb_size,
                "dtb": dtb_blob,
                "ramdisks": ramdisks,
            }
        except (struct.error, IndexError, ValueError) as exc:
            return {"format": "vendor_boot", "parse_error": str(exc)}

    return {"parse_error": f"Unknown boot image magic: {raw[:8].hex()}"}


def parse_avb_vbmeta(path: Path) -> dict[str, Any]:
    """Parse Android Verified Boot (`AVB0`) vbmeta header and auxiliary descriptors."""
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return {"parse_error": str(exc)}

    if len(raw) < 256 or raw[:4] != AVB_MAGIC:
        return {"parse_error": "Missing AVB0 magic or truncated header"}

    try:
        (
            _magic,
            req_major,
            req_minor,
            auth_size,
            aux_size,
            alg_type,
            _hash_off,
            _hash_sz,
            _sig_off,
            _sig_sz,
            _pk_off,
            _pk_sz,
            _pkm_off,
            _pkm_sz,
            desc_off,
            desc_sz,
            rollback_index,
            flags,
            rollback_index_location,
            release_raw,
        ) = struct.unpack_from(">4s2I2QI10QQII48s", raw, 0)
    except struct.error as exc:
        return {"parse_error": str(exc)}

    release_str = release_raw.split(b"\0", 1)[0].decode("utf-8", errors="replace")
    aux_start = 256 + auth_size
    aux_end = aux_start + aux_size
    descriptors: list[dict[str, Any]] = []

    if aux_end <= len(raw) and desc_off + desc_sz <= aux_size:
        pos = aux_start + desc_off
        end = pos + desc_sz
        while pos + 16 <= end:
            tag, num_bytes_following = struct.unpack_from(">QQ", raw, pos)
            body_start = pos + 16
            body_end = body_start + num_bytes_following
            if body_end > end:
                break
            body = raw[body_start:body_end]
            pos = _align(body_end, 8)

            try:
                if tag == 0 and len(body) >= 16:  # Property
                    k_len, v_len = struct.unpack_from(">QQ", body, 0)
                    key = body[16 : 16 + k_len].decode("utf-8", errors="replace")
                    val = body[16 + k_len + 1 : 16 + k_len + 1 + v_len].decode("utf-8", errors="replace")
                    descriptors.append({"type": "property", "key": key, "value": val})
                elif tag == 1 and len(body) >= 164:  # Hashtree (AvbHashtreeDescriptor minus 16B header)
                    part_len = struct.unpack_from(">I", body, 88)[0]
                    part_name = body[164 : 164 + part_len].decode("utf-8", errors="replace")
                    descriptors.append({"type": "hashtree", "partition": part_name})
                elif tag == 2 and len(body) >= 116:  # Hash (AvbHashDescriptor minus 16B header)
                    img_size, hash_alg_b, part_len, salt_len, digest_len = struct.unpack_from(
                        ">Q32sIII", body, 0
                    )
                    off = 116
                    part_name = body[off : off + part_len].decode("utf-8", errors="replace")
                    off += part_len + salt_len
                    digest = body[off : off + digest_len].hex()
                    descriptors.append(
                        {
                            "type": "hash",
                            "partition": part_name,
                            "image_size": img_size,
                            "algorithm": hash_alg_b.split(b"\0", 1)[0].decode("ascii", errors="replace"),
                            "digest": digest,
                        }
                    )
                elif tag == 3 and len(body) >= 8:  # Kernel cmdline
                    kflags, cmd_len = struct.unpack_from(">II", body, 0)
                    cmd = body[8 : 8 + cmd_len].decode("utf-8", errors="replace")
                    descriptors.append({"type": "cmdline", "flags": kflags, "value": cmd})
                elif tag == 4 and len(body) >= 76:  # Chain partition (AvbChainPartitionDescriptor minus 16B)
                    rb_loc, part_len, _pk_len = struct.unpack_from(">III", body, 0)
                    part_name = body[76 : 76 + part_len].decode("utf-8", errors="replace")
                    descriptors.append(
                        {
                            "type": "chain_partition",
                            "partition": part_name,
                            "rollback_index_location": rb_loc,
                        }
                    )
                else:
                    descriptors.append({"type": f"tag_{tag}", "size": num_bytes_following})
            except (struct.error, IndexError):
                descriptors.append({"type": f"tag_{tag}", "size": num_bytes_following})

    return {
        "avb_version": f"{req_major}.{req_minor}",
        "algorithm": AVB_ALGORITHMS.get(alg_type, str(alg_type)),
        "rollback_index": rollback_index,
        "rollback_index_location": rollback_index_location,
        "flags": flags,
        "release_string": release_str,
        "descriptors": descriptors,
    }


def extract_fdt_blobs(payload: bytes) -> list[dict[str, Any]]:
    """Extract FDT blobs from an Android DTBO image or wrapped/concatenated DTB stream."""
    if not payload:
        return []
    blobs: list[dict[str, Any]] = []

    if len(payload) >= 32 and struct.unpack_from(">I", payload, 0)[0] == DTBO_MAGIC:
        try:
            _magic, _tot, _hsz, esz, count, eoff, _psz, _ver = struct.unpack_from(">8I", payload, 0)
            for idx in range(count):
                eo = eoff + idx * esz
                if eo + 32 > len(payload):
                    break
                dt_size, dt_offset, dt_id, dt_rev = struct.unpack_from(">4I", payload, eo)
                if dt_offset + dt_size > len(payload) or dt_size < 40:
                    continue
                blob = payload[dt_offset : dt_offset + dt_size]
                if struct.unpack_from(">I", blob, 0)[0] == FDT_MAGIC:
                    blobs.append(
                        {
                            "index": idx,
                            "dt_id": dt_id,
                            "dt_rev": dt_rev,
                            "dtb": blob,
                            "sha256": hashlib.sha256(blob).hexdigest(),
                        }
                    )
            return blobs
        except struct.error:
            pass

    # Raw/MTK-wrapped/concatenated FDT scan.
    idx = 0
    pos = 0
    magic_bytes = struct.pack(">I", FDT_MAGIC)
    while pos < len(payload):
        hit = payload.find(magic_bytes, pos)
        if hit < 0 or hit + 40 > len(payload):
            break
        totalsize, off_struct, _off_strings, _off_rsv, version = struct.unpack_from(">5I", payload, hit + 4)
        if 40 <= totalsize <= len(payload) - hit and 16 <= version <= 20 and off_struct < totalsize:
            blob = payload[hit : hit + totalsize]
            blobs.append(
                {
                    "index": idx,
                    "offset": hit,
                    "dtb": blob,
                    "sha256": hashlib.sha256(blob).hexdigest(),
                }
            )
            idx += 1
            pos = hit + totalsize
        else:
            pos = hit + 4
    return blobs


def decompile_dtb_to_dts(dtb_bytes: bytes) -> str | None:
    """Decompile a single FDT blob to sorted/canonical DTS source using `dtc`."""
    dtc_bin = shutil.which("dtc")
    if not dtc_bin:
        return None
    res = subprocess.run(
        [dtc_bin, "-q", "-s", "-I", "dtb", "-O", "dts"],
        input=dtb_bytes,
        capture_output=True,
        check=False,
    )
    if res.returncode != 0 or not res.stdout:
        return None
    return res.stdout.decode("utf-8", errors="replace")


def parse_dts_tree(dts_text: str) -> dict[str, dict[str, str]]:
    """Parse DTS text into `{node_path: {prop_name: value_expr}}` for structural diffing."""
    nodes: dict[str, dict[str, str]] = {}
    stack: list[str] = []
    cur_path = "/"
    nodes["/"] = {}

    for raw_line in dts_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("//") or line.startswith("/*") or line.startswith("/dts-v1/"):
            continue
        if line.endswith("{"):
            node_name = line[:-1].strip()
            if node_name == "/":
                stack = [""]
                cur_path = "/"
            else:
                if ":" in node_name and not node_name.startswith("&"):
                    node_name = node_name.split(":", 1)[1].strip()
                stack.append(node_name)
                cur_path = "/" + "/".join(part for part in stack if part)
                cur_path = cur_path or "/"
            nodes.setdefault(cur_path, {})
            continue
        if line == "};" or line == "}":
            if stack:
                stack.pop()
            cur_path = "/" + "/".join(part for part in stack if part)
            cur_path = cur_path or "/"
            continue
        if line.endswith(";"):
            stmt = line[:-1].strip()
            if "=" in stmt:
                k, v = stmt.split("=", 1)
                nodes[cur_path][k.strip()] = v.strip()
            elif stmt:
                nodes[cur_path][stmt] = "<flag>"
    return nodes


_MODINFO_KEYS = ("vermagic", "description", "depends", "license", "srcversion", "author", "intree")


def extract_ko_modinfo(ko_bytes: bytes) -> dict[str, str]:
    """Extract `.modinfo` metadata strings from an ELF kernel module `.ko`."""
    info: dict[str, str] = {}
    if not ko_bytes.startswith(b"\x7fELF"):
        return info
    try:
        ei_class = ko_bytes[4]
        endian = "<" if ko_bytes[5] == 1 else ">"
        if ei_class == 2 and len(ko_bytes) >= 64:
            e_shoff = struct.unpack_from(f"{endian}Q", ko_bytes, 40)[0]
            e_shentsize, e_shnum, e_shstrndx = struct.unpack_from(f"{endian}HHH", ko_bytes, 58)
            shdr_fmt = f"{endian}IIQQQQIIQQ"
        elif ei_class == 1 and len(ko_bytes) >= 52:
            e_shoff = struct.unpack_from(f"{endian}I", ko_bytes, 32)[0]
            e_shentsize, e_shnum, e_shstrndx = struct.unpack_from(f"{endian}HHH", ko_bytes, 46)
            shdr_fmt = f"{endian}IIIIIIIIII"
        else:
            return info

        modinfo_blob = b""
        if e_shoff and e_shnum and e_shstrndx < e_shnum:
            str_hdr = struct.unpack_from(shdr_fmt, ko_bytes, e_shoff + e_shstrndx * e_shentsize)
            str_off, str_sz = str_hdr[4], str_hdr[5]
            shstrtab = ko_bytes[str_off : str_off + str_sz]
            for idx in range(e_shnum):
                off = e_shoff + idx * e_shentsize
                if off + struct.calcsize(shdr_fmt) > len(ko_bytes):
                    break
                sh = struct.unpack_from(shdr_fmt, ko_bytes, off)
                name_end = shstrtab.find(b"\0", sh[0])
                sec_name = shstrtab[sh[0] : name_end] if name_end >= 0 else b""
                if sec_name == b".modinfo":
                    modinfo_blob = ko_bytes[sh[4] : sh[4] + sh[5]]
                    break

        if not modinfo_blob:
            # Fallback scan for vermagic= in stripped modules.
            m = re.search(rb"vermagic=([^\x00]+)", ko_bytes)
            if m:
                info["vermagic"] = m.group(1).decode("utf-8", errors="replace")
            return info

        for token in modinfo_blob.split(b"\0"):
            if b"=" not in token:
                continue
            k_b, v_b = token.split(b"=", 1)
            k = k_b.decode("utf-8", errors="replace")
            if k in _MODINFO_KEYS:
                info[k] = v_b.decode("utf-8", errors="replace")
    except (struct.error, IndexError, ValueError):
        return info
    return info
