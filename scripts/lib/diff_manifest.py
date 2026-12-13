"""Atomic regional diff manifest I/O, sorting, merging, and schema validation."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from scripts.lib import resolve_diffs_dir
from scripts.lib.config import DeviceConfig
from scripts.lib.parser import version_sort_key

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

REQUIRED_DIFF_KEYS = {
    "from_version",
    "to_version",
    "from_build_date",
    "to_build_date",
    "release_tag",
    "md_asset",
    "json_asset",
    "md_sha256",
    "json_sha256",
    "generated_at",
    "highlights",
}

HIGHLIGHT_KEYS = (
    "arb_changed",
    "arb_status",
    "arb_from",
    "arb_to",
    "security_patch_from",
    "security_patch_to",
    "hyperos_from",
    "hyperos_to",
    "android_from",
    "android_to",
    "kernel_changed",
    "dtb_changed",
    "dtbo_changed",
    "modem_changed",
    "images_changed",
    "super_resized",
    "super_added",
    "super_removed",
    "props_changed",
    "metadata_props_changed",
    "vintf_changed",
    "apks_added",
    "apks_removed",
    "apks_updated",
    "apex_added",
    "apex_removed",
    "apex_updated",
    "added",
    "removed",
    "modified",
    "unchanged",
    "folded_derived_count",
)

BOOL_HIGHLIGHT_KEYS = {"arb_changed", "kernel_changed", "dtb_changed", "dtbo_changed", "modem_changed"}
INT_HIGHLIGHT_KEYS = {
    "images_changed",
    "super_resized",
    "super_added",
    "super_removed",
    "props_changed",
    "metadata_props_changed",
    "vintf_changed",
    "apks_added",
    "apks_removed",
    "apks_updated",
    "apex_added",
    "apex_removed",
    "apex_updated",
    "added",
    "removed",
    "modified",
    "unchanged",
    "folded_derived_count",
}
STR_OR_NULL_HIGHLIGHT_KEYS = {
    "arb_from",
    "arb_to",
    "security_patch_from",
    "security_patch_to",
    "hyperos_from",
    "hyperos_to",
    "android_from",
    "android_to",
}
VALID_ARB_STATUSES = {"unchanged", "increased", "decreased", "unknown"}


def diff_manifest_path(
    region: str,
    manifests_dir: Path | None = None,
    diffs_dir: Path | None = None,
    subdir: str = "diffs",
) -> Path:
    """Return the path to a region's diff manifest file."""
    base = resolve_diffs_dir(manifests_dir, diffs_dir, subdir=subdir)
    return base / f"{region}.json"


def empty_diff_manifest(region: str) -> dict[str, Any]:
    """Construct an empty v1 diff manifest object for a region."""
    return {
        "schema_version": 1,
        "region": region,
        "diffs": [],
    }


def _diff_sort_key(entry: dict[str, Any]) -> tuple[Any, Any]:
    return (
        version_sort_key(entry.get("to_version", ""), entry.get("to_build_date", "")),
        version_sort_key(entry.get("from_version", ""), entry.get("from_build_date", "")),
    )


def sort_diffs(diffs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sort diff entries strictly latest-to-oldest in place and return the list."""
    diffs.sort(key=_diff_sort_key, reverse=True)
    return diffs


def load_diff_manifest(
    region: str,
    manifests_dir: Path | None = None,
    diffs_dir: Path | None = None,
    subdir: str = "diffs",
) -> dict[str, Any]:
    """Load a region diff manifest, returning an empty manifest if absent."""
    path = diff_manifest_path(region, manifests_dir, diffs_dir, subdir=subdir)
    if not path.exists():
        return empty_diff_manifest(region)
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_all_diff_manifests(
    config: DeviceConfig,
    manifests_dir: Path | None = None,
    diffs_dir: Path | None = None,
) -> dict[str, dict[str, Any]]:
    """Load diff manifests for all configured regions in config order."""
    subdir = config.diff.diffs_subdir
    return {
        region: load_diff_manifest(region, manifests_dir, diffs_dir, subdir=subdir)
        for region in config.regions
    }


def save_diff_manifest(
    diff_manifest: dict[str, Any],
    manifests_dir: Path | None = None,
    diffs_dir: Path | None = None,
    subdir: str = "diffs",
) -> Path:
    """Sort diffs latest-to-oldest and atomically write a region diff manifest."""
    region = diff_manifest["region"]
    path = diff_manifest_path(region, manifests_dir, diffs_dir, subdir=subdir)
    path.parent.mkdir(parents=True, exist_ok=True)
    sort_diffs(diff_manifest["diffs"])

    tmp_path = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    with tmp_path.open("w", encoding="utf-8") as fh:
        json.dump(diff_manifest, fh, indent=2)
        fh.write("\n")
    os.replace(tmp_path, path)
    return path


def canonical_adjacent_map(released_builds: list[dict[str, Any]]) -> dict[str, str]:
    """Return `{to_version: from_version}` for consecutive released builds oldest-to-newest."""
    ordered = sorted(
        [b for b in released_builds if b.get("status") == "released" and b.get("release_tag")],
        key=lambda item: version_sort_key(item.get("version", ""), item.get("build_date", "")),
    )
    return {
        ordered[idx + 1]["version"]: ordered[idx]["version"]
        for idx in range(len(ordered) - 1)
    }


def upsert_diff(
    diff_manifest: dict[str, Any],
    entry: dict[str, Any],
    *,
    canonical_prev_for_to: str | None = None,
) -> bool:
    """Insert or update a diff record, pruning superseded entries if canonical adjacent replaced them.

    Returns True if a new entry was inserted, False if an existing pair was updated.
    """
    from_ver = entry["from_version"]
    to_ver = entry["to_version"]
    diffs = diff_manifest["diffs"]

    if canonical_prev_for_to is not None and from_ver == canonical_prev_for_to:
        diff_manifest["diffs"] = [
            d
            for d in diffs
            if not (d.get("to_version") == to_ver and d.get("from_version") != canonical_prev_for_to)
        ]
        diffs = diff_manifest["diffs"]

    for idx, existing in enumerate(diffs):
        if existing.get("from_version") == from_ver and existing.get("to_version") == to_ver:
            diffs[idx] = dict(entry)
            sort_diffs(diffs)
            return False

    diffs.append(dict(entry))
    sort_diffs(diffs)
    return True


def prune_non_adjacent_diffs(
    diff_manifest: dict[str, Any],
    released_builds: list[dict[str, Any]],
) -> int:
    """Remove superseded `(A -> C)` records only once canonical `(B2 -> C)` is present."""
    canonical = canonical_adjacent_map(released_builds)
    present_pairs = {(d.get("from_version"), d.get("to_version")) for d in diff_manifest.get("diffs", [])}

    kept: list[dict[str, Any]] = []
    removed = 0
    for entry in diff_manifest.get("diffs", []):
        to_ver = entry.get("to_version")
        from_ver = entry.get("from_version")
        expected_prev = canonical.get(to_ver)
        if expected_prev and from_ver != expected_prev and (expected_prev, to_ver) in present_pairs:
            removed += 1
            continue
        kept.append(entry)

    if removed:
        diff_manifest["diffs"] = sort_diffs(kept)
    return removed


def validate_diff_manifest_data(
    diff_manifest: dict[str, Any],
    expected_region: str,
    config: DeviceConfig,
    build_manifest: dict[str, Any] | None = None,
) -> list[str]:
    """Validate a loaded diff manifest dict and return a list of error strings."""
    errors: list[str] = []

    if diff_manifest.get("schema_version") != 1:
        errors.append(f"diffs/{expected_region}: schema_version must be 1")
    if diff_manifest.get("region") != expected_region:
        errors.append(
            f"diffs/{expected_region}: manifest region '{diff_manifest.get('region')}' != '{expected_region}'"
        )

    diffs = diff_manifest.get("diffs")
    if not isinstance(diffs, list):
        errors.append(f"diffs/{expected_region}: 'diffs' must be a list")
        return errors

    builds_by_ver: dict[str, dict[str, Any]] = {}
    if build_manifest is not None:
        builds_by_ver = {
            b["version"]: b
            for b in build_manifest.get("builds", [])
            if isinstance(b, dict) and "version" in b
        }

    seen_pairs: set[tuple[str, str]] = set()
    for idx, entry in enumerate(diffs):
        label = f"diffs/{expected_region}[{idx}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: entry must be an object")
            continue

        missing = REQUIRED_DIFF_KEYS - set(entry.keys())
        extra = set(entry.keys()) - REQUIRED_DIFF_KEYS
        if missing:
            errors.append(f"{label}: missing keys {sorted(missing)}")
        if extra:
            errors.append(f"{label}: unexpected keys {sorted(extra)}")

        from_ver = str(entry.get("from_version", ""))
        to_ver = str(entry.get("to_version", ""))
        if not from_ver or not to_ver:
            errors.append(f"{label}: from_version and to_version must be non-empty")
        elif from_ver == to_ver:
            errors.append(f"{label}: from_version and to_version cannot be identical ('{to_ver}')")

        pair = (from_ver, to_ver)
        if pair in seen_pairs:
            errors.append(f"{label}: duplicate diff pair '{from_ver}' -> '{to_ver}'")
        seen_pairs.add(pair)

        expected_region_from = config.region_by_version(from_ver)
        expected_region_to = config.region_by_version(to_ver)
        if expected_region_from and expected_region_from != expected_region:
            errors.append(f"{label}: from_version '{from_ver}' belongs to '{expected_region_from}'")
        if expected_region_to and expected_region_to != expected_region:
            errors.append(f"{label}: to_version '{to_ver}' belongs to '{expected_region_to}'")

        for date_key in ("from_build_date", "to_build_date"):
            if not DATE_RE.match(str(entry.get(date_key, ""))):
                errors.append(f"{label}: invalid {date_key} '{entry.get(date_key)}'")

        if not ISO_UTC_RE.match(str(entry.get("generated_at", ""))):
            errors.append(f"{label}: invalid UTC ISO-8601 generated_at '{entry.get('generated_at')}'")

        for sha_key in ("md_sha256", "json_sha256"):
            sha_val = entry.get(sha_key)
            if not isinstance(sha_val, str) or not SHA256_RE.match(sha_val):
                errors.append(f"{label}: invalid {sha_key} '{sha_val}'")

        for text_key in ("release_tag", "md_asset", "json_asset"):
            if not isinstance(entry.get(text_key), str) or not entry[text_key]:
                errors.append(f"{label}: {text_key} must be a non-empty string")

        if builds_by_ver:
            for ver_key, ver in (("from_version", from_ver), ("to_version", to_ver)):
                b = builds_by_ver.get(ver)
                if b is None:
                    errors.append(f"{label}: {ver_key} '{ver}' not found in manifests/{expected_region}.json")
                elif b.get("status") != "released":
                    errors.append(f"{label}: {ver_key} '{ver}' has status '{b.get('status')}', not released")

        highlights = entry.get("highlights")
        if not isinstance(highlights, dict):
            errors.append(f"{label}: highlights must be an object")
        else:
            h_keys = set(highlights.keys())
            expected_h = set(HIGHLIGHT_KEYS)
            if h_keys != expected_h:
                h_missing = sorted(expected_h - h_keys)
                h_extra = sorted(h_keys - expected_h)
                if h_missing:
                    errors.append(f"{label}: highlights missing keys {h_missing}")
                if h_extra:
                    errors.append(f"{label}: highlights unexpected keys {h_extra}")
            for bk in BOOL_HIGHLIGHT_KEYS:
                if bk in highlights and not isinstance(highlights[bk], bool):
                    errors.append(f"{label}: highlights.{bk} must be boolean")
            for ik in INT_HIGHLIGHT_KEYS:
                val = highlights.get(ik)
                if ik in highlights and (
                    isinstance(val, bool) or not isinstance(val, int) or val < 0
                ):
                    errors.append(f"{label}: highlights.{ik} must be a non-negative integer")
            for sk in STR_OR_NULL_HIGHLIGHT_KEYS:
                val = highlights.get(sk)
                if sk in highlights and val is not None and not isinstance(val, str):
                    errors.append(f"{label}: highlights.{sk} must be string or null")
            if highlights.get("arb_status") not in VALID_ARB_STATUSES:
                errors.append(f"{label}: invalid highlights.arb_status '{highlights.get('arb_status')}'")

    expected_order = [
        (d.get("from_version"), d.get("to_version"))
        for d in sorted(diffs, key=_diff_sort_key, reverse=True)
    ]
    actual_order = [(d.get("from_version"), d.get("to_version")) for d in diffs]
    if actual_order != expected_order:
        errors.append(f"diffs/{expected_region}: diffs are not sorted strictly latest-to-oldest")

    return errors
