#!/usr/bin/env python3
"""Apply diff result JSON files and reconcile live GitHub diff assets into manifests/diffs/."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.diff_firmware import diff_asset_names  # noqa: E402
from scripts.lib import DEFAULT_CONFIG_PATH, DEFAULT_MANIFESTS_DIR  # noqa: E402
from scripts.lib.config import load_config  # noqa: E402
from scripts.lib.diff_manifest import (  # noqa: E402
    HIGHLIGHT_KEYS,
    canonical_adjacent_map,
    load_all_diff_manifests,
    prune_non_adjacent_diffs,
    save_diff_manifest,
    upsert_diff,
)
from scripts.lib.github_api import GitHubAPIError, GitHubClient  # noqa: E402
from scripts.lib.http import download_file_urllib  # noqa: E402
from scripts.lib.log import configure_logging  # noqa: E402
from scripts.lib.manifest import load_all_manifests  # noqa: E402
from scripts.lib.parser import version_sort_key  # noqa: E402


def _normalize_iso_utc(raw: str | None) -> str:
    if not raw:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return raw[:19] + "Z" if len(raw) >= 19 else raw


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Merge diff result JSON files and optional live release diff assets into manifests/diffs/."
        )
    )
    parser.add_argument("result_files", nargs="*", type=Path, help="Path(s) to diff result JSON files.")
    parser.add_argument(
        "--sync-github",
        action="store_true",
        help="Reconcile manifests/diffs/ against live GitHub Release diff assets.",
    )
    parser.add_argument("--repo", help="GitHub repository override (owner/repo).")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)
    parser.add_argument("--manifests-dir", type=Path, default=DEFAULT_MANIFESTS_DIR)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json", action="store_true", dest="json_output")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logger = configure_logging(args.verbose, name="apply_diff_results")
    config = load_config(args.config)

    manifests = load_all_manifests(config, args.manifests_dir)
    diff_manifests = load_all_diff_manifests(config, args.manifests_dir)
    canonical_by_region = {
        region: canonical_adjacent_map(m.get("builds", []))
        for region, m in manifests.items()
    }

    touched_regions: set[str] = set()
    applied: list[dict[str, Any]] = []

    for res_path in args.result_files:
        if not res_path.is_file():
            logger.error("Diff result file not found: %s", res_path)
            return 1
        data = json.loads(res_path.read_text(encoding="utf-8"))
        from_ver = data.get("from_version")
        to_ver = data.get("to_version")
        region = data.get("region") or config.region_by_version(str(to_ver or ""))
        if not region or region not in diff_manifests:
            logger.error("Diff result %s has unknown region '%s'", res_path, region)
            return 1
        if not from_ver or not to_ver:
            logger.error("Diff result %s missing from_version or to_version", res_path)
            return 1

        entry = {
            "from_version": from_ver,
            "to_version": to_ver,
            "from_build_date": data.get("from_build_date", ""),
            "to_build_date": data.get("to_build_date", ""),
            "release_tag": data.get("release_tag") or to_ver,
            "md_asset": data["md_asset"],
            "json_asset": data["json_asset"],
            "md_sha256": data["md_sha256"],
            "json_sha256": data["json_sha256"],
            "generated_at": data["generated_at"],
            "highlights": {k: data["highlights"][k] for k in HIGHLIGHT_KEYS},
        }
        canonical_prev = canonical_by_region[region].get(to_ver)
        upsert_diff(diff_manifests[region], entry, canonical_prev_for_to=canonical_prev)
        touched_regions.add(region)
        applied.append({"region": region, "from_version": from_ver, "to_version": to_ver})
        logger.info("Applied diff result (%s): %s -> %s", region, from_ver, to_ver)

    synced: list[dict[str, Any]] = []
    if args.sync_github:
        repo = config.repository(args.repo)
        gh = GitHubClient(repo)
        try:
            releases = gh.list_releases()
        except GitHubAPIError as exc:
            logger.warning("Could not query GitHub releases for diff sync (%s)", exc)
            releases = []

        by_tag = {
            r["tag_name"]: r
            for r in releases
            if not r.get("draft", False) and r.get("tag_name")
        }

        with tempfile.TemporaryDirectory(prefix="degas_sync_diff_") as tmp:
            tmp_dir = Path(tmp)
            for region, m in manifests.items():
                released_asc = sorted(
                    [
                        b
                        for b in m.get("builds", [])
                        if b.get("status") == "released" and b.get("release_tag")
                    ],
                    key=lambda item: version_sort_key(item.get("version", ""), item.get("build_date", "")),
                )
                existing_pairs = {
                    (d.get("from_version"), d.get("to_version"))
                    for d in diff_manifests[region].get("diffs", [])
                }

                for idx in range(len(released_asc) - 1):
                    frm = released_asc[idx]
                    to = released_asc[idx + 1]
                    from_ver = frm["version"]
                    to_ver = to["version"]
                    if (from_ver, to_ver) in existing_pairs:
                        continue
                    rel = by_tag.get(to.get("release_tag") or to_ver)
                    if not rel:
                        continue
                    assets = {a["name"]: a for a in rel.get("assets", [])}
                    md_name, json_name = diff_asset_names(from_ver, to_ver)
                    if md_name not in assets or json_name not in assets:
                        continue

                    md_local = tmp_dir / md_name
                    json_local = tmp_dir / json_name
                    download_file_urllib(
                        assets[md_name]["browser_download_url"],
                        md_local,
                        expected_size=assets[md_name].get("size"),
                    )
                    download_file_urllib(
                        assets[json_name]["browser_download_url"],
                        json_local,
                        expected_size=assets[json_name].get("size"),
                    )
                    report = json.loads(json_local.read_text(encoding="utf-8"))
                    hi = report.get("highlights", {})
                    if not all(k in hi for k in HIGHLIGHT_KEYS):
                        logger.warning("Skipping incomplete remote diff JSON %s", json_name)
                        continue

                    entry = {
                        "from_version": from_ver,
                        "to_version": to_ver,
                        "from_build_date": frm.get("build_date", ""),
                        "to_build_date": to.get("build_date", ""),
                        "release_tag": to.get("release_tag") or to_ver,
                        "md_asset": md_name,
                        "json_asset": json_name,
                        "md_sha256": _sha256_file(md_local),
                        "json_sha256": _sha256_file(json_local),
                        "generated_at": _normalize_iso_utc(assets[json_name].get("updated_at")),
                        "highlights": {k: hi[k] for k in HIGHLIGHT_KEYS},
                    }
                    upsert_diff(
                        diff_manifests[region],
                        entry,
                        canonical_prev_for_to=canonical_by_region[region].get(to_ver),
                    )
                    touched_regions.add(region)
                    synced.append({"region": region, "from_version": from_ver, "to_version": to_ver})
                    logger.info("Synced live diff (%s): %s -> %s", region, from_ver, to_ver)

    for region in config.regions:
        pruned = prune_non_adjacent_diffs(diff_manifests[region], manifests[region].get("builds", []))
        if pruned:
            touched_regions.add(region)

    if not args.dry_run:
        for region in sorted(touched_regions):
            save_diff_manifest(diff_manifests[region], args.manifests_dir, subdir=config.diff.diffs_subdir)

    if args.json_output:
        print(
            json.dumps(
                {
                    "applied_count": len(applied),
                    "synced_count": len(synced),
                    "applied": applied,
                    "synced": synced,
                },
                indent=2,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
