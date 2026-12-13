#!/usr/bin/env python3
"""Plan sequential oldest-to-newest firmware diff pairs independently per region."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.diff_firmware import diff_asset_names  # noqa: E402
from scripts.lib import DEFAULT_CONFIG_PATH, DEFAULT_MANIFESTS_DIR  # noqa: E402
from scripts.lib.config import DeviceConfig, load_config  # noqa: E402
from scripts.lib.diff_manifest import load_all_diff_manifests  # noqa: E402
from scripts.lib.github_api import GitHubAPIError, GitHubClient  # noqa: E402
from scripts.lib.log import configure_logging, write_github_output  # noqa: E402
from scripts.lib.manifest import load_all_manifests  # noqa: E402
from scripts.lib.parser import version_sort_key  # noqa: E402


def plan_diff_queue(
    config: DeviceConfig,
    manifests: dict[str, dict[str, Any]],
    diff_manifests: dict[str, dict[str, Any]],
    *,
    release_assets: dict[str, set[str]] | None = None,
    regions: list[str] | None = None,
    max_per_region: int = 0,
    max_total: int = 0,
    only_existing_snapshots: bool = False,
    force: bool = False,
) -> list[dict[str, Any]]:
    """Compute undiffed consecutive released pairs ordered oldest-to-newest per region."""
    target_regions = regions or list(config.regions.keys())
    snap_asset = config.diff.snapshot_asset_name
    planned: list[dict[str, Any]] = []

    for region in target_regions:
        released = [
            b
            for b in manifests.get(region, {}).get("builds", [])
            if b.get("status") == "released" and b.get("release_tag")
        ]
        # Walk strictly oldest -> newest per region.
        builds_asc = sorted(
            released,
            key=lambda item: version_sort_key(item.get("version", ""), item.get("build_date", "")),
        )
        recorded_pairs = {
            (d.get("from_version"), d.get("to_version"))
            for d in diff_manifests.get(region, {}).get("diffs", [])
        }

        region_jobs: list[dict[str, Any]] = []
        for idx in range(len(builds_asc) - 1):
            frm = builds_asc[idx]
            to = builds_asc[idx + 1]
            from_ver = frm["version"]
            to_ver = to["version"]
            md_name, json_name = diff_asset_names(from_ver, to_ver)

            if not force:
                in_manifest = (from_ver, to_ver) in recorded_pairs
                in_release = False
                if release_assets is not None:
                    to_assets = release_assets.get(to.get("release_tag") or to_ver, set())
                    in_release = md_name in to_assets and json_name in to_assets
                if in_manifest and (release_assets is None or in_release):
                    continue

            has_from_snap = False
            has_to_snap = False
            if release_assets is not None:
                has_from_snap = snap_asset in release_assets.get(frm.get("release_tag") or from_ver, set())
                has_to_snap = snap_asset in release_assets.get(to.get("release_tag") or to_ver, set())
                if only_existing_snapshots and not (has_from_snap and has_to_snap):
                    continue

            region_jobs.append(
                {
                    "region": region,
                    "from_version": from_ver,
                    "to_version": to_ver,
                    "from_build_date": frm.get("build_date", ""),
                    "to_build_date": to.get("build_date", ""),
                    "sequence_index": idx + 1,
                    "total_pairs_in_region": len(builds_asc) - 1,
                    "has_from_snapshot": has_from_snap,
                    "has_to_snapshot": has_to_snap,
                }
            )
            if max_per_region > 0 and len(region_jobs) >= max_per_region:
                break

        planned.extend(region_jobs)
        if max_total > 0 and len(planned) >= max_total:
            return planned[:max_total]

    return planned


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Plan sequential oldest-to-newest firmware diff pairs per region."
    )
    parser.add_argument("--region", action="append", dest="regions", help="Filter by region key.")
    parser.add_argument(
        "--max-per-region",
        type=int,
        default=0,
        help="Max oldest undiffed pairs per region (0 = unlimited).",
    )
    parser.add_argument(
        "--max",
        type=int,
        default=0,
        dest="max_total",
        help="Max total pairs across all regions (0 = unlimited).",
    )
    parser.add_argument(
        "--mode",
        choices=("pair-list", "region-matrix"),
        default="pair-list",
        help="GitHub Actions matrix mode (`region-matrix` groups pairs per region).",
    )
    parser.add_argument(
        "--only-existing-snapshots",
        action="store_true",
        help="Only plan pairs where both releases already have snapshot.json.gz.",
    )
    parser.add_argument("--force", action="store_true", help="Include already-diffed pairs.")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Do not query GitHub Releases API; rely solely on manifests/diffs/.",
    )
    parser.add_argument("--repo", help="GitHub repository override (owner/repo).")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)
    parser.add_argument("--manifests-dir", type=Path, default=DEFAULT_MANIFESTS_DIR)
    parser.add_argument("--json", action="store_true", dest="json_output")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logger = configure_logging(args.verbose, name="plan_diffs")
    config = load_config(args.config)

    if args.regions and "all" not in args.regions:
        unknown = [r for r in args.regions if r not in config.regions]
        if unknown:
            logger.error("Unknown region(s): %s", ", ".join(unknown))
            return 1
        selected_regions = args.regions
    else:
        selected_regions = list(config.regions.keys())

    release_assets: dict[str, set[str]] | None = None
    if not args.offline:
        repo = config.repository(args.repo)
        gh = GitHubClient(repo)
        try:
            releases = gh.list_releases()
            release_assets = {
                r["tag_name"]: {a["name"] for a in r.get("assets", []) if a.get("name")}
                for r in releases
                if not r.get("draft", False) and r.get("tag_name")
            }
            logger.info("Fetched asset index for %d release(s) from %s", len(release_assets), repo)
        except GitHubAPIError as exc:
            logger.warning("Could not query GitHub releases (%s); falling back to manifest state", exc)

    manifests = load_all_manifests(config, args.manifests_dir)
    diff_manifests = load_all_diff_manifests(config, args.manifests_dir)

    planned = plan_diff_queue(
        config,
        manifests,
        diff_manifests,
        release_assets=release_assets,
        regions=selected_regions,
        max_per_region=args.max_per_region,
        max_total=args.max_total,
        only_existing_snapshots=args.only_existing_snapshots,
        force=args.force,
    )

    if args.mode == "region-matrix":
        by_reg: dict[str, int] = {}
        for item in planned:
            by_reg[item["region"]] = by_reg.get(item["region"], 0) + 1
        matrix = {
            "include": [
                {"region": r, "pair_count": by_reg[r]}
                for r in selected_regions
                if r in by_reg
            ]
        }
    else:
        matrix = {
            "include": [
                {
                    "region": item["region"],
                    "from_version": item["from_version"],
                    "to_version": item["to_version"],
                }
                for item in planned
            ]
        }

    write_github_output(
        {
            "matrix": json.dumps(matrix, separators=(",", ":")),
            "has_jobs": "true" if matrix["include"] else "false",
            "count": str(len(planned)),
        }
    )

    if args.json_output:
        print(json.dumps({"count": len(planned), "matrix": matrix, "pairs": planned}, indent=2))
    else:
        if not planned:
            logger.info("No pending firmware diffs planned")
        else:
            logger.info("Planned %d firmware diff pair(s):", len(planned))
            for idx, item in enumerate(planned, 1):
                logger.info(
                    "  %2d. [%s %d/%d] %s -> %s (%s -> %s)",
                    idx,
                    item["region"],
                    item["sequence_index"],
                    item["total_pairs_in_region"],
                    item["from_version"],
                    item["to_version"],
                    item["from_build_date"],
                    item["to_build_date"],
                )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
