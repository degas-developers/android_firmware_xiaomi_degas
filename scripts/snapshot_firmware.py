#!/usr/bin/env python3
"""Build deterministic `snapshot.json.gz` metadata snapshots for firmware releases."""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import gzip
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts import extract_firmware  # noqa: E402
from scripts.lib import DEFAULT_CONFIG_PATH, DEFAULT_MANIFESTS_DIR  # noqa: E402
from scripts.lib.apk_elf import (  # noqa: E402
    extract_firmware_blob_banners,
    inspect_elf_file,
    inspect_package_file,
)
from scripts.lib.boot_dtb import (  # noqa: E402
    decompile_dtb_to_dts,
    decompress_payload,
    extract_fdt_blobs,
    extract_ko_modinfo,
    iter_cpio_newc,
    parse_avb_vbmeta,
    unpack_boot_image,
)
from scripts.lib.config import DeviceConfig, load_config  # noqa: E402
from scripts.lib.github_api import GitHubClient  # noqa: E402
from scripts.lib.log import configure_logging  # noqa: E402
from scripts.lib.manifest import find_build  # noqa: E402
from scripts.lib.parser import parse_fastboot_filename  # noqa: E402
from scripts.lib.sparse_lp import stream_extract_super_partitions  # noqa: E402

EROFS_SUPER_MAGIC = 0xE0F5E1E2
EXT4_SUPER_MAGIC = 0xEF53
IO_CHUNK_SIZE = 1024 * 1024
LINUX_BANNER_RE = re.compile(rb"Linux version [^\x00\n]{8,512}")
BANNER_IMAGE_NAMES = {"modem.img", "lk.img"}
ELF_PATH_RE = re.compile(r"(?:^|/)(?:bin|sbin|xbin|lib|lib64)/|\.so(?:\.\d+)*$")


def find_system_tool(name: str) -> str | None:
    """Locate a native tool on PATH or in standard sbin directories."""
    found = shutil.which(name)
    if found:
        return found
    for prefix in ("/usr/sbin", "/sbin", "/usr/local/sbin"):
        cand = Path(prefix) / name
        if cand.is_file() and os.access(cand, os.X_OK):
            return str(cand)
    return None


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(IO_CHUNK_SIZE):
            h.update(chunk)
    return h.hexdigest()


def write_snapshot_gz(snapshot: dict[str, Any], output_path: Path) -> str:
    """Write deterministic gzip-compressed JSON (`mtime=0`) and return its SHA-256 hex."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(f".{output_path.name}.{os.getpid()}.tmp")
    payload = json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
    with tmp_path.open("wb") as raw_fh:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw_fh, compresslevel=9, mtime=0) as gz:
            gz.write(payload)
    os.replace(tmp_path, output_path)
    return _sha256_file(output_path)


def read_snapshot_gz(path: Path) -> dict[str, Any]:
    """Load a `snapshot.json.gz` (or uncompressed JSON snapshot)."""
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            return json.load(fh)
    return json.loads(path.read_text(encoding="utf-8"))


def _parse_kv_text(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        k, v = stripped.split("=", 1)
        out[k.strip()] = v.strip()
    return out


def _parse_scatter_partitions(path: Path) -> list[dict[str, str]]:
    """Extract partition layout entries from MTK scatter TXT or XML."""
    text = path.read_text(encoding="utf-8", errors="replace")
    entries: list[dict[str, str]] = []
    if path.suffix.lower() == ".xml":
        try:
            root = ET.fromstring(text)
            for node in root.iter("partition_index"):
                name = (node.findtext("partition_name") or "").strip()
                if not name:
                    continue
                entries.append(
                    {
                        "partition_name": name,
                        "file_name": (node.findtext("file_name") or "").strip(),
                        "linear_start_addr": (node.findtext("linear_start_addr") or "").strip(),
                        "partition_size": (node.findtext("partition_size") or "").strip(),
                    }
                )
        except ET.ParseError:
            return []
        return entries

    current: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- partition_index:"):
            if current.get("partition_name"):
                entries.append(current)
            current = {}
        elif ":" in stripped:
            k, v = stripped.split(":", 1)
            key = k.strip()
            if key in ("partition_name", "file_name", "linear_start_addr", "partition_size"):
                current[key] = v.strip()
    if current.get("partition_name"):
        entries.append(current)
    return entries


def snapshot_extracted_tree(
    root: Path,
    config: DeviceConfig,
) -> dict[str, Any]:
    """Walk an extracted filesystem tree into deterministic metadata, texts, props, APKs, and ELFs."""
    text_res = [re.compile(pat) for pat in config.diff.text_file_patterns]
    max_text_bytes = config.diff.max_text_file_bytes

    entries: dict[str, dict[str, Any]] = {}
    texts: dict[str, str] = {}
    props: dict[str, dict[str, str]] = {}
    packages: dict[str, dict[str, Any]] = {}
    elf_files: dict[str, dict[str, Any]] = {}
    kernel_modules: dict[str, dict[str, str]] = {}

    hash_targets: list[str] = []
    pkg_targets: list[str] = []
    elf_targets: list[str] = []

    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames.sort()
        filenames.sort()
        for name in dirnames + filenames:
            full = Path(dirpath) / name
            rel = full.relative_to(root).as_posix()
            st = full.lstat()
            if full.is_symlink():
                entries[rel] = {"t": "l", "target": os.readlink(full)}
            elif full.is_dir():
                entries[rel] = {"t": "d", "mode": oct(st.st_mode & 0o7777)}
            elif full.is_file():
                entries[rel] = {
                    "t": "f",
                    "size": st.st_size,
                    "mode": oct(st.st_mode & 0o7777),
                }
                hash_targets.append(rel)

                lower_name = name.lower()
                if lower_name.endswith((".apk", ".apex")):
                    pkg_targets.append(rel)
                elif lower_name.endswith(".ko"):
                    try:
                        kernel_modules[rel] = extract_ko_modinfo(full.read_bytes())
                    except OSError:
                        kernel_modules[rel] = {}
                elif ELF_PATH_RE.search(rel) or (st.st_mode & 0o111):
                    elf_targets.append(rel)

                if st.st_size <= max_text_bytes and any(rx.search(name) for rx in text_res):
                    try:
                        raw = full.read_bytes()
                    except OSError:
                        raw = b""
                    if raw and b"\0" not in raw[:8192]:
                        text = raw.decode("utf-8", errors="replace")
                        texts[rel] = text
                        if lower_name.endswith(".prop"):
                            props[rel] = _parse_kv_text(text)

    workers = min(8, max(2, (os.cpu_count() or 2)))
    with cf.ThreadPoolExecutor(max_workers=workers) as pool:
        for rel, digest in zip(hash_targets, pool.map(lambda r: _sha256_file(root / r), hash_targets)):
            entries[rel]["sha256"] = digest
        for rel, meta in zip(pkg_targets, pool.map(lambda r: inspect_package_file(root / r), pkg_targets)):
            packages[rel] = meta
        for rel, emeta in zip(elf_targets, pool.map(lambda r: inspect_elf_file(root / r), elf_targets)):
            if emeta is not None:
                elf_files[rel] = emeta

    return {
        "entries": entries,
        "texts": texts,
        "props": props,
        "packages": packages,
        "elf": elf_files,
        "kernel_modules": kernel_modules,
    }


def _inspect_boot_artifacts(
    boot_paths: dict[str, Path],
    dtbo_path: Path | None,
    *,
    allow_partial: bool,
    logger: Any,
) -> tuple[dict[str, Any], dict[str, Any]]:
    boot_out: dict[str, Any] = {}
    dt_out: dict[str, Any] = {}

    need_dtc = False
    for name in ("boot", "init_boot", "vendor_boot"):
        img_path = boot_paths.get(name)
        if not img_path or not img_path.is_file():
            continue
        parsed = unpack_boot_image(img_path)
        entry: dict[str, Any] = {
            k: v
            for k, v in parsed.items()
            if k not in ("kernel", "ramdisks", "dtb")
        }

        kernel_bytes = parsed.get("kernel") or b""
        if kernel_bytes:
            kraw, kcodec = decompress_payload(kernel_bytes)
            m = LINUX_BANNER_RE.search(kraw)
            entry["kernel_codec"] = kcodec
            entry["kernel_uncompressed_size"] = len(kraw)
            entry["kernel_sha256"] = hashlib.sha256(kraw).hexdigest()
            entry["linux_version"] = m.group(0).decode("utf-8", errors="replace") if m else None

        ramdisk_entries: dict[str, Any] = {}
        ramdisk_texts: dict[str, str] = {}
        ramdisk_modules: dict[str, dict[str, str]] = {}
        for rlabel, rbytes in parsed.get("ramdisks", []):
            rraw, rcodec = decompress_payload(rbytes)
            r_files: dict[str, Any] = {}
            for item in iter_cpio_newc(rraw):
                ipath = item["path"]
                if item["type"] == "f":
                    data = item["data"]
                    r_files[ipath] = {
                        "t": "f",
                        "size": item["size"],
                        "mode": item["mode"],
                        "sha256": hashlib.sha256(data).hexdigest(),
                    }
                    if ipath.endswith(".ko"):
                        ramdisk_modules[ipath] = extract_ko_modinfo(data)
                    elif (
                        ipath.endswith((".prop", ".rc"))
                        or Path(ipath).name.startswith("fstab")
                        or ipath.endswith("_contexts")
                    ) and len(data) <= 512 * 1024 and b"\0" not in data[:4096]:
                        ramdisk_texts[f"{rlabel}:{ipath}"] = data.decode("utf-8", errors="replace")
                elif item["type"] == "l":
                    r_files[ipath] = {"t": "l", "mode": item["mode"], "target": item["target"]}
                else:
                    r_files[ipath] = {"t": item["type"], "mode": item["mode"]}
            ramdisk_entries[rlabel] = {
                "codec": rcodec,
                "uncompressed_size": len(rraw),
                "entries": r_files,
            }

        entry["ramdisks"] = ramdisk_entries
        entry["ramdisk_texts"] = ramdisk_texts
        entry["ramdisk_modules"] = ramdisk_modules
        boot_out[name] = entry

        dtb_bytes = parsed.get("dtb") or b""
        if dtb_bytes:
            blobs = extract_fdt_blobs(dtb_bytes)
            if blobs:
                need_dtc = True
            for blob in blobs:
                key = f"{name}_dtb_{blob['index']}"
                dts = decompile_dtb_to_dts(blob["dtb"])
                dt_out[key] = {
                    "sha256": blob["sha256"],
                    "size_bytes": len(blob["dtb"]),
                    "dts": dts,
                }

    if dtbo_path and dtbo_path.is_file():
        dtbo_blobs = extract_fdt_blobs(dtbo_path.read_bytes())
        if dtbo_blobs:
            need_dtc = True
        for blob in dtbo_blobs:
            key = f"dtbo_{blob['index']}"
            dts = decompile_dtb_to_dts(blob["dtb"])
            dt_out[key] = {
                "sha256": blob["sha256"],
                "size_bytes": len(blob["dtb"]),
                "dt_id": blob.get("dt_id"),
                "dt_rev": blob.get("dt_rev"),
                "dts": dts,
            }

    if need_dtc and not shutil.which("dtc"):
        msg = "Missing 'dtc' (device-tree-compiler) required to decompile DTB/DTBO blobs"
        if not allow_partial:
            raise RuntimeError(msg)
        if logger:
            logger.warning("%s; continuing with --allow-partial (hashes only)", msg)

    return boot_out, dt_out


def _detect_fs_type(img_path: Path) -> str:
    try:
        with img_path.open("rb") as fh:
            fh.seek(1024)
            sb = fh.read(64)
        if len(sb) >= 4 and struct.unpack_from("<I", sb, 0)[0] == EROFS_SUPER_MAGIC:
            return "erofs"
        if len(sb) >= 0x3A and struct.unpack_from("<H", sb, 0x38)[0] == EXT4_SUPER_MAGIC:
            return "ext4"
    except OSError:
        pass
    return "unknown"


def _extract_logical_partition(
    logical: str,
    img_path: Path,
    mnt_dir: Path,
    *,
    allow_partial: bool,
    logger: Any,
) -> bool:
    fs_type = _detect_fs_type(img_path)
    if fs_type == "ext4":
        debugfs = find_system_tool("debugfs")
        if not debugfs:
            msg = f"Missing 'debugfs' (e2fsprogs) required to extract ext4 partition '{logical}'"
            if not allow_partial:
                raise RuntimeError(msg)
            if logger:
                logger.warning("%s; continuing with --allow-partial", msg)
            return False
        if logger:
            logger.info("Extracting EXT4 partition '%s'...", logical)
        res = subprocess.run(
            [debugfs, "-R", f'rdump / "{mnt_dir}"', str(img_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            err_msg = res.stderr.strip()[-300:]
            if not allow_partial:
                raise RuntimeError(f"debugfs failed on '{logical}': {err_msg}")
            if logger:
                logger.warning("debugfs failed on '%s': %s", logical, err_msg)
            return False
        return True

    fsck_erofs = find_system_tool("fsck.erofs")
    if not fsck_erofs:
        msg = "Missing 'fsck.erofs' (erofs-utils) required to extract super dynamic partitions"
        if not allow_partial:
            raise RuntimeError(msg)
        if logger:
            logger.warning("%s; continuing with --allow-partial", msg)
        return False
    if logger:
        logger.info("Extracting EROFS partition '%s'...", logical)
    res = subprocess.run(
        [fsck_erofs, f"--extract={mnt_dir}", "--no-preserve", str(img_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if res.returncode != 0:
        err_msg = res.stderr.strip()[-300:]
        if not allow_partial:
            raise RuntimeError(f"fsck.erofs failed on '{logical}': {err_msg}")
        if logger:
            logger.warning("fsck.erofs failed on '%s': %s", logical, err_msg)
        return False
    return True


def _build_snapshot_core(
    *,
    layout: dict[str, Any],
    asset_locator: Any,
    config: DeviceConfig,
    manifests_dir: Path,
    version: str | None,
    work_root: Path,
    allow_partial: bool,
    cleanup_obtained: bool,
    logger: Any,
) -> dict[str, Any]:
    files = layout.get("files", [])
    by_basename: dict[str, dict[str, Any]] = {Path(f["path"]).name: f for f in files}

    resolved_version = version or layout.get("version") or "unknown"
    region: str | None = None
    build_meta: dict[str, Any] = {}
    try:
        region, _, build_meta = find_build(config, resolved_version, manifests_dir)
    except KeyError:
        if layout.get("archive_filename"):
            try:
                parsed = parse_fastboot_filename(layout["archive_filename"], config)
                region = parsed.region
                build_meta = {
                    "build_date": parsed.build_date,
                    "android": parsed.android,
                    "hyperos": parsed.hyperos,
                }
            except ValueError:
                pass
        if not region:
            region = config.region_by_version(resolved_version)

    fastboot_files: dict[str, dict[str, Any]] = {}
    for rec in files:
        fastboot_files[rec["path"]] = {
            "size_bytes": rec.get("size_bytes", 0),
            "sha256": rec.get("sha256"),
            "split": bool(rec.get("split", False)),
        }

    # Anti-rollback, misc, scripts, scatter.
    anti_version: str | None = None
    misc_info: dict[str, str] = {}
    scripts_text: dict[str, str] = {}
    scatter_partitions: list[dict[str, str]] = []

    def _get_small(basename: str) -> Path | None:
        if basename not in by_basename:
            return None
        return asset_locator(by_basename[basename])

    anti_path = _get_small("anti_version.txt")
    if anti_path and anti_path.is_file():
        anti_version = anti_path.read_text(encoding="utf-8", errors="replace").strip()
        if cleanup_obtained:
            anti_path.unlink(missing_ok=True)

    misc_path = _get_small("misc.txt")
    if misc_path and misc_path.is_file():
        misc_info = _parse_kv_text(misc_path.read_text(encoding="utf-8", errors="replace"))
        if cleanup_obtained:
            misc_path.unlink(missing_ok=True)

    for script_name in (
        "flash_all.sh",
        "flash_all_except_storage.sh",
        "flash_all_lock.sh",
        "crclist.txt",
        "sparsecrclist.txt",
    ):
        sp = _get_small(script_name)
        if sp and sp.is_file():
            scripts_text[script_name] = sp.read_text(encoding="utf-8", errors="replace")
            if cleanup_obtained:
                sp.unlink(missing_ok=True)

    for scatter_name in sorted(by_basename):
        if "scatter" in scatter_name.lower() and scatter_name.lower().endswith((".txt", ".xml")):
            scp = _get_small(scatter_name)
            if scp and scp.is_file():
                parsed_scatter = _parse_scatter_partitions(scp)
                if parsed_scatter and not scatter_partitions:
                    scatter_partitions = parsed_scatter
                if cleanup_obtained:
                    scp.unlink(missing_ok=True)

    # AVB vbmeta images.
    vbmeta_out: dict[str, Any] = {}
    for vb_name in sorted(by_basename):
        if vb_name.startswith("vbmeta") and vb_name.endswith(".img"):
            vbp = _get_small(vb_name)
            if vbp and vbp.is_file():
                vbmeta_out[vb_name] = parse_avb_vbmeta(vbp)
                if cleanup_obtained:
                    vbp.unlink(missing_ok=True)

    # Firmware blob banners.
    for rec in files:
        bname = Path(rec["path"]).name
        if bname in BANNER_IMAGE_NAMES or bname.lower().startswith("preloader"):
            blob_path = asset_locator(rec)
            if blob_path and blob_path.is_file():
                banners = extract_firmware_blob_banners(bname, blob_path)
                if banners:
                    fastboot_files[rec["path"]]["banners"] = banners
                if cleanup_obtained:
                    blob_path.unlink(missing_ok=True)

    # Boot, init_boot, vendor_boot, dtbo.
    boot_paths: dict[str, Path] = {}
    for bkey, fname in (
        ("boot", "boot.img"),
        ("init_boot", "init_boot.img"),
        ("vendor_boot", "vendor_boot.img"),
    ):
        bp = _get_small(fname)
        if bp and bp.is_file():
            boot_paths[bkey] = bp
    dtbo_path = _get_small("dtbo.img")
    boot_out, dt_out = _inspect_boot_artifacts(
        boot_paths,
        dtbo_path,
        allow_partial=allow_partial,
        logger=logger,
    )
    if cleanup_obtained:
        for bp in boot_paths.values():
            bp.unlink(missing_ok=True)
        if dtbo_path:
            dtbo_path.unlink(missing_ok=True)

    # Super & logical EROFS partitions.
    super_info: dict[str, Any] = {}
    partitions_out: dict[str, Any] = {}
    super_rec = by_basename.get("super.img")
    if super_rec:
        super_parts = asset_locator(super_rec)
        if not isinstance(super_parts, list):
            super_parts = [super_parts]
        super_parts = [Path(p) for p in super_parts if p is not None]
        missing_super = [p for p in super_parts if not p.is_file()]
        if missing_super:
            if not allow_partial:
                raise FileNotFoundError(f"Missing super.img asset: {missing_super[0]}")
            if logger:
                logger.warning("Missing %s; skipping super extraction (--allow-partial)", missing_super[0])
            super_parts = []

        if super_parts:
            lp_dir = work_root / "lp"
            if logger:
                logger.info("Streaming super.img (%d part(s)) into logical partitions...", len(super_parts))
            extracted = stream_extract_super_partitions(super_parts, lp_dir, slot_suffix="_a")
            super_info = extracted["lp"]

            if cleanup_obtained:
                for sp in super_parts:
                    sp.unlink(missing_ok=True)

            for logical, img_path in sorted(extracted["files"].items()):
                mnt_dir = work_root / f"mnt_{logical}"
                shutil.rmtree(mnt_dir, ignore_errors=True)
                mnt_dir.mkdir(parents=True, exist_ok=True)
                ok = _extract_logical_partition(
                    logical,
                    img_path,
                    mnt_dir,
                    allow_partial=allow_partial,
                    logger=logger,
                )
                img_path.unlink(missing_ok=True)
                if ok:
                    partitions_out[logical] = snapshot_extracted_tree(mnt_dir, config)
                else:
                    partitions_out[logical] = {"parse_error": "extraction skipped or failed"}
                shutil.rmtree(mnt_dir, ignore_errors=True)
            shutil.rmtree(lp_dir, ignore_errors=True)

    return {
        "schema_version": 1,
        "device": config.codename,
        "version": resolved_version,
        "region": region,
        "build_date": build_meta.get("build_date") or misc_info.get("userdata_version", "")[:8],
        "android": build_meta.get("android"),
        "hyperos": build_meta.get("hyperos"),
        "anti_version": anti_version,
        "misc": misc_info,
        "fastboot_files": fastboot_files,
        "fastboot_scripts": scripts_text,
        "scatter_partitions": scatter_partitions,
        "vbmeta": vbmeta_out,
        "boot": boot_out,
        "device_tree": dt_out,
        "super": super_info,
        "partitions": partitions_out,
    }


def build_snapshot_from_assets_dir(
    assets_dir: Path,
    *,
    config: DeviceConfig,
    manifests_dir: Path = DEFAULT_MANIFESTS_DIR,
    version: str | None = None,
    work_dir: Path | None = None,
    allow_partial: bool = False,
    logger: Any = None,
) -> dict[str, Any]:
    """Build a snapshot directly from a local staged assets directory (`layout.json` + assets)."""
    layout_path = assets_dir / "layout.json"
    if not layout_path.is_file():
        raise FileNotFoundError(f"Missing layout.json in {assets_dir}")
    layout = json.loads(layout_path.read_text(encoding="utf-8"))

    def _locate(rec: dict[str, Any]) -> Path | list[Path] | None:
        if rec.get("empty"):
            return None
        if rec.get("split"):
            return [assets_dir / p["asset"] for p in rec.get("parts", [])]
        if rec.get("asset"):
            return assets_dir / rec["asset"]
        return None

    if work_dir:
        work_dir.mkdir(parents=True, exist_ok=True)
        return _build_snapshot_core(
            layout=layout,
            asset_locator=_locate,
            config=config,
            manifests_dir=manifests_dir,
            version=version,
            work_root=work_dir,
            allow_partial=allow_partial,
            cleanup_obtained=False,
            logger=logger,
        )

    with tempfile.TemporaryDirectory(prefix="degas_snap_", dir=assets_dir.resolve().parent) as tmp:
        return _build_snapshot_core(
            layout=layout,
            asset_locator=_locate,
            config=config,
            manifests_dir=manifests_dir,
            version=version,
            work_root=Path(tmp),
            allow_partial=allow_partial,
            cleanup_obtained=False,
            logger=logger,
        )


def build_snapshot_from_archive(
    archive_path: Path,
    *,
    config: DeviceConfig,
    manifests_dir: Path = DEFAULT_MANIFESTS_DIR,
    version: str | None = None,
    work_dir: Path | None = None,
    allow_partial: bool = False,
    logger: Any = None,
) -> dict[str, Any]:
    """Extract a fastboot `.tgz` locally to a temporary workspace and snapshot it."""

    def _run(root: Path) -> dict[str, Any]:
        assets_dir = root / "assets"
        extract_firmware.stage_firmware_assets(
            archive_path,
            assets_dir,
            split_bytes=config.split_threshold_bytes,
            version=version,
            delete_archive=False,
        )
        return build_snapshot_from_assets_dir(
            assets_dir,
            config=config,
            manifests_dir=manifests_dir,
            version=version,
            work_dir=root / "snap_work",
            allow_partial=allow_partial,
            logger=logger,
        )

    if work_dir:
        work_dir.mkdir(parents=True, exist_ok=True)
        return _run(work_dir)
    with tempfile.TemporaryDirectory(prefix="degas_snap_tgz_", dir=archive_path.resolve().parent) as tmp:
        return _run(Path(tmp))


def build_snapshot_from_release(
    version: str,
    *,
    config: DeviceConfig,
    manifests_dir: Path = DEFAULT_MANIFESTS_DIR,
    repo: str,
    work_dir: Path | None = None,
    allow_partial: bool = False,
    no_aria2: bool = False,
    release: dict[str, Any] | None = None,
    client: GitHubClient | None = None,
    logger: Any = None,
) -> dict[str, Any]:
    """Stream assets from a published GitHub Release into a snapshot without keeping huge files."""
    gh = client or GitHubClient(repo)
    rel = release if release is not None else gh.get_release_by_tag(version, include_drafts=False)
    if not rel:
        raise RuntimeError(f"Release '{version}' not found in {repo}")
    assets_by_name = {a["name"]: a for a in rel.get("assets", [])}
    if "layout.json" not in assets_by_name:
        raise RuntimeError(f"Release '{version}' is missing layout.json")

    def _run(root: Path) -> dict[str, Any]:
        dl_dir = root / "dl"
        dl_dir.mkdir(parents=True, exist_ok=True)
        layout_file = dl_dir / "layout.json"
        gh.download_asset(assets_by_name["layout.json"], layout_file)
        layout = json.loads(layout_file.read_text(encoding="utf-8"))

        # Pre-batch needed release assets concurrently via aria2c when supported.
        if hasattr(gh, "download_assets_batch"):
            wanted_small = {
                "anti_version.txt",
                "misc.txt",
                "flash_all.sh",
                "flash_all_except_storage.sh",
                "flash_all_lock.sh",
                "crclist.txt",
                "sparsecrclist.txt",
                "boot.img",
                "init_boot.img",
                "vendor_boot.img",
                "dtbo.img",
                "modem.img",
                "lk.img",
            }
            small_batch: list[tuple[dict[str, Any], Path]] = []
            super_batch: list[tuple[dict[str, Any], Path]] = []
            for rec in layout.get("files", []):
                if rec.get("empty"):
                    continue
                bname = Path(rec["path"]).name
                if rec.get("split") and bname == "super.img":
                    for part in rec.get("parts", []):
                        aname = part["asset"]
                        if aname in assets_by_name:
                            super_batch.append((assets_by_name[aname], dl_dir / aname))
                elif (
                    bname in wanted_small
                    or bname.startswith(("vbmeta", "preloader"))
                    or ("scatter" in bname.lower() and bname.endswith((".txt", ".xml")))
                    or bname == "super.img"
                ):
                    aname = rec.get("asset")
                    if aname and aname in assets_by_name:
                        target_list = super_batch if bname == "super.img" else small_batch
                        target_list.append((assets_by_name[aname], dl_dir / aname))

            if small_batch:
                if logger:
                    logger.info(
                        "Batch-downloading %d small/boot asset(s) from %s...",
                        len(small_batch),
                        version,
                    )
                gh.download_assets_batch(small_batch, max_concurrent=8, no_aria2=no_aria2)
            if super_batch:
                if logger:
                    logger.info("Batch-downloading %d super asset(s) from %s...", len(super_batch), version)
                gh.download_assets_batch(super_batch, max_concurrent=5, no_aria2=no_aria2)

        def _fetch_one(asset_name: str) -> Path:
            if asset_name not in assets_by_name:
                raise FileNotFoundError(f"Asset '{asset_name}' missing from release {version}")
            dest = dl_dir / asset_name
            if not dest.is_file():
                if logger:
                    logger.info("Downloading %s from %s...", asset_name, version)
                gh.download_asset(assets_by_name[asset_name], dest)
            return dest

        def _locate(rec: dict[str, Any]) -> Path | list[Path] | None:
            if rec.get("empty"):
                return None
            if rec.get("split"):
                return [_fetch_one(p["asset"]) for p in rec.get("parts", [])]
            if rec.get("asset"):
                return _fetch_one(rec["asset"])
            return None

        return _build_snapshot_core(
            layout=layout,
            asset_locator=_locate,
            config=config,
            manifests_dir=manifests_dir,
            version=version,
            work_root=root / "work",
            allow_partial=allow_partial,
            cleanup_obtained=True,
            logger=logger,
        )

    if work_dir:
        work_dir.mkdir(parents=True, exist_ok=True)
        return _run(work_dir)
    with tempfile.TemporaryDirectory(prefix=f"degas_snap_{version}_", dir=Path.cwd()) as tmp:
        return _run(Path(tmp))


def upload_snapshot_asset(
    version: str,
    snapshot_path: Path,
    *,
    config: DeviceConfig,
    repo: str,
    force: bool = False,
    client: GitHubClient | None = None,
    logger: Any = None,
) -> dict[str, Any]:
    """Upload `snapshot.json.gz` to an existing published GitHub Release."""
    gh = client or GitHubClient(repo)
    if not gh.token:
        raise RuntimeError("No GitHub token found (set GITHUB_TOKEN or GH_TOKEN)")
    release = gh.get_release_by_tag(version, include_drafts=False)
    if not release:
        raise RuntimeError(f"Published release '{version}' not found in {repo}")

    asset_name = snapshot_path.name
    local_size = snapshot_path.stat().st_size
    existing = next((a for a in release.get("assets", []) if a.get("name") == asset_name), None)
    if existing is not None:
        if not force and existing.get("size") == local_size:
            if logger:
                logger.info("Release %s already has %s; skipping upload", version, asset_name)
            return {"version": version, "asset": asset_name, "uploaded": False}
        gh.delete_asset(existing["id"])

    if logger:
        logger.info("Uploading %s to release %s...", asset_name, version)
    uploaded = gh.upload_asset(release, snapshot_path)
    remote_size = uploaded.get("size") if isinstance(uploaded, dict) else None
    if remote_size is not None and remote_size != local_size:
        raise RuntimeError(
            f"Uploaded snapshot size mismatch for {asset_name}: got {remote_size}, expected {local_size}"
        )
    return {
        "version": version,
        "asset": asset_name,
        "size_bytes": remote_size if remote_size is not None else local_size,
        "uploaded": True,
    }


def obtain_or_build_snapshot(
    version: str,
    *,
    config: DeviceConfig,
    manifests_dir: Path,
    repo: str,
    cache_dir: Path,
    work_dir: Path | None = None,
    upload_if_missing: bool = False,
    force_rebuild: bool = False,
    allow_partial: bool = False,
    no_aria2: bool = False,
    release: dict[str, Any] | None = None,
    client: GitHubClient | None = None,
    logger: Any = None,
) -> tuple[Path, dict[str, Any], bool]:
    """Return `(snapshot_path, snapshot_dict, built_fresh)` using local cache, release asset, or build."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached_path = cache_dir / f"{version}.{config.diff.snapshot_asset_name}"
    if cached_path.is_file() and not force_rebuild:
        return cached_path, read_snapshot_gz(cached_path), False

    gh = client or GitHubClient(repo)
    snap_asset_name = config.diff.snapshot_asset_name
    rel = release if release is not None else gh.get_release_by_tag(version, include_drafts=False)
    if not rel:
        raise RuntimeError(f"Published release '{version}' not found in {repo}")

    assets_by_name = {a["name"]: a for a in rel.get("assets", [])}
    if snap_asset_name in assets_by_name and not force_rebuild:
        if logger:
            logger.info("Downloading cached %s from release %s...", snap_asset_name, version)
        gh.download_asset(assets_by_name[snap_asset_name], cached_path)
        return cached_path, read_snapshot_gz(cached_path), False

    snap = build_snapshot_from_release(
        version,
        config=config,
        manifests_dir=manifests_dir,
        repo=repo,
        work_dir=work_dir or (cache_dir.resolve() / f"_work_{version}"),
        allow_partial=allow_partial,
        no_aria2=no_aria2,
        release=rel,
        client=gh,
        logger=logger,
    )
    write_snapshot_gz(snap, cached_path)

    if upload_if_missing:
        stage_upload = cached_path.parent / snap_asset_name
        shutil.copy2(cached_path, stage_upload)
        try:
            upload_snapshot_asset(
                version,
                stage_upload,
                config=config,
                repo=repo,
                force=force_rebuild,
                client=gh,
                logger=logger,
            )
        finally:
            stage_upload.unlink(missing_ok=True)

    return cached_path, snap, True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build deterministic snapshot.json.gz metadata for a Xiaomi 14T (degas) firmware build."
    )
    parser.add_argument(
        "version",
        nargs="?",
        help="Firmware release tag/version (e.g., OS3.0.304.0.WNEMIDC).",
    )
    parser.add_argument(
        "--version",
        dest="version_opt",
        help="Optional explicit firmware version override (for --from-dir / --archive).",
    )
    parser.add_argument(
        "--from-dir",
        type=Path,
        help="Local staged assets directory containing layout.json.",
    )
    parser.add_argument("--archive", type=Path, help="Local fastboot .tgz archive to snapshot.")
    parser.add_argument("-o", "--output", type=Path, help="Output path for snapshot.json.gz.")
    parser.add_argument("--work-dir", type=Path, help="Optional scratch directory.")
    parser.add_argument(
        "--upload",
        action="store_true",
        help="Upload snapshot.json.gz to the GitHub Release.",
    )
    parser.add_argument("--force", action="store_true", help="Replace an existing snapshot asset on upload.")
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="Continue if optional external tools (fsck.erofs, dtc) are missing.",
    )
    parser.add_argument("--no-aria2", action="store_true", help="Force Python stdlib downloader.")
    parser.add_argument("--repo", help="GitHub repository override (owner/repo).")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)
    parser.add_argument("--manifests-dir", type=Path, default=DEFAULT_MANIFESTS_DIR)
    parser.add_argument("--json", action="store_true", dest="json_output")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logger = configure_logging(args.verbose, name="snapshot_firmware")
    config = load_config(args.config)
    repo = config.repository(args.repo)

    version_arg = args.version_opt or args.version
    if not args.from_dir and not args.archive and not version_arg:
        logger.error("Provide a firmware version, --from-dir, or --archive")
        return 1

    try:
        if args.from_dir:
            snap = build_snapshot_from_assets_dir(
                args.from_dir,
                config=config,
                manifests_dir=args.manifests_dir,
                version=version_arg,
                work_dir=args.work_dir,
                allow_partial=args.allow_partial,
                logger=logger,
            )
            default_out = args.from_dir / config.diff.snapshot_asset_name
        elif args.archive:
            snap = build_snapshot_from_archive(
                args.archive,
                config=config,
                manifests_dir=args.manifests_dir,
                version=version_arg,
                work_dir=args.work_dir,
                allow_partial=args.allow_partial,
                logger=logger,
            )
            default_out = Path(f"{snap['version']}.{config.diff.snapshot_asset_name}")
        else:
            if args.work_dir is not None:
                args.work_dir.mkdir(parents=True, exist_ok=True)
                snap = build_snapshot_from_release(
                    version_arg,
                    config=config,
                    manifests_dir=args.manifests_dir,
                    repo=repo,
                    work_dir=args.work_dir,
                    allow_partial=args.allow_partial,
                    no_aria2=args.no_aria2,
                    logger=logger,
                )
            else:
                tmp_parent = args.output.resolve().parent if args.output else Path.cwd()
                tmp_parent.mkdir(parents=True, exist_ok=True)
                with tempfile.TemporaryDirectory(
                    prefix=f"degas_rel_work_{version_arg}_",
                    dir=tmp_parent,
                ) as auto_tmp:
                    snap = build_snapshot_from_release(
                        version_arg,
                        config=config,
                        manifests_dir=args.manifests_dir,
                        repo=repo,
                        work_dir=Path(auto_tmp),
                        allow_partial=args.allow_partial,
                        no_aria2=args.no_aria2,
                        logger=logger,
                    )
            default_out = Path(config.diff.snapshot_asset_name)

        output_path = args.output or default_out
        sha256_hex = write_snapshot_gz(snap, output_path)
        size_bytes = output_path.stat().st_size

        uploaded_info: dict[str, Any] | None = None
        if args.upload:
            target_version = version_arg or snap.get("version")
            if not target_version or target_version == "unknown":
                raise ValueError("Cannot --upload without a valid firmware version")
            if output_path.name != config.diff.snapshot_asset_name:
                with tempfile.TemporaryDirectory(prefix="degas_up_") as tmp:
                    staged = Path(tmp) / config.diff.snapshot_asset_name
                    shutil.copy2(output_path, staged)
                    uploaded_info = upload_snapshot_asset(
                        target_version,
                        staged,
                        config=config,
                        repo=repo,
                        force=args.force,
                        logger=logger,
                    )
            else:
                uploaded_info = upload_snapshot_asset(
                    target_version,
                    output_path,
                    config=config,
                    repo=repo,
                    force=args.force,
                    logger=logger,
                )
    except Exception as exc:
        logger.error("Snapshot failed: %s", exc)
        return 1

    summary = {
        "version": snap.get("version"),
        "region": snap.get("region"),
        "output": str(output_path),
        "size_bytes": size_bytes,
        "sha256": sha256_hex,
        "partition_count": len(snap.get("partitions", {})),
        "uploaded": uploaded_info,
    }
    logger.info(
        "Wrote %s (%d bytes, %d dynamic partitions)",
        output_path,
        size_bytes,
        summary["partition_count"],
    )
    if args.json_output:
        print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
