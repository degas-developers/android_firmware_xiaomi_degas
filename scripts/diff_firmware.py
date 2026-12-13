#!/usr/bin/env python3
"""Compare two firmware snapshots and emit machine-readable JSON and Markdown diff reports."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import posixpath
import re
import shutil
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts import publish_release, snapshot_firmware  # noqa: E402
from scripts.lib import DEFAULT_CONFIG_PATH, DEFAULT_MANIFESTS_DIR  # noqa: E402
from scripts.lib.boot_dtb import parse_dts_tree  # noqa: E402
from scripts.lib.config import DeviceConfig, load_config  # noqa: E402
from scripts.lib.github_api import GitHubClient  # noqa: E402
from scripts.lib.log import configure_logging  # noqa: E402
from scripts.lib.manifest import find_build  # noqa: E402

DT_SUBSYSTEM_PATTERNS = (
    ("regulator", re.compile(r"regulator|ldo|buck|pmic", re.I)),
    ("thermal", re.compile(r"thermal|tsens|cooling", re.I)),
    ("display", re.compile(r"dsi|panel|disp|drm|oled|mipi", re.I)),
    ("camera", re.compile(r"cam|seninf|ois|eeprom|actuator|imgsensor", re.I)),
    ("gpio_pinctrl", re.compile(r"pinctrl|gpio", re.I)),
    ("clock_opp", re.compile(r"clock|clk|opp|dvfs", re.I)),
    ("audio", re.compile(r"audio|snd|codec|tfa|aw88|tas25", re.I)),
    ("modem_rf", re.compile(r"modem|ccci|dpmaif|rf|wifi|bt|conn", re.I)),
    ("battery", re.compile(r"battery|charger|chg|gauge|fg|voltage|vbus", re.I)),
    ("debug", re.compile(r"\bdfd\b|dfd[-_]|etm|coresight|trc|ramdump|aee", re.I)),
    ("cpu_pmu", re.compile(r"\bpmu\b|pmu[-_]|arm,armv[89]-pmu|cortex-a\d+", re.I)),
    ("power", re.compile(r"\bpower\b|power[-_]|pwr", re.I)),
)

CUST_PROP_RE = re.compile(r"(?:^|/)(?:cust|opcust)/.+\.prop$", re.I)
PRIMARY_PROP_PATHS = frozenset(
    {
        "build.prop",
        "etc/build.prop",
        "system/build.prop",
        "default.prop",
        "prop.default",
        "etc/prop.default",
    }
)

CIL_TYPE_RE = re.compile(r"^\(type\s+([^\s()]+)\)")
CIL_TYPEATTR_RE = re.compile(r"^\(typeattribute\s+([^\s()]+)\)")
CIL_ALLOW_RE = re.compile(r"^\((?:allow|allowx|neverallow|dontaudit|auditallow)\s")


def diff_asset_names(from_version: str, to_version: str) -> tuple[str, str]:
    """Return canonical `(md_asset_name, json_asset_name)` for a pair."""
    stem = f"diff-{from_version}-to-{to_version}"
    return f"{stem}.md", f"{stem}.json"


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def _norm_rel(path_str: str) -> str:
    cleaned = posixpath.normpath(path_str.lstrip("/"))
    return "" if cleaned == "." else cleaned


def _parse_int_opt(val: Any) -> int | None:
    if val is None or isinstance(val, bool):
        return None
    s = str(val).strip()
    if not s:
        return None
    try:
        return int(s, 0)
    except ValueError:
        return None


def _fmt_bytes_delta(delta: int) -> str:
    sign = "+" if delta > 0 else ""
    abs_val = abs(delta)
    if abs_val >= 1024 ** 2:
        return f"{sign}{delta / (1024 ** 2):.2f} MiB"
    if abs_val >= 1024:
        return f"{sign}{delta / 1024:.1f} KiB"
    return f"{sign}{delta} B"


def _fmt_size(size_bytes: int | None) -> str:
    if size_bytes is None:
        return "-"
    if size_bytes >= 1024 ** 3:
        return f"{size_bytes / (1024 ** 3):.2f} GiB"
    if size_bytes >= 1024 ** 2:
        return f"{size_bytes / (1024 ** 2):.2f} MiB"
    if size_bytes >= 1024:
        return f"{size_bytes / 1024:.1f} KiB"
    return f"{size_bytes} B"


def _bounded_unified_diff(
    old_text: str,
    new_text: str,
    *,
    from_label: str,
    to_label: str,
    max_lines: int,
    context: int = 2,
) -> tuple[list[str], bool]:
    lines = list(
        difflib.unified_diff(
            old_text.splitlines(),
            new_text.splitlines(),
            fromfile=from_label,
            tofile=to_label,
            n=context,
            lineterm="",
        )
    )
    if len(lines) <= max_lines:
        return lines, False
    return lines[:max_lines], True


def _extract_security_patch(snap: dict[str, Any]) -> str | None:
    # Prefer system build.prop security_patch, then any partition prop, then vbmeta property.
    parts = snap.get("partitions", {})
    for pname in ("system", "system_ext", "product", "vendor"):
        for prop_file, kv in parts.get(pname, {}).get("props", {}).items():
            if "build.prop" in prop_file and "ro.build.version.security_patch" in kv:
                return kv["ro.build.version.security_patch"]
            if "ro.vendor.build.security_patch" in kv:
                return kv["ro.vendor.build.security_patch"]
    for vb in snap.get("vbmeta", {}).values():
        for desc in vb.get("descriptors", []):
            if desc.get("type") == "property" and str(desc.get("key", "")).endswith(".security_patch"):
                return str(desc.get("value"))
    return None


def _compare_security_and_rollback(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    anti_old = old.get("anti_version")
    anti_new = new.get("anti_version")
    anti_old_i = _parse_int_opt(anti_old)
    anti_new_i = _parse_int_opt(anti_new)

    vb_old = old.get("vbmeta", {})
    vb_new = new.get("vbmeta", {})
    vb_diffs: dict[str, Any] = {}
    increased = False
    decreased = False
    unknown = anti_old is None or anti_new is None or anti_old_i is None or anti_new_i is None

    if anti_old_i is not None and anti_new_i is not None:
        if anti_new_i > anti_old_i:
            increased = True
        elif anti_new_i < anti_old_i:
            decreased = True
    elif anti_old != anti_new and anti_old is not None and anti_new is not None:
        # Non-numeric change
        increased = True

    for vb_name in sorted(set(vb_old) | set(vb_new)):
        a = vb_old.get(vb_name) or {}
        b = vb_new.get(vb_name) or {}
        rb_a = _parse_int_opt(a.get("rollback_index"))
        rb_b = _parse_int_opt(b.get("rollback_index"))
        if rb_a is not None and rb_b is not None:
            if rb_b > rb_a:
                increased = True
            elif rb_b < rb_a:
                decreased = True
        flags_a = a.get("flags")
        flags_b = b.get("flags")
        alg_a = a.get("algorithm")
        alg_b = b.get("algorithm")
        if rb_a != rb_b or flags_a != flags_b or alg_a != alg_b:
            vb_diffs[vb_name] = {
                "rollback_from": rb_a,
                "rollback_to": rb_b,
                "flags_from": flags_a,
                "flags_to": flags_b,
                "algorithm_from": alg_a,
                "algorithm_to": alg_b,
            }

    if increased:
        arb_status = "increased"
        arb_changed = True
    elif decreased:
        arb_status = "decreased"
        arb_changed = True
    elif unknown and not vb_diffs:
        arb_status = "unknown"
        arb_changed = False
    else:
        arb_status = "unchanged"
        arb_changed = False

    return {
        "anti_version_from": anti_old,
        "anti_version_to": anti_new,
        "arb_changed": arb_changed,
        "arb_status": arb_status,
        "vbmeta_changes": vb_diffs,
        "security_patch_from": _extract_security_patch(old),
        "security_patch_to": _extract_security_patch(new),
        "hyperos_from": old.get("hyperos"),
        "hyperos_to": new.get("hyperos"),
        "android_from": old.get("android"),
        "android_to": new.get("android"),
        "misc_from": old.get("misc", {}),
        "misc_to": new.get("misc", {}),
    }


def _compare_fastboot_images(
    old: dict[str, Any],
    new: dict[str, Any],
    config: DeviceConfig,
) -> dict[str, Any]:
    fa = old.get("fastboot_files", {})
    fb = new.get("fastboot_files", {})
    added: list[dict[str, Any]] = []
    removed: list[dict[str, Any]] = []
    changed: list[dict[str, Any]] = []
    unchanged_count = 0

    for path in sorted(set(fa) | set(fb)):
        if path not in fa:
            rec = fb[path]
            added.append({"path": path, "size_bytes": rec.get("size_bytes", 0), "sha256": rec.get("sha256")})
        elif path not in fb:
            rec = fa[path]
            removed.append(
                {"path": path, "size_bytes": rec.get("size_bytes", 0), "sha256": rec.get("sha256")}
            )
        else:
            ra, rb = fa[path], fb[path]
            if ra.get("sha256") != rb.get("sha256") or ra.get("size_bytes") != rb.get("size_bytes"):
                old_b = list(ra.get("banners", []))
                new_b = list(rb.get("banners", []))
                changed.append(
                    {
                        "path": path,
                        "old_size": ra.get("size_bytes", 0),
                        "new_size": rb.get("size_bytes", 0),
                        "delta_bytes": rb.get("size_bytes", 0) - ra.get("size_bytes", 0),
                        "old_sha256": ra.get("sha256"),
                        "new_sha256": rb.get("sha256"),
                        "old_banners": old_b,
                        "new_banners": new_b,
                        "banner_changed": old_b != new_b,
                        "banners_added": [b for b in new_b if b not in old_b],
                        "banners_removed": [b for b in old_b if b not in new_b],
                    }
                )
            else:
                unchanged_count += 1

    # Flashing scripts diff.
    sa = old.get("fastboot_scripts", {})
    sb = new.get("fastboot_scripts", {})
    script_diffs: dict[str, Any] = {}
    for sname in sorted(set(sa) | set(sb)):
        ta = sa.get(sname, "")
        tb = sb.get(sname, "")
        if ta != tb:
            diff_lines, truncated = _bounded_unified_diff(
                ta,
                tb,
                from_label=f"a/{sname}",
                to_label=f"b/{sname}",
                max_lines=config.diff.inline_diff_max_lines,
            )
            script_diffs[sname] = {"lines": diff_lines, "truncated": truncated}

    # Scatter partition table diff.
    sca = {e["partition_name"]: e for e in old.get("scatter_partitions", []) if "partition_name" in e}
    scb = {e["partition_name"]: e for e in new.get("scatter_partitions", []) if "partition_name" in e}
    scatter_changes: list[dict[str, Any]] = []
    for pname in sorted(set(sca) | set(scb)):
        if sca.get(pname) != scb.get(pname):
            scatter_changes.append(
                {
                    "partition_name": pname,
                    "from": sca.get(pname),
                    "to": scb.get(pname),
                }
            )

    modem_changed = any(Path(item["path"]).name == "modem.img" for item in changed)

    return {
        "added": added,
        "removed": removed,
        "changed": changed,
        "unchanged_count": unchanged_count,
        "modem_changed": modem_changed,
        "scripts_diff": script_diffs,
        "scatter_changes": scatter_changes,
    }


def _compare_super_layout(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    pa = old.get("super", {}).get("partitions", {})
    pb = new.get("super", {}).get("partitions", {})
    parts_a = old.get("partitions", {})
    parts_b = new.get("partitions", {})

    rows: list[dict[str, Any]] = []
    resized = 0
    added = 0
    removed = 0

    for name in sorted(set(pa) | set(pb)):
        ea = pa.get(name)
        eb = pb.get(name)
        sz_a = ea.get("size_bytes", 0) if ea else 0
        sz_b = eb.get("size_bytes", 0) if eb else 0
        cnt_a = len(parts_a.get(name, {}).get("entries", {}))
        cnt_b = len(parts_b.get(name, {}).get("entries", {}))
        if ea is None:
            status = "added"
            added += 1
        elif eb is None:
            status = "removed"
            removed += 1
        elif sz_a != sz_b:
            status = "resized"
            resized += 1
        else:
            status = "unchanged"
        rows.append(
            {
                "name": name,
                "status": status,
                "group": (eb or ea or {}).get("group", ""),
                "old_size": sz_a if ea is not None else None,
                "new_size": sz_b if eb is not None else None,
                "delta_bytes": sz_b - sz_a,
                "old_entries": cnt_a,
                "new_entries": cnt_b,
            }
        )

    return {
        "added_count": added,
        "removed_count": removed,
        "resized_count": resized,
        "partitions": rows,
    }


def _compare_boot_and_kernel(
    old: dict[str, Any],
    new: dict[str, Any],
    config: DeviceConfig,
) -> dict[str, Any]:
    ba = old.get("boot", {})
    bb = new.get("boot", {})
    images: dict[str, Any] = {}
    kernel_changed = False

    # Aggregate kernel modules from vendor_ramdisk + *_dlkm partitions.
    mods_a: dict[str, dict[str, Any]] = {}
    mods_b: dict[str, dict[str, Any]] = {}

    for bname in ("boot", "init_boot", "vendor_boot"):
        ia = ba.get(bname) or {}
        ib = bb.get(bname) or {}
        if not ia and not ib:
            continue

        if bname == "boot":
            if (
                ia.get("kernel_sha256") != ib.get("kernel_sha256")
                or ia.get("linux_version") != ib.get("linux_version")
            ):
                kernel_changed = True

        # Ramdisk entry comparison across sub-ramdisks.
        ra = ia.get("ramdisks", {})
        rb = ib.get("ramdisks", {})
        ramdisk_diff: dict[str, Any] = {}
        for rname in sorted(set(ra) | set(rb)):
            ea = ra.get(rname, {}).get("entries", {})
            eb = rb.get(rname, {}).get("entries", {})
            r_added = sorted(set(eb) - set(ea))
            r_removed = sorted(set(ea) - set(eb))
            r_changed = sorted(p for p in set(ea) & set(eb) if ea[p] != eb[p])
            if r_added or r_removed or r_changed:
                ramdisk_diff[rname] = {
                    "added": r_added,
                    "removed": r_removed,
                    "changed": r_changed,
                }

        ta = ia.get("ramdisk_texts", {})
        tb = ib.get("ramdisk_texts", {})
        rtext_diffs: dict[str, Any] = {}
        for tpath in sorted(set(ta) | set(tb)):
            if ta.get(tpath, "") != tb.get(tpath, ""):
                dlines, trunc = _bounded_unified_diff(
                    ta.get(tpath, ""),
                    tb.get(tpath, ""),
                    from_label=f"a/{tpath}",
                    to_label=f"b/{tpath}",
                    max_lines=config.diff.inline_diff_max_lines,
                )
                rtext_diffs[tpath] = {"lines": dlines, "truncated": trunc}

        for mpath, minfo in ia.get("ramdisk_modules", {}).items():
            mods_a[f"{bname}/{mpath}"] = {
                "hash": _module_entry_hash(ia, mpath),
                "modinfo": minfo,
            }
        for mpath, minfo in ib.get("ramdisk_modules", {}).items():
            mods_b[f"{bname}/{mpath}"] = {
                "hash": _module_entry_hash(ib, mpath),
                "modinfo": minfo,
            }

        images[bname] = {
            "linux_version_from": ia.get("linux_version"),
            "linux_version_to": ib.get("linux_version"),
            "kernel_sha256_from": ia.get("kernel_sha256"),
            "kernel_sha256_to": ib.get("kernel_sha256"),
            "cmdline_from": ia.get("cmdline"),
            "cmdline_to": ib.get("cmdline"),
            "bootconfig_from": ia.get("bootconfig"),
            "bootconfig_to": ib.get("bootconfig"),
            "os_version_from": ia.get("os_version"),
            "os_version_to": ib.get("os_version"),
            "os_patch_level_from": ia.get("os_patch_level"),
            "os_patch_level_to": ib.get("os_patch_level"),
            "ramdisk_changes": ramdisk_diff,
            "ramdisk_text_diffs": rtext_diffs,
        }

    for pname in sorted(set(old.get("partitions", {})) | set(new.get("partitions", {}))):
        pa = old.get("partitions", {}).get(pname, {})
        pb = new.get("partitions", {}).get(pname, {})
        for mpath, minfo in pa.get("kernel_modules", {}).items():
            mods_a[f"{pname}/{mpath}"] = {
                "hash": pa.get("entries", {}).get(mpath, {}).get("sha256"),
                "modinfo": minfo,
            }
        for mpath, minfo in pb.get("kernel_modules", {}).items():
            mods_b[f"{pname}/{mpath}"] = {
                "hash": pb.get("entries", {}).get(mpath, {}).get("sha256"),
                "modinfo": minfo,
            }

    mod_added = sorted(set(mods_b) - set(mods_a))
    mod_removed = sorted(set(mods_a) - set(mods_b))
    mod_changed: list[dict[str, Any]] = []
    for mp in sorted(set(mods_a) & set(mods_b)):
        if mods_a[mp]["hash"] != mods_b[mp]["hash"] or mods_a[mp]["modinfo"] != mods_b[mp]["modinfo"]:
            vm_a = mods_a[mp]["modinfo"].get("vermagic")
            vm_b = mods_b[mp]["modinfo"].get("vermagic")
            mod_changed.append(
                {
                    "path": mp,
                    "vermagic_from": vm_a,
                    "vermagic_to": vm_b,
                    "vermagic_changed": vm_a != vm_b,
                }
            )

    return {
        "kernel_changed": kernel_changed,
        "images": images,
        "kernel_modules": {
            "total_from": len(mods_a),
            "total_to": len(mods_b),
            "added": mod_added,
            "removed": mod_removed,
            "changed": mod_changed,
        },
    }


def _module_entry_hash(boot_entry: dict[str, Any], mpath: str) -> str | None:
    for rinfo in boot_entry.get("ramdisks", {}).values():
        ent = rinfo.get("entries", {}).get(mpath)
        if ent:
            return ent.get("sha256")
    return None


def _compare_device_tree(
    old: dict[str, Any],
    new: dict[str, Any],
    config: DeviceConfig,
) -> dict[str, Any]:
    da = old.get("device_tree", {})
    db = new.get("device_tree", {})
    entries: dict[str, Any] = {}
    dtb_changed = False
    dtbo_changed = False

    for key in sorted(set(da) | set(db)):
        a = da.get(key) or {}
        b = db.get(key) or {}
        changed = a.get("sha256") != b.get("sha256")
        if changed:
            if key.startswith("dtbo"):
                dtbo_changed = True
            else:
                dtb_changed = True

        dts_a = a.get("dts") or ""
        dts_b = b.get("dts") or ""
        nodes_added: list[str] = []
        nodes_removed: list[str] = []
        props_changed: list[dict[str, str]] = []
        subsystems: set[str] = set()
        patch_lines: list[str] = []
        truncated = False

        if changed and dts_a and dts_b:
            ta = parse_dts_tree(dts_a)
            tb = parse_dts_tree(dts_b)
            nodes_added = sorted(set(tb) - set(ta))
            nodes_removed = sorted(set(ta) - set(tb))
            for npath in sorted(set(ta) & set(tb)):
                pa, pb = ta[npath], tb[npath]
                for prop in sorted(set(pa) | set(pb)):
                    if pa.get(prop) != pb.get(prop):
                        props_changed.append(
                            {
                                "node": npath,
                                "property": prop,
                                "from": pa.get(prop, "<absent>"),
                                "to": pb.get(prop, "<absent>"),
                            }
                        )
            touched_strings = (
                nodes_added
                + nodes_removed
                + [p["node"] + " " + p["property"] for p in props_changed]
            )
            for sname, srx in DT_SUBSYSTEM_PATTERNS:
                if any(srx.search(t) for t in touched_strings):
                    subsystems.add(sname)
            patch_lines, truncated = _bounded_unified_diff(
                dts_a,
                dts_b,
                from_label=f"a/{key}.dts",
                to_label=f"b/{key}.dts",
                max_lines=config.diff.inline_diff_max_lines,
            )

        entries[key] = {
            "changed": changed,
            "sha256_from": a.get("sha256"),
            "sha256_to": b.get("sha256"),
            "size_from": a.get("size_bytes"),
            "size_to": b.get("size_bytes"),
            "subsystems": sorted(subsystems),
            "nodes_added": nodes_added,
            "nodes_removed": nodes_removed,
            "props_changed": props_changed,
            "props_changed_total": len(props_changed),
            "patch_lines": patch_lines,
            "patch_truncated": truncated,
        }

    return {
        "dtb_changed": dtb_changed,
        "dtbo_changed": dtbo_changed,
        "blobs": entries,
    }


def _compare_properties(
    old: dict[str, Any],
    new: dict[str, Any],
    config: DeviceConfig,
) -> dict[str, Any]:
    meta_res = [re.compile(p) for p in config.diff.metadata_prop_patterns]
    pa = old.get("partitions", {})
    pb = new.get("partitions", {})

    functional_changes: list[dict[str, str | None]] = []
    metadata_changes: list[dict[str, str | None]] = []
    cust_by_part: dict[str, dict[str, int]] = {}

    for pname in sorted(set(pa) | set(pb)):
        props_a = pa.get(pname, {}).get("props", {})
        props_b = pb.get(pname, {}).get("props", {})
        for prop_file in sorted(set(props_a) | set(props_b)):
            kva = props_a.get(prop_file, {})
            kvb = props_b.get(prop_file, {})
            if CUST_PROP_RE.search(prop_file):
                diff_keys = sum(1 for k in (set(kva) | set(kvb)) if kva.get(k) != kvb.get(k))
                if diff_keys > 0:
                    entry = cust_by_part.setdefault(
                        pname,
                        {
                            "files_added": 0,
                            "files_removed": 0,
                            "files_modified": 0,
                            "keys_changed": 0,
                        },
                    )
                    if prop_file not in props_a:
                        entry["files_added"] += 1
                    elif prop_file not in props_b:
                        entry["files_removed"] += 1
                    else:
                        entry["files_modified"] += 1
                    entry["keys_changed"] += diff_keys
                continue
            for key in sorted(set(kva) | set(kvb)):
                va = kva.get(key)
                vb = kvb.get(key)
                if va == vb:
                    continue
                kind = "added" if va is None else ("removed" if vb is None else "changed")
                rec: dict[str, str | None] = {
                    "partition": pname,
                    "file": prop_file,
                    "key": key,
                    "change": kind,
                    "from": va,
                    "to": vb,
                }
                if any(rx.search(key) for rx in meta_res):
                    metadata_changes.append(rec)
                else:
                    functional_changes.append(rec)

    def _prop_sort_key(rec: dict[str, str | None]) -> tuple[int, str, str, str]:
        pfile = (rec.get("file") or "").lstrip("/")
        return (
            0 if pfile in PRIMARY_PROP_PATHS else 1,
            rec.get("partition") or "",
            pfile,
            rec.get("key") or "",
        )

    functional_changes.sort(key=_prop_sort_key)
    metadata_changes.sort(key=_prop_sort_key)

    cust_profiles = {
        "files_added": sum(v["files_added"] for v in cust_by_part.values()),
        "files_removed": sum(v["files_removed"] for v in cust_by_part.values()),
        "files_modified": sum(v["files_modified"] for v in cust_by_part.values()),
        "keys_changed": sum(v["keys_changed"] for v in cust_by_part.values()),
        "by_partition": cust_by_part,
    }

    return {
        "functional": functional_changes,
        "metadata_only": metadata_changes,
        "functional_count": len(functional_changes),
        "metadata_count": len(metadata_changes),
        "cust_profiles": cust_profiles,
    }


def _extract_vintf_hals(xml_text: str) -> dict[str, str]:
    hals: dict[str, str] = {}
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return hals
    for hal in root.findall(".//hal"):
        name = (hal.findtext("name") or "").strip()
        if not name:
            continue
        fmt = hal.attrib.get("format", "")
        transport = (hal.findtext("transport") or "").strip()
        versions = sorted(
            {(v.text or "").strip() for v in hal.findall("version") if (v.text or "").strip()}
        )
        fqnames = sorted(
            {(f.text or "").strip() for f in hal.findall("fqname") if (f.text or "").strip()}
        )
        sig = f"format={fmt};transport={transport};versions={','.join(versions)};fqnames={','.join(fqnames)}"
        hals[name] = sig
    return hals


def _extract_feature_names(xml_text: str) -> set[str]:
    feats: set[str] = set()
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return feats
    for node in root.findall(".//feature"):
        name = node.attrib.get("name")
        if name:
            feats.add(name)
    return feats


def _compare_vintf_and_features(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    hals_a: dict[str, str] = {}
    hals_b: dict[str, str] = {}
    feats_a: set[str] = set()
    feats_b: set[str] = set()

    for snap, hal_map, feat_set in ((old, hals_a, feats_a), (new, hals_b, feats_b)):
        for pname, pdata in snap.get("partitions", {}).items():
            for rel, txt in pdata.get("texts", {}).items():
                norm_rel = _norm_rel(rel)
                low = norm_rel.lower()
                if low.endswith(".xml") and (
                    "vintf" in low
                    or "manifest" in Path(low).name
                    or "compatibility_matrix" in Path(low).name
                ):
                    for hname, hsig in _extract_vintf_hals(txt).items():
                        hal_map[f"{pname}/{norm_rel}:{hname}"] = hsig
                elif low.endswith(".xml") and (
                    "/etc/permissions/" in f"/{low}" or "/etc/sysconfig/" in f"/{low}"
                ):
                    feat_set.update(_extract_feature_names(txt))

    hals_added = [{"hal": k, "spec": hals_b[k]} for k in sorted(set(hals_b) - set(hals_a))]
    hals_removed = [{"hal": k, "spec": hals_a[k]} for k in sorted(set(hals_a) - set(hals_b))]
    hals_changed = [
        {"hal": k, "from": hals_a[k], "to": hals_b[k]}
        for k in sorted(set(hals_a) & set(hals_b))
        if hals_a[k] != hals_b[k]
    ]

    return {
        "hals_added": hals_added,
        "hals_removed": hals_removed,
        "hals_changed": hals_changed,
        "vintf_changed_count": len(hals_added) + len(hals_removed) + len(hals_changed),
        "features_added": sorted(feats_b - feats_a),
        "features_removed": sorted(feats_a - feats_b),
    }


def _parse_cil_summary(text: str) -> dict[str, Any]:
    types: set[str] = set()
    attrs: set[str] = set()
    rule_count = 0
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(";"):
            continue
        m = CIL_TYPE_RE.match(s)
        if m:
            types.add(m.group(1))
            continue
        m = CIL_TYPEATTR_RE.match(s)
        if m:
            attrs.add(m.group(1))
            continue
        if CIL_ALLOW_RE.match(s):
            rule_count += 1
    return {"types": types, "attributes": attrs, "rule_count": rule_count}


def _compare_selinux(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    types_a: set[str] = set()
    types_b: set[str] = set()
    attrs_a: set[str] = set()
    attrs_b: set[str] = set()
    rules_a = 0
    rules_b = 0
    ctx_a: set[str] = set()
    ctx_b: set[str] = set()

    for snap, t_set, a_set, ctx_set, is_new in (
        (old, types_a, attrs_a, ctx_a, False),
        (new, types_b, attrs_b, ctx_b, True),
    ):
        rc = 0
        for pname, pdata in snap.get("partitions", {}).items():
            for rel, txt in pdata.get("texts", {}).items():
                norm_rel = _norm_rel(rel)
                if norm_rel.endswith(".cil"):
                    parsed = _parse_cil_summary(txt)
                    t_set.update(parsed["types"])
                    a_set.update(parsed["attributes"])
                    rc += parsed["rule_count"]
                elif norm_rel.endswith("_contexts"):
                    for line in txt.splitlines():
                        s = line.strip()
                        if s and not s.startswith("#"):
                            ctx_set.add(f"{pname}/{norm_rel}: {s}")
        if is_new:
            rules_b = rc
        else:
            rules_a = rc

    return {
        "types_added": sorted(types_b - types_a),
        "types_removed": sorted(types_a - types_b),
        "attributes_added": sorted(attrs_b - attrs_a),
        "attributes_removed": sorted(attrs_a - attrs_b),
        "rule_count_from": rules_a,
        "rule_count_to": rules_b,
        "rule_count_delta": rules_b - rules_a,
        "contexts_added": sorted(ctx_b - ctx_a),
        "contexts_removed": sorted(ctx_a - ctx_b),
        "contexts_added_total": len(ctx_b - ctx_a),
        "contexts_removed_total": len(ctx_a - ctx_b),
    }


def _compare_init_and_fstab(
    old: dict[str, Any],
    new: dict[str, Any],
    config: DeviceConfig,
) -> dict[str, Any]:
    ta: dict[str, str] = {}
    tb: dict[str, str] = {}
    for snap, dst in ((old, ta), (new, tb)):
        for pname, pdata in snap.get("partitions", {}).items():
            for rel, txt in pdata.get("texts", {}).items():
                norm_rel = _norm_rel(rel)
                base = Path(norm_rel).name
                if norm_rel.endswith(".rc") or base.startswith("fstab."):
                    dst[f"{pname}/{norm_rel}"] = txt

    added = sorted(set(tb) - set(ta))
    removed = sorted(set(ta) - set(tb))
    changed_diffs: dict[str, Any] = {}
    for path in sorted(set(ta) & set(tb)):
        if ta[path] != tb[path]:
            lines, trunc = _bounded_unified_diff(
                ta[path],
                tb[path],
                from_label=f"a/{path}",
                to_label=f"b/{path}",
                max_lines=config.diff.inline_diff_max_lines,
            )
            changed_diffs[path] = {"lines": lines, "truncated": trunc}

    return {
        "added": added,
        "removed": removed,
        "changed": changed_diffs,
    }


def _index_packages(snap: dict[str, Any]) -> dict[str, dict[str, Any]]:
    idx: dict[str, dict[str, Any]] = {}
    for pname in sorted(snap.get("partitions", {})):
        pdata = snap["partitions"][pname]
        entries = pdata.get("entries", {})
        pkg_map = pdata.get("packages", {})

        # Union parsed package records and any regular .apk/.apex entries as fallback.
        rel_paths = set(pkg_map.keys())
        for rel, ent in entries.items():
            if ent.get("t") == "f" and rel.lower().endswith((".apk", ".apex")):
                rel_paths.add(rel)

        for rel in sorted(rel_paths):
            meta = pkg_map.get(rel, {})
            pkg_name = meta.get("package")
            kind = meta.get("kind") or ("apex" if rel.lower().endswith(".apex") else "apk")
            key = f"{kind}:{pname}:{pkg_name}" if pkg_name else f"{kind}:{pname}:{Path(rel).stem}"
            # Disambiguate rare duplicate package names on the same partition.
            if key in idx:
                key = f"{key}@{rel}"
            ent = entries.get(rel, {})
            idx[key] = {
                "key": key,
                "kind": kind,
                "partition": pname,
                "path": f"{pname}/{_norm_rel(rel)}",
                "package": pkg_name,
                "version_name": meta.get("versionName"),
                "version_code": meta.get("versionCode"),
                "min_sdk": meta.get("minSdkVersion"),
                "target_sdk": meta.get("targetSdkVersion"),
                "size_bytes": ent.get("size", 0),
                "sha256": ent.get("sha256"),
                "payload_crc32": meta.get("payload_crc32"),
            }
    return idx


def _compare_packages(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    pa = _index_packages(old)
    pb = _index_packages(new)
    added: list[dict[str, Any]] = []
    removed: list[dict[str, Any]] = []
    updated: list[dict[str, Any]] = []
    unchanged = 0

    for key in sorted(set(pa) | set(pb)):
        if key not in pa:
            added.append(pb[key])
        elif key not in pb:
            removed.append(pa[key])
        else:
            a, b = pa[key], pb[key]
            if (
                a.get("sha256") != b.get("sha256")
                or a.get("version_code") != b.get("version_code")
                or a.get("version_name") != b.get("version_name")
                or a.get("path") != b.get("path")
            ):
                updated.append(
                    {
                        "kind": b["kind"],
                        "partition": b["partition"],
                        "package": b.get("package"),
                        "path_from": a["path"],
                        "path_to": b["path"],
                        "version_name_from": a.get("version_name"),
                        "version_name_to": b.get("version_name"),
                        "version_code_from": a.get("version_code"),
                        "version_code_to": b.get("version_code"),
                        "size_from": a.get("size_bytes", 0),
                        "size_to": b.get("size_bytes", 0),
                        "delta_bytes": b.get("size_bytes", 0) - a.get("size_bytes", 0),
                    }
                )
            else:
                unchanged += 1

    # Detect unique cross-partition package moves (e.g., system_ext -> product).
    added_by_pkg: dict[tuple[str, str], list[dict[str, Any]]] = {}
    removed_by_pkg: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for item in added:
        if item.get("package"):
            added_by_pkg.setdefault((item["kind"], item["package"]), []).append(item)
    for item in removed:
        if item.get("package"):
            removed_by_pkg.setdefault((item["kind"], item["package"]), []).append(item)

    moved: list[dict[str, Any]] = []
    for k, add_list in added_by_pkg.items():
        rem_list = removed_by_pkg.get(k, [])
        if len(add_list) == 1 and len(rem_list) == 1:
            a_item, r_item = add_list[0], rem_list[0]
            if a_item["partition"] != r_item["partition"]:
                a_item["moved_from_partition"] = r_item["partition"]
                r_item["moved_to_partition"] = a_item["partition"]
                moved.append(
                    {
                        "kind": k[0],
                        "package": k[1],
                        "from_partition": r_item["partition"],
                        "to_partition": a_item["partition"],
                        "path_from": r_item["path"],
                        "path_to": a_item["path"],
                        "version_name_from": r_item.get("version_name"),
                        "version_name_to": a_item.get("version_name"),
                    }
                )

    apks_added = sum(1 for x in added if x["kind"] == "apk")
    apks_removed = sum(1 for x in removed if x["kind"] == "apk")
    apks_updated = sum(1 for x in updated if x["kind"] == "apk")
    apex_updated = sum(1 for x in updated if x["kind"] == "apex")

    return {
        "added": added,
        "removed": removed,
        "updated": updated,
        "moved": moved,
        "unchanged_count": unchanged,
        "apks_added": apks_added,
        "apks_removed": apks_removed,
        "apks_updated": apks_updated,
        "apex_added": sum(1 for x in added if x["kind"] == "apex"),
        "apex_removed": sum(1 for x in removed if x["kind"] == "apex"),
        "apex_updated": apex_updated,
    }


def _compact_elf_inventory_record(path: str, info: dict[str, Any]) -> dict[str, Any]:
    return {
        "path": path,
        "arch": info.get("arch"),
        "soname": info.get("soname"),
        "needed": info.get("needed", []),
        "build_id": info.get("build_id"),
        "sha256": info.get("sha256"),
        "size_bytes": info.get("size_bytes", 0),
        "symbols_extracted": bool(info.get("symbols_extracted", False)),
        "imports_count": len(info.get("imports", [])),
        "exports_count": len(info.get("exports", [])),
    }


def _compare_native_binaries(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    ea: dict[str, dict[str, Any]] = {}
    eb: dict[str, dict[str, Any]] = {}
    for snap, dst in ((old, ea), (new, eb)):
        for pname, pdata in snap.get("partitions", {}).items():
            entries = pdata.get("entries", {})
            for rel, meta in pdata.get("elf", {}).items():
                dst[f"{pname}/{rel}"] = {
                    "arch": meta.get("arch"),
                    "soname": meta.get("soname"),
                    "needed": meta.get("needed", []),
                    "build_id": meta.get("build_id"),
                    "symbols_extracted": bool(meta.get("symbols_extracted", False)),
                    "imports": meta.get("imports", []),
                    "exports": meta.get("exports", []),
                    "sha256": entries.get(rel, {}).get("sha256"),
                    "size_bytes": entries.get(rel, {}).get("size", 0),
                }

    added = [_compact_elf_inventory_record(p, eb[p]) for p in sorted(set(eb) - set(ea))]
    removed = [_compact_elf_inventory_record(p, ea[p]) for p in sorted(set(ea) - set(eb))]
    deps_changed: list[dict[str, Any]] = []
    symbols_changed: list[dict[str, Any]] = []
    rebuilt_same_abi: list[dict[str, Any]] = []
    rebuilt_same_deps_count = 0

    for p in sorted(set(ea) & set(eb)):
        a, b = ea[p], eb[p]
        if a.get("sha256") == b.get("sha256"):
            continue
        delta_bytes = b.get("size_bytes", 0) - a.get("size_bytes", 0)
        needed_a = set(a.get("needed", []))
        needed_b = set(b.get("needed", []))
        dep_diff = needed_a != needed_b or a.get("soname") != b.get("soname")
        if dep_diff:
            deps_changed.append(
                {
                    "path": p,
                    "soname_from": a.get("soname"),
                    "soname_to": b.get("soname"),
                    "needed_added": sorted(needed_b - needed_a),
                    "needed_removed": sorted(needed_a - needed_b),
                    "delta_bytes": delta_bytes,
                }
            )
        else:
            rebuilt_same_deps_count += 1

        sym_diff = False
        if a.get("symbols_extracted") and b.get("symbols_extracted"):
            imp_a, imp_b = set(a.get("imports", [])), set(b.get("imports", []))
            exp_a, exp_b = set(a.get("exports", [])), set(b.get("exports", []))
            exp_added = sorted(exp_b - exp_a)
            exp_removed = sorted(exp_a - exp_b)
            imp_added = sorted(imp_b - imp_a)
            imp_removed = sorted(imp_a - imp_b)
            if exp_added or exp_removed or imp_added or imp_removed:
                sym_diff = True
                symbols_changed.append(
                    {
                        "path": p,
                        "soname": b.get("soname") or a.get("soname"),
                        "exports_added": exp_added,
                        "exports_removed": exp_removed,
                        "imports_added": imp_added,
                        "imports_removed": imp_removed,
                        "exports_added_count": len(exp_added),
                        "exports_removed_count": len(exp_removed),
                        "imports_added_count": len(imp_added),
                        "imports_removed_count": len(imp_removed),
                        "delta_bytes": delta_bytes,
                    }
                )

        if not dep_diff and not sym_diff:
            rebuilt_same_abi.append(
                {
                    "path": p,
                    "soname": b.get("soname") or a.get("soname"),
                    "delta_bytes": delta_bytes,
                }
            )

    return {
        "added": added,
        "removed": removed,
        "deps_changed": deps_changed,
        "symbols_changed": symbols_changed,
        "rebuilt_same_abi": rebuilt_same_abi,
        "rebuilt_same_abi_count": len(rebuilt_same_abi),
        "rebuilt_same_deps_count": rebuilt_same_deps_count,
    }


def _compare_filesystem(
    old: dict[str, Any],
    new: dict[str, Any],
    config: DeviceConfig,
) -> dict[str, Any]:
    derived_exts = tuple(ext.lower() for ext in config.diff.derived_artifact_extensions)
    pa = old.get("partitions", {})
    pb = new.get("partitions", {})

    by_partition: dict[str, Any] = {}
    tot_added = 0
    tot_removed = 0
    tot_modified = 0
    tot_unchanged = 0
    tot_folded = 0

    for pname in sorted(set(pa) | set(pb)):
        ea = pa.get(pname, {}).get("entries", {})
        eb = pb.get(pname, {}).get("entries", {})
        added_paths = sorted(set(eb) - set(ea))
        removed_paths = sorted(set(ea) - set(eb))
        common = set(ea) & set(eb)
        modified_paths = sorted(p for p in common if ea[p] != eb[p])
        unchanged = len(common) - len(modified_paths)

        derived_changed = sum(
            1 for p in added_paths + removed_paths + modified_paths if p.lower().endswith(derived_exts)
        )
        primary_added = [p for p in added_paths if not p.lower().endswith(derived_exts)]
        primary_removed = [p for p in removed_paths if not p.lower().endswith(derived_exts)]
        primary_modified = [p for p in modified_paths if not p.lower().endswith(derived_exts)]

        tot_added += len(added_paths)
        tot_removed += len(removed_paths)
        tot_modified += len(modified_paths)
        tot_unchanged += unchanged
        tot_folded += derived_changed

        by_partition[pname] = {
            "added": len(added_paths),
            "removed": len(removed_paths),
            "modified": len(modified_paths),
            "unchanged": unchanged,
            "folded_derived_count": derived_changed,
            "primary_added": primary_added,
            "primary_removed": primary_removed,
            "primary_modified": primary_modified,
        }

    return {
        "totals": {
            "added": tot_added,
            "removed": tot_removed,
            "modified": tot_modified,
            "unchanged": tot_unchanged,
            "folded_derived_count": tot_folded,
        },
        "by_partition": by_partition,
    }


def compute_diff_report(
    old_snap: dict[str, Any],
    new_snap: dict[str, Any],
    config: DeviceConfig,
    *,
    from_snapshot_sha256: str | None = None,
    to_snapshot_sha256: str | None = None,
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Compute a complete structured firmware diff report from two snapshot dicts."""
    sec = _compare_security_and_rollback(old_snap, new_snap)
    fb = _compare_fastboot_images(old_snap, new_snap, config)
    sup = _compare_super_layout(old_snap, new_snap)
    boot = _compare_boot_and_kernel(old_snap, new_snap, config)
    dt = _compare_device_tree(old_snap, new_snap, config)
    props = _compare_properties(old_snap, new_snap, config)
    vintf = _compare_vintf_and_features(old_snap, new_snap)
    init_fs = _compare_init_and_fstab(old_snap, new_snap, config)
    selinux = _compare_selinux(old_snap, new_snap)
    pkgs = _compare_packages(old_snap, new_snap)
    elf = _compare_native_binaries(old_snap, new_snap)
    fs = _compare_filesystem(old_snap, new_snap, config)

    truncated_sections: list[str] = []
    for sname, sdiff in fb.get("scripts_diff", {}).items():
        if sdiff.get("truncated"):
            truncated_sections.append(f"fastboot_scripts:{sname}")
    for bname, binfo in boot.get("images", {}).items():
        for tpath, tdiff in binfo.get("ramdisk_text_diffs", {}).items():
            if tdiff.get("truncated"):
                truncated_sections.append(f"boot_ramdisk:{bname}/{tpath}")
    for dt_key, dt_info in dt.get("blobs", {}).items():
        if dt_info.get("patch_truncated"):
            truncated_sections.append(f"device_tree:{dt_key}")
    km_data = boot.get("kernel_modules", {})
    for sub in ("added", "removed"):
        if len(km_data.get(sub, [])) > 40:
            truncated_sections.append(f"kernel_modules:{sub}_md_list")
    km_mode, km_groups = _classify_km_vermagic_groups(km_data.get("changed", []))
    if km_mode == "multi_group":
        per_group = max(8, 40 // len(km_groups))
        if any(len(items) > per_group for _, items in km_groups):
            truncated_sections.append("kernel_modules:changed_md_list")
    elif len(km_data.get("changed", [])) > 40:
        truncated_sections.append("kernel_modules:changed_md_list")
    if len(props.get("functional", [])) > 150:
        truncated_sections.append("properties:functional_md_table")
    if len(props.get("metadata_only", [])) > 80:
        truncated_sections.append("properties:metadata_md_table")
    if any(len(vintf.get(k, [])) > 30 for k in ("hals_added", "hals_removed", "hals_changed")):
        truncated_sections.append("vintf:hals_md_list")
    if len(vintf.get("features_added", [])) > 10 or len(vintf.get("features_removed", [])) > 10:
        truncated_sections.append("vintf:features_md_list")
    for sub in ("added", "removed"):
        if len(init_fs.get(sub, [])) > 50:
            truncated_sections.append(f"init_and_fstab:{sub}_md_list")
    if len(init_fs.get("changed", {})) > config.diff.max_inline_patch_files:
        truncated_sections.append("init_and_fstab:changed_md_list")
    for rc_path, rc_diff in init_fs.get("changed", {}).items():
        if rc_diff.get("truncated"):
            truncated_sections.append(f"init_and_fstab:{rc_path}")
    for sub, cap in (("added", 80), ("removed", 80), ("updated", 150)):
        if len(pkgs.get(sub, [])) > cap:
            truncated_sections.append(f"packages:{sub}_md_table")
    for sub, cap in (("added", 50), ("removed", 50), ("deps_changed", 80), ("symbols_changed", 60)):
        if len(elf.get(sub, [])) > cap:
            truncated_sections.append(f"native_binaries:{sub}_md_list")

    fs_totals = fs["totals"]
    highlights = {
        "arb_changed": sec["arb_changed"],
        "arb_status": sec["arb_status"],
        "arb_from": sec["anti_version_from"],
        "arb_to": sec["anti_version_to"],
        "security_patch_from": sec["security_patch_from"],
        "security_patch_to": sec["security_patch_to"],
        "hyperos_from": sec["hyperos_from"],
        "hyperos_to": sec["hyperos_to"],
        "android_from": sec["android_from"],
        "android_to": sec["android_to"],
        "kernel_changed": boot["kernel_changed"],
        "dtb_changed": dt["dtb_changed"],
        "dtbo_changed": dt["dtbo_changed"],
        "modem_changed": fb["modem_changed"],
        "images_changed": len(fb["added"]) + len(fb["removed"]) + len(fb["changed"]),
        "super_resized": sup["resized_count"],
        "super_added": sup["added_count"],
        "super_removed": sup["removed_count"],
        "props_changed": props["functional_count"],
        "metadata_props_changed": props["metadata_count"],
        "vintf_changed": vintf["vintf_changed_count"],
        "apks_added": pkgs["apks_added"],
        "apks_removed": pkgs["apks_removed"],
        "apks_updated": pkgs["apks_updated"],
        "apex_added": pkgs["apex_added"],
        "apex_removed": pkgs["apex_removed"],
        "apex_updated": pkgs["apex_updated"],
        "added": fs_totals["added"],
        "removed": fs_totals["removed"],
        "modified": fs_totals["modified"],
        "unchanged": fs_totals["unchanged"],
        "folded_derived_count": fs_totals["folded_derived_count"],
    }

    return {
        "schema_version": 1,
        "device": config.codename,
        "region": new_snap.get("region") or old_snap.get("region"),
        "meta": {
            "generated_at": generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "from_snapshot_sha256": from_snapshot_sha256,
            "to_snapshot_sha256": to_snapshot_sha256,
            "inline_diff_max_lines": config.diff.inline_diff_max_lines,
            "truncated_sections": truncated_sections,
        },
        "from": {
            "version": old_snap.get("version"),
            "build_date": old_snap.get("build_date"),
            "android": old_snap.get("android"),
            "hyperos": old_snap.get("hyperos"),
            "security_patch": sec["security_patch_from"],
            "anti_version": sec["anti_version_from"],
        },
        "to": {
            "version": new_snap.get("version"),
            "build_date": new_snap.get("build_date"),
            "android": new_snap.get("android"),
            "hyperos": new_snap.get("hyperos"),
            "security_patch": sec["security_patch_to"],
            "anti_version": sec["anti_version_to"],
        },
        "highlights": highlights,
        "security_and_rollback": sec,
        "fastboot_images": fb,
        "super_layout": sup,
        "boot_and_kernel": boot,
        "device_tree": dt,
        "properties": props,
        "vintf_and_features": vintf,
        "init_and_fstab": init_fs,
        "selinux": selinux,
        "packages": pkgs,
        "native_binaries": elf,
        "filesystem_by_partition": fs,
    }


def _fmt_prop_val(val: str | None) -> str:
    if val is None:
        return "-"
    if val == "":
        return '`""`'
    return f"`{val}`"


def _classify_km_vermagic_groups(
    changed_items: list[dict[str, Any]],
) -> tuple[str, list[tuple[tuple[str, str], list[dict[str, Any]]]]]:
    if len(changed_items) < 2:
        return "individual", []
    groups: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for item in changed_items:
        key = (item.get("vermagic_from") or "-", item.get("vermagic_to") or "-")
        groups.setdefault(key, []).append(item)
    ordered = sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0][0], kv[0][1]))
    if len(ordered) == 1:
        return "single_uniform", ordered
    if len(ordered) <= 6 and any(len(items) >= 2 for _, items in ordered):
        return "multi_group", ordered
    return "individual", ordered


def _format_pkg_labels(items: list[dict[str, Any]], path_key: str) -> list[str]:
    pkg_counts = Counter(
        (item.get("kind"), item.get("package")) for item in items if item.get("package")
    )
    base_counts = Counter(
        (item.get("kind"), item.get("package"), Path(item[path_key]).name)
        for item in items
        if item.get("package")
    )
    labels: list[str] = []
    for item in items:
        pkg = item.get("package")
        rel_path = item[path_key]
        if pkg and pkg_counts[(item.get("kind"), pkg)] > 1:
            bname = Path(rel_path).name
            if base_counts[(item.get("kind"), pkg, bname)] > 1:
                labels.append(f"{pkg} ({rel_path})")
            else:
                labels.append(f"{pkg} ({bname})")
        else:
            labels.append(pkg or rel_path)
    return labels


def _fmt_sym_preview(label: str, syms: list[str], limit: int = 8) -> str:
    shown = ", ".join(f"`{s}`" for s in syms[:limit])
    if len(syms) > limit:
        return f"{label} ({len(syms)}): {shown} (+{len(syms) - limit} more in diff JSON)"
    return f"{label} ({len(syms)}): {shown}"


def _fmt_prop_partition(partition: str, prop_file: str | None) -> str:
    norm = (prop_file or "").lstrip("/")
    if not norm or norm in PRIMARY_PROP_PATHS:
        return f"`{partition}`"
    return f"`{partition}` (`{norm}`)"


def render_diff_markdown(report: dict[str, Any], config: DeviceConfig) -> str:
    """Render a clean, emoji-free human-readable Markdown firmware diff report."""
    frm = report["from"]
    to = report["to"]
    hi = report["highlights"]
    sec = report["security_and_rollback"]
    fb = report["fastboot_images"]
    sup = report["super_layout"]
    boot = report["boot_and_kernel"]
    dt = report["device_tree"]
    props = report["properties"]
    vintf = report["vintf_and_features"]
    init_fs = report["init_and_fstab"]
    sel = report["selinux"]
    pkgs = report["packages"]
    elf = report["native_binaries"]
    fs = report["filesystem_by_partition"]

    region_key = report.get("region") or ""
    region_name = config.regions[region_key].name if region_key in config.regions else (region_key or "-")

    lines: list[str] = [
        f"# Firmware Diff: `{frm['version']}` -> `{to['version']}`",
        "",
        f"**Device:** {config.name} (`{config.codename}`, `{config.soc}`) | "
        f"**Region:** {region_name} (`{region_key or '-'}`)",
        "",
    ]

    if hi["arb_changed"]:
        lines.extend(
            [
                "> [!WARNING]",
                f"> Anti-Rollback status changed (`{hi['arb_status']}`): "
                f"`anti_version` `{hi['arb_from']}` -> `{hi['arb_to']}`. "
                "Verify `fastboot getvar anti` before downgrading.",
                "",
            ]
        )

    boot_entry = boot.get("images", {}).get("boot", {})
    kernel_from = boot_entry.get("linux_version_from") or "-"
    kernel_to = boot_entry.get("linux_version_to") or "-"
    kernel_short_from = kernel_from.split(" (", 1)[0] if kernel_from != "-" else "-"
    kernel_short_to = kernel_to.split(" (", 1)[0] if kernel_to != "-" else "-"

    sp_from = hi.get("security_patch_from") or "-"
    sp_to = hi.get("security_patch_to") or "-"
    arb_from = hi.get("arb_from") or "-"
    arb_to = hi.get("arb_to") or "-"
    fb_summary = (
        f"{hi['images_changed']} total ({len(fb['changed'])} modified, {len(fb['added'])} added, "
        f"{len(fb['removed'])} removed; {fb['unchanged_count']} unchanged)"
    )
    sup_summary = (
        f"{sup['resized_count']} resized, {sup['added_count']} added, {sup['removed_count']} removed"
    )
    flags_summary = (
        f"kernel={hi['kernel_changed']}, dtb={hi['dtb_changed']}, "
        f"dtbo={hi['dtbo_changed']}, modem={hi['modem_changed']}"
    )
    cust_info = props.get("cust_profiles") or {}
    cust_files = (
        cust_info.get("files_added", 0)
        + cust_info.get("files_removed", 0)
        + cust_info.get("files_modified", 0)
    )
    if cust_files > 0:
        prop_summary = (
            f"{hi['props_changed']} functional ({hi['metadata_props_changed']} build-metadata props, "
            f"{cust_files} regional cust/opcust *.prop profiles folded)"
        )
    else:
        prop_summary = (
            f"{hi['props_changed']} functional ({hi['metadata_props_changed']} build-metadata props)"
        )
    fs_summary = (
        f"+{hi['added']} / -{hi['removed']} / ~{hi['modified']} "
        f"({hi['unchanged']} unchanged, {hi['folded_derived_count']} derived "
        "`.odex`/`.vdex`/`.fsv_meta`/etc. folded)"
    )

    lines.extend(
        [
            "## Executive Overview",
            "",
            "| Field | From | To |",
            "|---|---|---|",
            f"| Version | `{frm['version']}` | `{to['version']}` |",
            f"| Build Date | {frm.get('build_date') or '-'} | {to.get('build_date') or '-'} |",
            f"| HyperOS | {frm.get('hyperos') or '-'} | {to.get('hyperos') or '-'} |",
            f"| Android | {frm.get('android') or '-'} | {to.get('android') or '-'} |",
            f"| Security Patch | {sp_from} | {sp_to} |",
            f"| Anti-Rollback (`anti_version`) | `{arb_from}` | `{arb_to}` (`{hi['arb_status']}`) |",
            f"| Kernel | `{kernel_short_from}` | `{kernel_short_to}` |",
            "",
            "## At-a-Glance Summary",
            "",
            "| Metric | Count / Status |",
            "|---|---|",
            f"| Fastboot files changed / added / removed | {fb_summary} |",
            f"| Dynamic `super` partitions resized / added / removed | {sup_summary} |",
            f"| Kernel / DTB / DTBO / Modem changed | {flags_summary} |",
            f"| Functional property changes (metadata churn) | {prop_summary} |",
            f"| VINTF HAL changes | {hi['vintf_changed']} |",
            f"| APKs added / removed / updated | "
            f"+{hi['apks_added']} / -{hi['apks_removed']} / ~{hi['apks_updated']} |",
            "| APEX modules added / removed / updated | "
            f"+{pkgs.get('apex_added', 0)} / -{pkgs.get('apex_removed', 0)} / "
            f"~{pkgs.get('apex_updated', hi['apex_updated'])} |",
            f"| Partition filesystem entries | {fs_summary} |",
            "",
        ]
    )

    if sec.get("vbmeta_changes"):
        lines.extend(
            [
                "### VBMeta Rollback & Verification Changes",
                "",
                "| Image | Rollback Index | Flags | Algorithm |",
                "|---|---|---|---|",
            ]
        )
        for vname, vdiff in sec["vbmeta_changes"].items():
            lines.append(
                f"| `{vname}` | {vdiff['rollback_from']} -> {vdiff['rollback_to']} | "
                f"{vdiff['flags_from']} -> {vdiff['flags_to']} | "
                f"{vdiff['algorithm_from']} -> {vdiff['algorithm_to']} |"
            )
        lines.append("")

    # Boot, kernel, modules, and device tree.
    lines.extend(["## Boot, Kernel, Ramdisks & Device Tree", ""])
    if kernel_from != kernel_to:
        if kernel_short_from != kernel_short_to:
            lines.extend(
                [
                    f"- **Kernel version changed:** `{kernel_short_from}` -> `{kernel_short_to}`",
                    "",
                ]
            )
        else:
            lines.extend(
                [
                    f"- **Kernel rebuilt (same version):** `{kernel_short_to}`",
                    "",
                ]
            )
    else:
        lines.extend([f"- **Kernel version unchanged:** `{kernel_short_to}`", ""])

    for bname, binfo in boot.get("images", {}).items():
        notes: list[str] = []
        if binfo.get("cmdline_from") != binfo.get("cmdline_to"):
            notes.append(f"cmdline: `{binfo.get('cmdline_from')}` -> `{binfo.get('cmdline_to')}`")
        if binfo.get("bootconfig_from") != binfo.get("bootconfig_to"):
            notes.append("bootconfig changed")
        for rname, rdiff in binfo.get("ramdisk_changes", {}).items():
            notes.append(
                f"`{rname}`: +{len(rdiff['added'])} / -{len(rdiff['removed'])} "
                f"/ ~{len(rdiff['changed'])} entries"
            )
        if notes:
            lines.append(f"- **`{bname}.img`**: " + "; ".join(notes))

    km = boot["kernel_modules"]
    lines.append(
        f"- **Kernel modules (`.ko`)**: {km['total_from']} -> {km['total_to']} "
        f"(+{len(km['added'])} / -{len(km['removed'])} / ~{len(km['changed'])} changed)"
    )
    lines.append("")

    if km["added"] or km["removed"] or km["changed"]:
        lines.extend(["<details>", "<summary>Kernel module (`.ko`) details</summary>", ""])
        for p in km["added"][:40]:
            lines.append(f"- Added: `{p}`")
        if len(km["added"]) > 40:
            lines.append(f"- ... and {len(km['added']) - 40} more added modules in diff JSON")
        for p in km["removed"][:40]:
            lines.append(f"- Removed: `{p}`")
        if len(km["removed"]) > 40:
            lines.append(f"- ... and {len(km['removed']) - 40} more removed modules in diff JSON")
        km_mode, km_groups = _classify_km_vermagic_groups(km["changed"])
        if km_mode == "single_uniform":
            (vm_from, vm_to), items = km_groups[0]
            if vm_from != vm_to:
                lines.append(
                    f"- Uniform vermagic change across all {len(items)} changed modules: "
                    f"`{vm_from}` -> `{vm_to}`"
                )
            else:
                lines.append(
                    f"- Uniform rebuild across all {len(items)} changed modules "
                    f"(binary updated, vermagic unchanged: `{vm_to}`)"
                )
            for item in items[:40]:
                lines.append(f"- Changed: `{item['path']}`")
            if len(items) > 40:
                lines.append(f"- ... and {len(items) - 40} more changed modules in diff JSON")
        elif km_mode == "multi_group":
            per_group = max(8, 40 // len(km_groups))
            for (vm_from, vm_to), items in km_groups:
                prefixes = sorted({item["path"].split("/", 1)[0] for item in items})
                parts_str = ", ".join(f"`{p}`" for p in prefixes)
                if vm_from != vm_to:
                    lines.append(
                        f"- Vermagic group ({len(items)} modules in {parts_str}): "
                        f"`{vm_from}` -> `{vm_to}`"
                    )
                else:
                    lines.append(
                        f"- Rebuild group ({len(items)} modules in {parts_str}; "
                        f"binary updated, vermagic unchanged: `{vm_to}`)"
                    )
                for item in items[:per_group]:
                    lines.append(f"  - Changed: `{item['path']}`")
                if len(items) > per_group:
                    lines.append(f"  - ... and {len(items) - per_group} more in this group in diff JSON")
        else:
            for item in km["changed"][:40]:
                vm_from = item.get("vermagic_from") or "-"
                vm_to = item.get("vermagic_to") or "-"
                if item.get("vermagic_changed", vm_from != vm_to):
                    lines.append(f"- Changed: `{item['path']}` (vermagic: `{vm_from}` -> `{vm_to}`)")
                else:
                    lines.append(
                        f"- Changed: `{item['path']}` (binary updated, vermagic unchanged: `{vm_to}`)"
                    )
            if len(km["changed"]) > 40:
                lines.append(f"- ... and {len(km['changed']) - 40} more changed modules in diff JSON")
        lines.extend(["", "</details>", ""])

    ramdisk_diffs_all: list[tuple[str, str, dict[str, Any]]] = []
    for bname, binfo in boot.get("images", {}).items():
        for tpath, tdiff in binfo.get("ramdisk_text_diffs", {}).items():
            ramdisk_diffs_all.append((bname, tpath, tdiff))
    if ramdisk_diffs_all:
        lines.extend(
            [
                "<details>",
                f"<summary>Ramdisk config diffs ({len(ramdisk_diffs_all)} file(s))</summary>",
                "",
            ]
        )
        for bname, tpath, tdiff in ramdisk_diffs_all:
            lines.append(f"**`{bname}/{tpath}`**")
            if tdiff.get("lines"):
                lines.append("")
                lines.append("```diff")
                lines.extend(tdiff["lines"])
                if tdiff.get("truncated"):
                    lines.append(
                        f"... (truncated at {config.diff.inline_diff_max_lines} lines; "
                        "compare full snapshots)"
                    )
                lines.append("```")
                lines.append("")
            elif tdiff.get("truncated"):
                lines.append("- Modified (inline diff cap reached; compare full snapshots)")
        lines.extend(["</details>", ""])

    for dt_key, dt_info in dt.get("blobs", {}).items():
        if not dt_info.get("changed"):
            lines.append(f"- **`{dt_key}`**: unchanged")
            continue
        subs = ", ".join(dt_info.get("subsystems", [])) or "general"
        sz_from = _fmt_size(dt_info.get("size_from"))
        sz_to = _fmt_size(dt_info.get("size_to"))
        delta_cnt = dt_info["props_changed_total"]
        delta_lbl = "property delta" if delta_cnt == 1 else "property deltas"
        lines.append(
            f"- **`{dt_key}`**: changed ({sz_from} -> {sz_to}; "
            f"+{len(dt_info['nodes_added'])} / -{len(dt_info['nodes_removed'])} nodes, "
            f"{delta_cnt} {delta_lbl}; subsystems: {subs})"
        )
        if dt_info.get("patch_lines"):
            lines.extend(
                ["", "<details>", f"<summary>DTS unified diff for {dt_key}</summary>", "", "```diff"]
            )
            lines.extend(dt_info["patch_lines"])
            if dt_info.get("patch_truncated"):
                lines.append(
                    f"... (truncated at {config.diff.inline_diff_max_lines} lines; compare full snapshots)"
                )
            lines.extend(["```", "", "</details>"])
    lines.append("")

    # Fastboot images & super layout.
    lines.extend(["## Fastboot Images & Dynamic `super` Layout", ""])
    if fb["changed"] or fb["added"] or fb["removed"]:
        fb_hdr = (
            f"Fastboot image deltas ({hi['images_changed']} total: {len(fb['changed'])} modified, "
            f"{len(fb['added'])} added, {len(fb['removed'])} removed)"
        )
        lines.extend(
            [
                "<details>",
                f"<summary>{fb_hdr}</summary>",
                "",
                "| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |",
                "|---|---|---:|---:|---:|---|---|",
            ]
        )
        for item in fb["added"]:
            sz_s = _fmt_size(item["size_bytes"])
            sha_p = (item.get("sha256") or "")[:12]
            lines.append(f"| `{item['path']}` | added | - | {sz_s} | +{sz_s} | `{sha_p}` | - |")
        for item in fb["removed"]:
            sz_s = _fmt_size(item["size_bytes"])
            lines.append(f"| `{item['path']}` | removed | {sz_s} | - | -{sz_s} | - | - |")
        for item in fb["changed"]:
            old_b = item.get("old_banners") or []
            new_b = item.get("new_banners") or []
            rem_b = item.get("banners_removed")
            if rem_b is None:
                rem_b = [b for b in old_b if b not in new_b]
            add_b = item.get("banners_added")
            if add_b is None:
                add_b = [b for b in new_b if b not in old_b]
            if rem_b and add_b:
                old_s = ", ".join(f"`{b}`" for b in rem_b[:2])
                new_s = ", ".join(f"`{b}`" for b in add_b[:2])
                banner_str = f"{old_s} -> {new_s}"
            elif add_b:
                banner_str = "+" + ", ".join(f"`{b}`" for b in add_b[:2])
            elif rem_b:
                banner_str = "-" + ", ".join(f"`{b}`" for b in rem_b[:2])
            elif new_b:
                banner_str = f"`{new_b[0]}` (banner unchanged)"
            else:
                banner_str = "-"
            lines.append(
                f"| `{item['path']}` | changed | {_fmt_size(item['old_size'])} | "
                f"{_fmt_size(item['new_size'])} | {_fmt_bytes_delta(item['delta_bytes'])} | "
                f"`{(item.get('new_sha256') or '')[:12]}` | {banner_str} |"
            )
        lines.extend(["", "</details>", ""])

    if fb.get("scripts_diff") or fb.get("scatter_changes"):
        lines.extend(
            [
                "<details>",
                f"<summary>Flashing script & scatter changes "
                f"({len(fb.get('scripts_diff', {}))} script(s), "
                f"{len(fb.get('scatter_changes', []))} scatter entry(s))</summary>",
                "",
            ]
        )
        for sname, sdiff in fb.get("scripts_diff", {}).items():
            lines.append(f"**`{sname}`**")
            if sdiff.get("lines"):
                lines.extend(["", "```diff", *sdiff["lines"]])
                if sdiff.get("truncated"):
                    lines.append(
                        f"... (truncated at {config.diff.inline_diff_max_lines} lines; "
                        "compare full snapshots)"
                    )
                lines.extend(["```", ""])
        for sc in fb.get("scatter_changes", [])[:40]:
            lines.append(f"- Scatter `{sc['partition_name']}` changed")
        lines.extend(["", "</details>", ""])

    if sup.get("partitions"):
        lines.extend(
            [
                "| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |",
                "|---|---|---|---:|---:|---:|---:|",
            ]
        )
        for row in sup["partitions"]:
            lines.append(
                f"| `{row['name']}` | `{row['group']}` | {row['status']} | "
                f"{_fmt_size(row['old_size'])} | {_fmt_size(row['new_size'])} | "
                f"{_fmt_bytes_delta(row['delta_bytes'])} | {row['old_entries']} -> {row['new_entries']} |"
            )
        lines.append("")

    # Properties.
    lines.extend(["## System Properties (`*.prop`)", ""])
    if props["functional"]:
        lines.extend(
            [
                "| Partition | Key | Change | From | To |",
                "|---|---|---|---|---|",
            ]
        )
        for rec in props["functional"][:150]:
            part_cell = _fmt_prop_partition(rec["partition"] or "", rec.get("file"))
            fval = _fmt_prop_val(rec["from"])
            tval = _fmt_prop_val(rec["to"])
            lines.append(f"| {part_cell} | `{rec['key']}` | {rec['change']} | {fval} | {tval} |")
        if len(props["functional"]) > 150:
            lines.append(f"| ... | `{len(props['functional']) - 150} more` | see JSON | | |")
        lines.append("")
    else:
        lines.extend(["No functional property changes detected.", ""])

    if cust_info.get("keys_changed", 0) > 0:
        part_summaries: list[str] = []
        for pname, pinfo in sorted(cust_info.get("by_partition", {}).items()):
            counts: list[str] = []
            if pinfo.get("files_added"):
                counts.append(f"{pinfo['files_added']} added")
            if pinfo.get("files_removed"):
                counts.append(f"{pinfo['files_removed']} removed")
            if pinfo.get("files_modified"):
                counts.append(f"{pinfo['files_modified']} modified")
            counts.append(f"{pinfo['keys_changed']} keys")
            part_summaries.append(f"`{pname}` ({', '.join(counts)})")
        lines.extend(
            [
                f"- Regional `cust`/`opcust` `*.prop` profiles folded: {', '.join(part_summaries)}",
                "",
            ]
        )

    if props["metadata_only"]:
        lines.extend(
            [
                "<details>",
                f"<summary>Build-metadata property updates ({len(props['metadata_only'])} keys)</summary>",
                "",
                "| Partition | Key | From | To |",
                "|---|---|---|---|",
            ]
        )
        for rec in props["metadata_only"][:80]:
            part_cell = _fmt_prop_partition(rec["partition"] or "", rec.get("file"))
            fval = _fmt_prop_val(rec["from"])
            tval = _fmt_prop_val(rec["to"])
            lines.append(f"| {part_cell} | `{rec['key']}` | {fval} | {tval} |")
        if len(props["metadata_only"]) > 80:
            lines.append(f"| ... | `{len(props['metadata_only']) - 80} more in diff JSON` | | |")
        lines.extend(["", "</details>", ""])

    # VINTF, Features, Init & SELinux.
    lines.extend(["## VINTF HALs, Features, Init & SELinux", ""])
    if vintf["hals_added"] or vintf["hals_removed"] or vintf["hals_changed"]:
        for h in vintf["hals_added"][:30]:
            lines.append(f"- HAL added: `{h['hal']}` ({h['spec']})")
        if len(vintf["hals_added"]) > 30:
            lines.append(f"- ... and {len(vintf['hals_added']) - 30} more added HALs in diff JSON")
        for h in vintf["hals_removed"][:30]:
            lines.append(f"- HAL removed: `{h['hal']}`")
        if len(vintf["hals_removed"]) > 30:
            lines.append(f"- ... and {len(vintf['hals_removed']) - 30} more removed HALs in diff JSON")
        for h in vintf["hals_changed"][:30]:
            lines.append(f"- HAL changed: `{h['hal']}` (`{h['from']}` -> `{h['to']}`)")
        if len(vintf["hals_changed"]) > 30:
            lines.append(f"- ... and {len(vintf['hals_changed']) - 30} more changed HALs in diff JSON")
    else:
        lines.append("- VINTF HAL manifests: no changes")

    if vintf["features_added"] or vintf["features_removed"]:
        feat_parts = [f"+`{f}`" for f in vintf["features_added"][:10]]
        if len(vintf["features_added"]) > 10:
            feat_parts.append(f"+{len(vintf['features_added']) - 10} more")
        feat_parts.extend(f"-`{f}`" for f in vintf["features_removed"][:10])
        if len(vintf["features_removed"]) > 10:
            feat_parts.append(f"-{len(vintf['features_removed']) - 10} more")
        lines.append(
            f"- System features: +{len(vintf['features_added'])} / -{len(vintf['features_removed'])} "
            f"({', '.join(feat_parts)})"
        )
    lines.append(
        f"- Init `.rc` & `fstab`: +{len(init_fs['added'])} / -{len(init_fs['removed'])} / "
        f"~{len(init_fs['changed'])} files"
    )
    lines.append(
        f"- SELinux policy: types +{len(sel['types_added'])}/-{len(sel['types_removed'])}, "
        f"attributes +{len(sel['attributes_added'])}/-{len(sel['attributes_removed'])}, "
        f"allow rules {sel['rule_count_from']} -> {sel['rule_count_to']} ({sel['rule_count_delta']:+d}), "
        f"contexts +{sel['contexts_added_total']}/-{sel['contexts_removed_total']}"
    )
    lines.append("")

    if init_fs["added"] or init_fs["removed"] or init_fs["changed"]:
        init_hdr = (
            f"Init `.rc` & `fstab` details (+{len(init_fs['added'])} / "
            f"-{len(init_fs['removed'])} / ~{len(init_fs['changed'])})"
        )
        lines.extend(["<details>", f"<summary>{init_hdr}</summary>", ""])
        for p in init_fs["added"][:50]:
            lines.append(f"- Added: `{p}`")
        if len(init_fs["added"]) > 50:
            lines.append(f"- ... and {len(init_fs['added']) - 50} more added files in diff JSON")
        for p in init_fs["removed"][:50]:
            lines.append(f"- Removed: `{p}`")
        if len(init_fs["removed"]) > 50:
            lines.append(f"- ... and {len(init_fs['removed']) - 50} more removed files in diff JSON")
        max_rc_md = config.diff.max_inline_patch_files
        changed_items = list(init_fs["changed"].items())
        for p, idiff in changed_items[:max_rc_md]:
            if idiff.get("lines"):
                lines.extend(["", f"**`{p}`**", "", "```diff", *idiff["lines"]])
                if idiff.get("truncated"):
                    lines.append(
                        f"... (truncated at {config.diff.inline_diff_max_lines} lines; "
                        "compare full snapshots)"
                    )
                lines.append("```")
        if len(changed_items) > max_rc_md:
            lines.append(
                f"- ... and {len(changed_items) - max_rc_md} more modified init/fstab files in diff JSON"
            )
        lines.extend(["", "</details>", ""])

    # Packages & Native Binaries.
    lines.extend(["## Packages & Native Binaries", ""])
    if pkgs["added"] or pkgs["removed"] or pkgs["updated"]:
        pkg_hdr = (
            f"APK & APEX changes (+{len(pkgs['added'])} / -{len(pkgs['removed'])} / "
            f"~{len(pkgs['updated'])})"
        )
        lines.extend(
            [
                "<details>",
                f"<summary>{pkg_hdr}</summary>",
                "",
                "| Kind | Package / Path | Change | Version | Size Delta |",
                "|---|---|---|---|---:|",
            ]
        )
        add_labels = _format_pkg_labels(pkgs["added"], "path")
        for p, label in zip(pkgs["added"][:80], add_labels):
            ver = p.get("version_name") or p.get("version_code") or "-"
            chg = (
                f"added (moved from `{p['moved_from_partition']}`)"
                if p.get("moved_from_partition")
                else "added"
            )
            lines.append(f"| {p['kind']} | `{label}` | {chg} | `{ver}` | +{_fmt_size(p['size_bytes'])} |")
        if len(pkgs["added"]) > 80:
            lines.append(
                f"| ... | `... and {len(pkgs['added']) - 80} more added in diff JSON` | - | - | - |"
            )
        rem_labels = _format_pkg_labels(pkgs["removed"], "path")
        for p, label in zip(pkgs["removed"][:80], rem_labels):
            ver = p.get("version_name") or p.get("version_code") or "-"
            chg = (
                f"removed (moved to `{p['moved_to_partition']}`)"
                if p.get("moved_to_partition")
                else "removed"
            )
            lines.append(f"| {p['kind']} | `{label}` | {chg} | `{ver}` | -{_fmt_size(p['size_bytes'])} |")
        if len(pkgs["removed"]) > 80:
            lines.append(
                f"| ... | `... and {len(pkgs['removed']) - 80} more removed in diff JSON` | - | - | - |"
            )
        upd_labels = _format_pkg_labels(pkgs["updated"], "path_to")
        for p, label in zip(pkgs["updated"][:150], upd_labels):
            v_old = p.get("version_name_from") or p.get("version_code_from") or "-"
            v_new = p.get("version_name_to") or p.get("version_code_to") or "-"
            lines.append(
                f"| {p['kind']} | `{label}` | updated | `{v_old}` -> `{v_new}` | "
                f"{_fmt_bytes_delta(p['delta_bytes'])} |"
            )
        if len(pkgs["updated"]) > 150:
            lines.append(
                f"| ... | `... and {len(pkgs['updated']) - 150} more updated in diff JSON` | - | - | - |"
            )
        lines.extend(["", "</details>", ""])

    sym_changed = elf.get("symbols_changed", [])
    rebuilt_cnt = elf.get("rebuilt_same_abi_count", elf.get("rebuilt_same_deps_count", 0))
    elf_hdr = (
        f"Native ELF binaries & shared libraries (+{len(elf['added'])} / -{len(elf['removed'])} / "
        f"{len(elf['deps_changed'])} DT_NEEDED changed, {len(sym_changed)} symbol ABI changed, "
        f"{rebuilt_cnt} rebuilt)"
    )
    lines.extend(["<details>", f"<summary>{elf_hdr}</summary>", ""])
    for item in elf["added"][:50]:
        lines.append(f"- Added `{item['path']}` ({item.get('arch') or '-'})")
    if len(elf["added"]) > 50:
        lines.append(f"- ... and {len(elf['added']) - 50} more added binaries in diff JSON")
    for item in elf["removed"][:50]:
        lines.append(f"- Removed `{item['path']}` ({item.get('arch') or '-'})")
    if len(elf["removed"]) > 50:
        lines.append(f"- ... and {len(elf['removed']) - 50} more removed binaries in diff JSON")
    for item in elf["deps_changed"][:80]:
        parts_s = []
        if item.get("soname_from") != item.get("soname_to"):
            sf = item.get("soname_from") or "none"
            st = item.get("soname_to") or "none"
            parts_s.append(f"soname `{sf}` -> `{st}`")
        if item["needed_added"]:
            parts_s.append("+" + ",".join(item["needed_added"]))
        if item["needed_removed"]:
            parts_s.append("-" + ",".join(item["needed_removed"]))
        detail = "; ".join(parts_s) if parts_s else "metadata changed"
        lines.append(f"- Dependencies changed `{item['path']}`: {detail}")
    if len(elf["deps_changed"]) > 80:
        lines.append(
            f"- ... and {len(elf['deps_changed']) - 80} more dependency changes in diff JSON"
        )
    if sym_changed:
        prioritized_syms = sorted(
            sym_changed,
            key=lambda x: (
                -(x.get("exports_removed_count", 0) + x.get("imports_added_count", 0)),
                -(x.get("exports_added_count", 0) + x.get("imports_removed_count", 0)),
                x["path"],
            ),
        )
        for item in prioritized_syms[:60]:
            sym_parts: list[str] = []
            if item.get("exports_removed"):
                sym_parts.append(_fmt_sym_preview("-exports", item["exports_removed"]))
            if item.get("imports_added"):
                sym_parts.append(_fmt_sym_preview("+imports", item["imports_added"]))
            if item.get("exports_added"):
                sym_parts.append(_fmt_sym_preview("+exports", item["exports_added"]))
            if item.get("imports_removed"):
                sym_parts.append(_fmt_sym_preview("-imports", item["imports_removed"]))
            lines.append(f"- Symbols changed `{item['path']}`: {'; '.join(sym_parts)}")
        if len(sym_changed) > 60:
            lines.append(
                f"- ... and {len(sym_changed) - 60} more symbol-changed binaries in diff JSON"
            )
    lines.extend(["", "</details>", ""])

    lines.extend(
        [
            "### Partition Filesystem Summary",
            "",
            "| Partition | Added | Removed | Modified | Unchanged | Derived Folded |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for pname, pstats in fs["by_partition"].items():
        lines.append(
            f"| `{pname}` | {pstats['added']} | {pstats['removed']} | {pstats['modified']} | "
            f"{pstats['unchanged']} | {pstats['folded_derived_count']} |"
        )
    lines.append("")
    trunc_list = report.get("meta", {}).get("truncated_sections", [])
    if trunc_list:
        lines.append(
            f"> Note: {len(trunc_list)} section(s) were bounded in Markdown previews "
            f"(full file, property, context, and symbol lists are in diff JSON): "
            f"`{', '.join(trunc_list[:8])}`"
            + (", ..." if len(trunc_list) > 8 else "")
            + "."
        )
        lines.append("")
    return "\n".join(lines)


def render_release_diff_summary(
    report: dict[str, Any],
    repo: str,
    release_tag: str,
    config: DeviceConfig | None = None,
) -> str:
    """Render a concise diff summary block suitable for embedding in GitHub Release Notes."""
    frm = report["from"]
    to = report["to"]
    hi = report["highlights"]
    md_asset, json_asset = diff_asset_names(frm["version"], to["version"])
    base_dl = f"https://github.com/{repo}/releases/download/{release_tag}"
    region = report.get("region")
    if config and config.diff.diffs_branch.strip() and region:
        view_url = config.diff_md_url(repo, region, release_tag, md_asset)
        reports_line = (
            f"Full reports: [View diff.md]({view_url}) | "
            f"[Download diff.md]({base_dl}/{md_asset}) | "
            f"[{json_asset}]({base_dl}/{json_asset})"
        )
    else:
        reports_line = (
            f"Full reports: [{md_asset}]({base_dl}/{md_asset}) | [{json_asset}]({base_dl}/{json_asset})"
        )

    hos = f"{hi.get('hyperos_from') or '-'} -> {hi.get('hyperos_to') or '-'}"
    and_v = f"{hi.get('android_from') or '-'} -> {hi.get('android_to') or '-'}"
    sp_s = f"{hi.get('security_patch_from') or '-'} -> {hi.get('security_patch_to') or '-'}"
    arb_s = f"`{hi.get('arb_from') or '-'}` -> `{hi.get('arb_to') or '-'}` (`{hi['arb_status']}`)"
    flags_s = (
        f"kernel={hi['kernel_changed']}, dtb={hi['dtb_changed']}, "
        f"dtbo={hi['dtbo_changed']}, modem={hi['modem_changed']}"
    )
    sup_parts = [f"{hi['super_resized']} dynamic partitions resized"]
    if hi.get("super_added"):
        sup_parts.append(f"{hi['super_added']} added")
    if hi.get("super_removed"):
        sup_parts.append(f"{hi['super_removed']} removed")
    counts_s = (
        f"{hi['images_changed']} images changed, {', '.join(sup_parts)}, "
        f"{hi['props_changed']} functional props"
    )
    pkgs_s = (
        f"+{hi['apks_added']} / -{hi['apks_removed']} / ~{hi['apks_updated']} APKs, "
        f"+{hi.get('apex_added', 0)} / -{hi.get('apex_removed', 0)} / ~{hi['apex_updated']} APEX"
    )

    lines = [
        f"### Changes Since `{frm['version']}`",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| HyperOS / Android | {hos} / {and_v} |",
        f"| Security Patch | {sp_s} |",
        f"| Anti-Rollback (`anti_version`) | {arb_s} |",
        f"| Kernel / DTB / DTBO / Modem | {flags_s} |",
        f"| Fastboot / Super / Props | {counts_s} |",
        f"| Packages (APK / APEX) | {pkgs_s} |",
        "",
        reports_line,
    ]
    return "\n".join(lines)


def publish_diff_artifacts(
    report: dict[str, Any],
    md_path: Path,
    json_path: Path,
    *,
    config: DeviceConfig,
    repo: str,
    force: bool = False,
    client: GitHubClient | None = None,
    logger: Any = None,
) -> dict[str, Any]:
    """Upload diff `.md`/`.json` to `<to_version>` release and update its release notes summary."""
    gh = client or GitHubClient(repo)
    if not gh.token:
        raise RuntimeError("No GitHub token found (set GITHUB_TOKEN or GH_TOKEN)")

    to_ver = report["to"]["version"]
    release = gh.get_release_by_tag(to_ver, include_drafts=False)
    if not release:
        raise RuntimeError(f"Published release '{to_ver}' not found in {repo}")

    existing_assets = {a["name"]: a for a in release.get("assets", [])}
    for asset_path in (md_path, json_path):
        local_size = asset_path.stat().st_size
        if asset_path.name in existing_assets:
            existing_size = existing_assets[asset_path.name].get("size")
            if not force and existing_size == local_size:
                if logger:
                    logger.info("Release %s already has %s; skipping upload", to_ver, asset_path.name)
                continue
            gh.delete_asset(existing_assets[asset_path.name]["id"])
        if logger:
            logger.info("Uploading %s to release %s...", asset_path.name, to_ver)
        uploaded = gh.upload_asset(release, asset_path)
        remote_size = uploaded.get("size") if isinstance(uploaded, dict) else None
        if remote_size is not None and remote_size != local_size:
            raise RuntimeError(
                f"Uploaded diff asset size mismatch for {asset_path.name}: "
                f"got {remote_size}, expected {local_size}"
            )

    summary_md = render_release_diff_summary(report, repo, to_ver, config=config)
    current_body = release.get("body") or ""
    updated_body = publish_release.upsert_release_diff_summary(current_body, summary_md)
    if updated_body != current_body:
        gh.update_release(release["id"], body=updated_body)

    return {
        "release_tag": to_ver,
        "md_asset": md_path.name,
        "json_asset": json_path.name,
    }


def make_diff_result_record(
    report: dict[str, Any],
    md_path: Path,
    json_path: Path,
) -> dict[str, Any]:
    """Construct the compact manifest entry written to `manifests/diffs/<region>.json`."""
    gen_at = report.get("meta", {}).get("generated_at") or datetime.now(timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )
    return {
        "region": report.get("region"),
        "from_version": report["from"]["version"],
        "to_version": report["to"]["version"],
        "from_build_date": report["from"].get("build_date") or "",
        "to_build_date": report["to"].get("build_date") or "",
        "release_tag": report["to"]["version"],
        "md_asset": md_path.name,
        "json_asset": json_path.name,
        "md_sha256": _sha256_bytes(md_path.read_bytes()),
        "json_sha256": _sha256_bytes(json_path.read_bytes()),
        "generated_at": gen_at,
        "highlights": report["highlights"],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate human-readable (.md) and machine-readable (.json) firmware diff reports."
    )
    parser.add_argument("from_version", nargs="?", help="Older firmware version tag.")
    parser.add_argument("to_version", nargs="?", help="Newer firmware version tag.")
    parser.add_argument("--from-snapshot", type=Path, help="Local snapshot.json.gz for the older build.")
    parser.add_argument("--to-snapshot", type=Path, help="Local snapshot.json.gz for the newer build.")
    parser.add_argument("--from-dir", type=Path, help="Local staged assets directory for the older build.")
    parser.add_argument("--to-dir", type=Path, help="Local staged assets directory for the newer build.")
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=Path("."),
        help="Output directory for diff files.",
    )
    parser.add_argument("--snapshot-cache-dir", type=Path, help="Optional cache directory for snapshots.")
    parser.add_argument("--work-dir", type=Path, help="Optional scratch directory for snapshot extraction.")
    parser.add_argument(
        "--auto-snapshot",
        action="store_true",
        dest="auto_snapshot",
        default=True,
        help="Build missing snapshots automatically from GitHub Releases (default).",
    )
    parser.add_argument(
        "--no-auto-snapshot",
        action="store_false",
        dest="auto_snapshot",
        help="Require pre-uploaded snapshot.json.gz on releases instead of building missing ones.",
    )
    parser.add_argument(
        "--rebuild-snapshots",
        action="store_true",
        help="Rebuild snapshot.json.gz from release partition assets instead of using cached ones.",
    )
    parser.add_argument(
        "--upload-missing-snapshots",
        action="store_true",
        help="Upload newly built snapshots to their releases when auto-snapshotted.",
    )
    parser.add_argument("--no-aria2", action="store_true", help="Force Python stdlib downloader.")
    parser.add_argument("--publish", action="store_true", help="Upload diff files and update release notes.")
    parser.add_argument("--result-out", type=Path, help="Write JSON diff manifest result entry.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing diff release assets.")
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="Allow partial snapshots when optional tools are missing.",
    )
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--repo", help="GitHub repository override (owner/repo).")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)
    parser.add_argument("--manifests-dir", type=Path, default=DEFAULT_MANIFESTS_DIR)
    parser.add_argument("--json", action="store_true", dest="json_output")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logger = configure_logging(args.verbose, name="diff_firmware")
    config = load_config(args.config)
    repo = config.repository(args.repo)

    using_snapshots = bool(args.from_snapshot and args.to_snapshot)
    using_dirs = bool(args.from_dir and args.to_dir)
    using_versions = bool(args.from_version and args.to_version)
    if not (using_snapshots or using_dirs or using_versions):
        logger.error(
            "Provide `<from_version> <to_version>`, `--from-snapshot/--to-snapshot`, or `--from-dir/--to-dir`"
        )
        return 1

    try:
        from_snap_sha: str | None = None
        to_snap_sha: str | None = None
        if using_snapshots:
            from_snap_sha = _sha256_file(args.from_snapshot)
            to_snap_sha = _sha256_file(args.to_snapshot)
            old_snap = snapshot_firmware.read_snapshot_gz(args.from_snapshot)
            new_snap = snapshot_firmware.read_snapshot_gz(args.to_snapshot)
        elif using_dirs:
            old_snap = snapshot_firmware.build_snapshot_from_assets_dir(
                args.from_dir,
                config=config,
                manifests_dir=args.manifests_dir,
                allow_partial=args.allow_partial,
                logger=logger,
            )
            new_snap = snapshot_firmware.build_snapshot_from_assets_dir(
                args.to_dir,
                config=config,
                manifests_dir=args.manifests_dir,
                allow_partial=args.allow_partial,
                logger=logger,
            )
        else:
            args.output_dir.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(
                prefix="degas_diff_", dir=args.output_dir.resolve()
            ) as tmp:
                tmp_path = Path(tmp)
                cache_dir = args.snapshot_cache_dir or (tmp_path / "cache")
                work_dir = args.work_dir or (tmp_path / "work")
                gh = GitHubClient(repo)

                def _get(ver: str) -> tuple[dict[str, Any], str]:
                    if args.auto_snapshot:
                        ver_work = work_dir / ver
                        try:
                            snap_p, snap, _ = snapshot_firmware.obtain_or_build_snapshot(
                                ver,
                                config=config,
                                manifests_dir=args.manifests_dir,
                                repo=repo,
                                cache_dir=cache_dir,
                                work_dir=ver_work,
                                upload_if_missing=(args.upload_missing_snapshots or args.publish),
                                force_rebuild=args.rebuild_snapshots,
                                allow_partial=args.allow_partial,
                                no_aria2=args.no_aria2,
                                client=gh,
                                logger=logger,
                            )
                        finally:
                            shutil.rmtree(ver_work, ignore_errors=True)
                        return snap, _sha256_file(snap_p)

                    cached = cache_dir / f"{ver}.{config.diff.snapshot_asset_name}"
                    if cached.is_file():
                        return snapshot_firmware.read_snapshot_gz(cached), _sha256_file(cached)
                    rel = gh.get_release_by_tag(ver, include_drafts=False)
                    if not rel:
                        raise RuntimeError(f"Release '{ver}' not found in {repo}")
                    assets = {a["name"]: a for a in rel.get("assets", [])}
                    snap_name = config.diff.snapshot_asset_name
                    if snap_name not in assets:
                        raise RuntimeError(
                            f"Release '{ver}' lacks {snap_name}; pass --auto-snapshot to build it"
                        )
                    cache_dir.mkdir(parents=True, exist_ok=True)
                    gh.download_asset(assets[snap_name], cached)
                    return snapshot_firmware.read_snapshot_gz(cached), _sha256_file(cached)

                old_snap, from_snap_sha = _get(args.from_version)
                new_snap, to_snap_sha = _get(args.to_version)

        # Backfill missing build_date/region from manifests if local snapshot lacked it.
        for snap in (old_snap, new_snap):
            if not snap.get("build_date") or not snap.get("region"):
                try:
                    reg, _, bmeta = find_build(config, snap["version"], args.manifests_dir)
                    snap["region"] = snap.get("region") or reg
                    snap["build_date"] = snap.get("build_date") or bmeta.get("build_date")
                    snap["android"] = snap.get("android") or bmeta.get("android")
                    snap["hyperos"] = snap.get("hyperos") or bmeta.get("hyperos")
                except KeyError:
                    pass

        report = compute_diff_report(
            old_snap,
            new_snap,
            config,
            from_snapshot_sha256=from_snap_sha,
            to_snapshot_sha256=to_snap_sha,
        )
        md_text = render_diff_markdown(report, config)
        md_name, json_name = diff_asset_names(report["from"]["version"], report["to"]["version"])

        args.output_dir.mkdir(parents=True, exist_ok=True)
        md_path = args.output_dir / md_name
        json_path = args.output_dir / json_name
        if not args.dry_run:
            md_path.write_text(md_text, encoding="utf-8")
            json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

        if args.publish and not args.dry_run:
            publish_diff_artifacts(
                report,
                md_path,
                json_path,
                config=config,
                repo=repo,
                force=args.force,
                logger=logger,
            )

        result_rec = make_diff_result_record(report, md_path, json_path) if not args.dry_run else None
        if args.result_out and result_rec is not None and not args.dry_run:
            args.result_out.parent.mkdir(parents=True, exist_ok=True)
            args.result_out.write_text(json.dumps(result_rec, indent=2) + "\n", encoding="utf-8")
    except Exception as exc:
        logger.error("Diff failed: %s", exc)
        return 1

    logger.info(
        "Generated %s and %s (ARB=%s, props=%d, apks_updated=%d)",
        md_name,
        json_name,
        report["highlights"]["arb_status"],
        report["highlights"]["props_changed"],
        report["highlights"]["apks_updated"],
    )
    if args.json_output:
        print(
            json.dumps(
                {
                    "from_version": report["from"]["version"],
                    "to_version": report["to"]["version"],
                    "md_path": str(md_path),
                    "json_path": str(json_path),
                    "highlights": report["highlights"],
                },
                indent=2,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
