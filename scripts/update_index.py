#!/usr/bin/env python3
"""Regenerate the ordered README.md firmware tables and machine-readable index.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.lib import DEFAULT_CONFIG_PATH, DEFAULT_MANIFESTS_DIR, REPO_ROOT  # noqa: E402
from scripts.lib.config import DeviceConfig, load_config  # noqa: E402
from scripts.lib.diff_manifest import load_all_diff_manifests, sort_diffs  # noqa: E402
from scripts.lib.log import configure_logging  # noqa: E402
from scripts.lib.manifest import load_all_manifests, sort_builds  # noqa: E402

LATEST_START = "<!-- BEGIN GENERATED: latest -->"
LATEST_END = "<!-- END GENERATED: latest -->"
ARCHIVE_START = "<!-- BEGIN GENERATED: archive -->"
ARCHIVE_END = "<!-- END GENERATED: archive -->"
DIFFS_START = "<!-- BEGIN GENERATED: diffs -->"
DIFFS_END = "<!-- END GENERATED: diffs -->"


def _format_gib(size_bytes: int | None) -> str:
    if not size_bytes:
        return "-"
    return f"{size_bytes / (1024 ** 3):.2f} GiB"


def _release_links(repo: str, tag: str, direct_assets: tuple[str, ...]) -> list[str]:
    base = f"https://github.com/{repo}/releases"
    parts = [f"[Release]({base}/tag/{tag})"]
    for asset in direct_assets:
        parts.append(f"[{asset}]({base}/download/{tag}/{asset})")
    return parts


def _build_access_cell(
    build: dict[str, Any],
    config: DeviceConfig,
    repo: str,
) -> str:
    status = build.get("status")
    if status == "released" and build.get("release_tag"):
        return " \u00b7 ".join(_release_links(repo, build["release_tag"], config.direct_assets))
    if status == "unavailable":
        return "Unavailable"
    primary_url = config.mirror_urls(build["version"], build["filename"])[0]
    return f"Queued \u00b7 [Official .tgz]({primary_url})"


def _format_diff_highlights(hi: dict[str, Any]) -> str:
    parts: list[str] = []
    if hi.get("arb_changed"):
        parts.append(f"ARB {hi.get('arb_status', 'changed')}")
    else:
        parts.append("ARB same")
    if hi.get("kernel_changed"):
        parts.append("kernel")
    if hi.get("dtb_changed") or hi.get("dtbo_changed"):
        parts.append("dtb/dtbo")
    if hi.get("modem_changed"):
        parts.append("modem")
    parts.append(f"{hi.get('images_changed', 0)} imgs")
    if hi.get("super_resized"):
        parts.append(f"{hi['super_resized']} resized")
    if hi.get("super_added"):
        parts.append(f"+{hi['super_added']} super")
    if hi.get("super_removed"):
        parts.append(f"-{hi['super_removed']} super")
    parts.append(f"{hi.get('props_changed', 0)} props")
    parts.append(f"{hi.get('apks_updated', 0)} APKs")
    return " \u00b7 ".join(parts)


def render_latest_table(
    config: DeviceConfig,
    manifests: dict[str, dict[str, Any]],
    repo: str,
    diff_manifests: dict[str, dict[str, Any]] | None = None,
) -> str:
    """Render the always-visible Latest Firmware summary table across all regions."""
    lines = [
        "| Region | Latest Version | HyperOS | Android | Build Date | Size | Direct Access |",
        "|---|---|---:|---:|:---:|---:|---|",
    ]
    for region_key, region_cfg in config.regions.items():
        builds = sort_builds(list(manifests.get(region_key, {}).get("builds", [])))
        if not builds:
            lines.append(f"| {region_cfg.name} | - | - | - | - | - | No builds tracked |")
            continue

        newest = builds[0]
        released_builds = [b for b in builds if b.get("status") == "released" and b.get("release_tag")]
        newest_released = released_builds[0] if released_builds else None

        region_diffs = sort_diffs(list((diff_manifests or {}).get(region_key, {}).get("diffs", [])))
        diff_by_to = {d["to_version"]: d for d in region_diffs}

        access = _build_access_cell(newest, config, repo)
        if newest.get("status") == "released" and newest["version"] in diff_by_to:
            d = diff_by_to[newest["version"]]
            diff_url = config.diff_md_url(repo, region_key, d["release_tag"], d["md_asset"])
            access = f"{access} \u00b7 [Diff]({diff_url})"
        elif newest.get("status") != "released" and newest_released:
            rel_links = _release_links(repo, newest_released["release_tag"], config.direct_assets)
            if newest_released["version"] in diff_by_to:
                d = diff_by_to[newest_released["version"]]
                rel_links.append(
                    f"[Diff]({config.diff_md_url(repo, region_key, d['release_tag'], d['md_asset'])})"
                )
            latest_rel_links = " \u00b7 ".join(rel_links)
            access = f"{access} (latest dump `{newest_released['version']}`: {latest_rel_links})"

        lines.append(
            f"| {region_cfg.name} | `{newest['version']}` | {newest['hyperos']} | "
            f"{newest['android']} | {newest['build_date']} | "
            f"{_format_gib(newest.get('size_bytes'))} | {access} |"
        )
    return "\n".join(lines)


def render_archive_sections(
    config: DeviceConfig,
    manifests: dict[str, dict[str, Any]],
    repo: str,
    diff_manifests: dict[str, dict[str, Any]] | None = None,
) -> str:
    """Render per-region collapsible build archives ordered strictly latest-to-oldest."""
    blocks: list[str] = []
    for region_key, region_cfg in config.regions.items():
        builds = sort_builds(list(manifests.get(region_key, {}).get("builds", [])))
        if not builds:
            continue

        region_diffs = sort_diffs(list((diff_manifests or {}).get(region_key, {}).get("diffs", [])))
        diff_by_to = {d["to_version"]: d for d in region_diffs}

        released_count = sum(1 for b in builds if b.get("status") == "released")
        latest = builds[0]
        summary_meta = f"{len(builds)} builds"
        if released_count:
            summary_meta = f"{released_count}/{len(builds)} dumped"

        blocks.append("<details>")
        blocks.append(
            f"<summary><strong>{region_cfg.name}</strong> ({region_cfg.code}) - "
            f"{summary_meta}, latest: <code>{latest['version']}</code> ({latest['build_date']})</summary>"
        )
        blocks.append("")
        blocks.append("| Version | HyperOS | Android | Build Date | Size | MD5 | Downloads |")
        blocks.append("|---|---:|---:|:---:|---:|---|---|")

        for build in builds:
            md5_val = build.get("md5")
            md5_display = f"`{md5_val}`" if md5_val else f"`{build['md5_prefix']}...`"
            access = _build_access_cell(build, config, repo)
            if build.get("status") == "released" and build["version"] in diff_by_to:
                d = diff_by_to[build["version"]]
                diff_url = config.diff_md_url(repo, region_key, d["release_tag"], d["md_asset"])
                access = f"{access} \u00b7 [Diff]({diff_url})"
            blocks.append(
                f"| `{build['version']}` | {build['hyperos']} | {build['android']} | "
                f"{build['build_date']} | {_format_gib(build.get('size_bytes'))} | "
                f"{md5_display} | {access} |"
            )

        blocks.append("")
        blocks.append("</details>")
        blocks.append("")
    return "\n".join(blocks).rstrip()


def render_diffs_sections(
    config: DeviceConfig,
    manifests: dict[str, dict[str, Any]],
    diff_manifests: dict[str, dict[str, Any]],
    repo: str,
) -> str:
    """Render per-region collapsible diff tables ordered strictly latest-to-oldest."""
    blocks: list[str] = []
    base = f"https://github.com/{repo}/releases"

    for region_key, region_cfg in config.regions.items():
        builds = manifests.get(region_key, {}).get("builds", [])
        released_count = sum(1 for b in builds if b.get("status") == "released" and b.get("release_tag"))
        expected_pairs = max(0, released_count - 1)
        diffs = sort_diffs(list(diff_manifests.get(region_key, {}).get("diffs", [])))
        if not builds and not diffs:
            continue

        if diffs:
            latest = diffs[0]
            latest_meta = (
                f"latest: <code>{latest['from_version']}</code> -> <code>{latest['to_version']}</code>"
            )
        else:
            latest_meta = "no diffs generated yet"

        blocks.append("<details>")
        blocks.append(
            f"<summary><strong>{region_cfg.name}</strong> ({region_cfg.code}) - "
            f"{len(diffs)}/{expected_pairs} diffs, {latest_meta}</summary>"
        )
        blocks.append("")

        if not diffs:
            blocks.append("No sequential firmware diffs have been generated for this region yet.")
        else:
            blocks.append(
                "| Transition (From -> To) | HyperOS | Android | Security Patch | Highlights | Reports |"
            )
            blocks.append("|---|---|---:|:---:|---|---|")
            for entry in diffs:
                hi = entry.get("highlights", {})
                hos_f = hi.get("hyperos_from") or "-"
                hos_t = hi.get("hyperos_to") or "-"
                hos_col = hos_t if hos_f == hos_t else f"{hos_f} -> {hos_t}"

                and_f = hi.get("android_from") or "-"
                and_t = hi.get("android_to") or "-"
                and_col = and_t if and_f == and_t else f"{and_f} -> {and_t}"

                sp_f = hi.get("security_patch_from") or "-"
                sp_t = hi.get("security_patch_to") or "-"
                sp_col = sp_t if sp_f == sp_t else f"{sp_f} -> {sp_t}"

                tag = entry["release_tag"]
                md_url = config.diff_md_url(repo, region_key, tag, entry["md_asset"])
                reports = " \u00b7 ".join(
                    [
                        f"[Summary]({base}/tag/{tag})",
                        f"[diff.md]({md_url})",
                        f"[diff.json]({base}/download/{tag}/{entry['json_asset']})",
                    ]
                )
                blocks.append(
                    f"| `{entry['from_version']}` -> `{entry['to_version']}` | {hos_col} | {and_col} | "
                    f"{sp_col} | {_format_diff_highlights(hi)} | {reports} |"
                )

        blocks.append("")
        blocks.append("</details>")
        blocks.append("")
    return "\n".join(blocks).rstrip()


def replace_marker_block(text: str, start_marker: str, end_marker: str, body: str) -> str:
    """Replace content strictly between `start_marker` and `end_marker`."""
    pattern = re.compile(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        flags=re.DOTALL,
    )
    if not pattern.search(text):
        raise ValueError(f"Missing marker block {start_marker} ... {end_marker}")
    replacement = f"{start_marker}\n{body}\n{end_marker}"
    return pattern.sub(lambda _: replacement, text, count=1)


def build_index_json(
    config: DeviceConfig,
    manifests: dict[str, dict[str, Any]],
    repo: str,
    diff_manifests: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Construct the deterministic machine-readable `index.json` payload."""
    regions_out: dict[str, Any] = {}
    total_builds = 0
    total_released = 0
    total_diffs = 0
    base_releases = f"https://github.com/{repo}/releases"

    for region_key, region_cfg in config.regions.items():
        builds = sort_builds(list(manifests.get(region_key, {}).get("builds", [])))
        raw_diffs = sort_diffs(list((diff_manifests or {}).get(region_key, {}).get("diffs", [])))
        total_diffs += len(raw_diffs)

        diff_entries: list[dict[str, Any]] = []
        diff_by_to: dict[str, dict[str, Any]] = {}
        for d in raw_diffs:
            tag = d["release_tag"]
            md_dl_url = f"{base_releases}/download/{tag}/{d['md_asset']}"
            enriched_diff = {
                **d,
                "summary_url": f"{base_releases}/tag/{tag}",
                "md_url": config.diff_md_url(repo, region_key, tag, d["md_asset"]),
                "md_download_url": md_dl_url,
                "json_url": f"{base_releases}/download/{tag}/{d['json_asset']}",
            }
            diff_entries.append(enriched_diff)
            if d["to_version"] not in diff_by_to:
                diff_by_to[d["to_version"]] = {
                    "from_version": d["from_version"],
                    "summary_url": enriched_diff["summary_url"],
                    "md_url": enriched_diff["md_url"],
                    "md_download_url": md_dl_url,
                    "json_url": enriched_diff["json_url"],
                    "highlights": d["highlights"],
                }

        entries: list[dict[str, Any]] = []
        latest_released_ver: str | None = None

        for build in builds:
            total_builds += 1
            tag = build.get("release_tag")
            is_released = build.get("status") == "released" and bool(tag)
            if is_released:
                total_released += 1
                if latest_released_ver is None:
                    latest_released_ver = build["version"]
                release_url = f"{base_releases}/tag/{tag}"
                direct_urls = {
                    asset: f"{base_releases}/download/{tag}/{asset}"
                    for asset in config.direct_assets
                }
            else:
                release_url = None
                direct_urls = {}

            entries.append(
                {
                    **build,
                    "release_url": release_url,
                    "direct_urls": direct_urls,
                    "mirror_urls": config.mirror_urls(build["version"], build["filename"]),
                    "diff": diff_by_to.get(build["version"]),
                }
            )

        released_cnt = sum(1 for e in entries if e["status"] == "released")
        regions_out[region_key] = {
            "name": region_cfg.name,
            "code": region_cfg.code,
            "build_count": len(entries),
            "released_count": released_cnt,
            "diff_count": len(diff_entries),
            "expected_diff_count": max(0, released_cnt - 1),
            "latest_version": entries[0]["version"] if entries else None,
            "latest_released_version": latest_released_ver,
            "latest_diff": diff_entries[0] if diff_entries else None,
            "builds": entries,
            "diffs": diff_entries,
        }

    return {
        "schema_version": 2,
        "repository": repo,
        "device": {
            "codename": config.codename,
            "name": config.name,
            "soc": config.soc,
        },
        "summary": {
            "total_builds": total_builds,
            "released_builds": total_released,
            "total_diffs": total_diffs,
        },
        "regions": regions_out,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Update README.md firmware tables (latest-to-oldest) and index.json."
    )
    parser.add_argument("--readme", type=Path, default=REPO_ROOT / "README.md")
    parser.add_argument("--index-json", type=Path, default=REPO_ROOT / "index.json")
    parser.add_argument("--repo", help="GitHub repository override (owner/repo).")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG_PATH)
    parser.add_argument("--manifests-dir", type=Path, default=DEFAULT_MANIFESTS_DIR)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify README.md and index.json are up to date without modifying them (exits 1 on drift).",
    )
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logger = configure_logging(args.verbose, name="update_index")
    config = load_config(args.config)
    repo = config.repository(args.repo)
    manifests = load_all_manifests(config, args.manifests_dir)
    diff_manifests = load_all_diff_manifests(config, args.manifests_dir)

    if not args.readme.is_file():
        logger.error("README file not found: %s", args.readme)
        return 1

    current_readme = args.readme.read_text(encoding="utf-8")
    latest_md = render_latest_table(config, manifests, repo, diff_manifests=diff_manifests)
    archive_md = render_archive_sections(config, manifests, repo, diff_manifests=diff_manifests)

    updated_readme = replace_marker_block(current_readme, LATEST_START, LATEST_END, latest_md)
    updated_readme = replace_marker_block(updated_readme, ARCHIVE_START, ARCHIVE_END, archive_md)
    if DIFFS_START in updated_readme and DIFFS_END in updated_readme:
        diffs_md = render_diffs_sections(config, manifests, diff_manifests, repo)
        updated_readme = replace_marker_block(updated_readme, DIFFS_START, DIFFS_END, diffs_md)

    index_payload = build_index_json(config, manifests, repo, diff_manifests=diff_manifests)
    updated_index_json = json.dumps(index_payload, indent=2) + "\n"
    current_index_json = (
        args.index_json.read_text(encoding="utf-8") if args.index_json.is_file() else ""
    )

    readme_changed = updated_readme != current_readme
    index_changed = updated_index_json != current_index_json

    if args.check:
        if readme_changed or index_changed:
            if readme_changed:
                logger.error("%s is out of date with manifests", args.readme)
            if index_changed:
                logger.error("%s is out of date with manifests", args.index_json)
            logger.error("Run 'python3 scripts/update_index.py' to regenerate.")
            return 1
        logger.info("README.md and index.json are up to date")
        return 0

    if not args.dry_run:
        if readme_changed:
            args.readme.write_text(updated_readme, encoding="utf-8")
            logger.info("Updated %s", args.readme)
        else:
            logger.info("No changes to %s", args.readme)

        if index_changed:
            args.index_json.write_text(updated_index_json, encoding="utf-8")
            logger.info("Updated %s", args.index_json)
        else:
            logger.info("No changes to %s", args.index_json)
    else:
        logger.info(
            "Dry run complete (readme_changed=%s, index_changed=%s)",
            readme_changed,
            index_changed,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
