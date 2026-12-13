"""Tests for sequential oldest-to-newest per-region diff planning and mid-history pruning."""

from __future__ import annotations

from scripts import plan_diffs
from scripts.lib.config import load_config
from scripts.lib.diff_manifest import (
    HIGHLIGHT_KEYS,
    empty_diff_manifest,
    prune_non_adjacent_diffs,
    upsert_diff,
)
from scripts.lib.manifest import build_entry_from_parsed, empty_manifest
from scripts.lib.parser import parse_fastboot_filename


def _rel(config, fname: str, released_at: str) -> dict:
    parsed = parse_fastboot_filename(fname, config)
    return build_entry_from_parsed(
        parsed,
        status="released",
        release_tag=parsed.version,
        released_at=released_at,
        md5=parsed.md5_prefix + "0" * 22,
        size_bytes=7_000_000_000,
    )


def _dummy_highlights() -> dict:
    out = {}
    for k in HIGHLIGHT_KEYS:
        if k == "arb_status":
            out[k] = "unchanged"
        elif k in ("arb_changed", "kernel_changed", "dtb_changed", "dtbo_changed", "modem_changed"):
            out[k] = False
        elif k.endswith(("_from", "_to")):
            out[k] = None
        else:
            out[k] = 0
    return out


def test_plan_diff_queue_oldest_to_newest_and_mid_history_insertion() -> None:
    config = load_config()
    manifests = {r: empty_manifest(r) for r in config.regions}
    diff_manifests = {r: empty_diff_manifest(r) for r in config.regions}

    # Global DC: 3 released builds + 1 pending build (ignored).
    v1 = _rel(
        config,
        "degas_dc_global_images_OS1.0.6.0.UNEMIDC_20241115.0000.00_14.0_global_dc_77cb79d38d.tgz",
        "2026-01-01T00:00:00Z",
    )
    v2 = _rel(
        config,
        "degas_dc_global_images_OS2.0.5.0.VNEMIDC_20250109.0000.00_15.0_global_dc_25289577d7.tgz",
        "2026-01-02T00:00:00Z",
    )
    v3 = _rel(
        config,
        "degas_dc_global_images_OS3.0.6.0.WNEMIDC_20260321.0000.00_16.0_global_dc_6141a76109.tgz",
        "2026-01-03T00:00:00Z",
    )
    v4_pending = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS3.0.304.0.WNEMIDC_20261020.0000.00_16.0_global_dc_339bf3af5f.tgz",
            config,
        ),
        status="pending",
    )
    manifests["global_dc"]["builds"] = [v4_pending, v3, v2, v1]

    planned = plan_diffs.plan_diff_queue(config, manifests, diff_manifests, regions=["global_dc"])
    assert [(p["from_version"], p["to_version"]) for p in planned] == [
        ("OS1.0.6.0.UNEMIDC", "OS2.0.5.0.VNEMIDC"),
        ("OS2.0.5.0.VNEMIDC", "OS3.0.6.0.WNEMIDC"),
    ]

    # Mark both pairs recorded.
    for p in planned:
        upsert_diff(
            diff_manifests["global_dc"],
            {
                "from_version": p["from_version"],
                "to_version": p["to_version"],
                "from_build_date": p["from_build_date"],
                "to_build_date": p["to_build_date"],
                "release_tag": p["to_version"],
                "md_asset": f"diff-{p['from_version']}-to-{p['to_version']}.md",
                "json_asset": f"diff-{p['from_version']}-to-{p['to_version']}.json",
                "md_sha256": "a" * 64,
                "json_sha256": "b" * 64,
                "generated_at": "2026-01-04T00:00:00Z",
                "highlights": _dummy_highlights(),
            },
        )
    assert plan_diffs.plan_diff_queue(config, manifests, diff_manifests, regions=["global_dc"]) == []

    # Mid-history insertion: OS2.0.8.0.VNEMIDC released between OS2.0.5.0 and OS3.0.6.0.
    v_mid = _rel(
        config,
        "degas_dc_global_images_OS2.0.8.0.VNEMIDC_20250428.0000.00_15.0_global_dc_ff7a928061.tgz",
        "2026-01-05T00:00:00Z",
    )
    manifests["global_dc"]["builds"].append(v_mid)

    planned_mid = plan_diffs.plan_diff_queue(config, manifests, diff_manifests, regions=["global_dc"])
    assert [(p["from_version"], p["to_version"]) for p in planned_mid] == [
        ("OS2.0.5.0.VNEMIDC", "OS2.0.8.0.VNEMIDC"),
        ("OS2.0.8.0.VNEMIDC", "OS3.0.6.0.WNEMIDC"),
    ]

    # Before (v_mid -> v3) lands, pruning must keep (v2 -> v3) so no gap appears.
    assert prune_non_adjacent_diffs(diff_manifests["global_dc"], manifests["global_dc"]["builds"]) == 0
    assert len(diff_manifests["global_dc"]["diffs"]) == 2

    # Once (v_mid -> v3) lands, superseded (v2 -> v3) is pruned cleanly.
    upsert_diff(
        diff_manifests["global_dc"],
        {
            "from_version": v_mid["version"],
            "to_version": v3["version"],
            "from_build_date": v_mid["build_date"],
            "to_build_date": v3["build_date"],
            "release_tag": v3["version"],
            "md_asset": f"diff-{v_mid['version']}-to-{v3['version']}.md",
            "json_asset": f"diff-{v_mid['version']}-to-{v3['version']}.json",
            "md_sha256": "c" * 64,
            "json_sha256": "d" * 64,
            "generated_at": "2026-01-06T00:00:00Z",
            "highlights": _dummy_highlights(),
        },
        canonical_prev_for_to=v_mid["version"],
    )
    assert [(d["from_version"], d["to_version"]) for d in diff_manifests["global_dc"]["diffs"]] == [
        ("OS2.0.8.0.VNEMIDC", "OS3.0.6.0.WNEMIDC"),
        ("OS1.0.6.0.UNEMIDC", "OS2.0.5.0.VNEMIDC"),
    ]


def test_plan_diff_queue_only_existing_snapshots_filter() -> None:
    config = load_config()
    manifests = {r: empty_manifest(r) for r in config.regions}
    diff_manifests = {r: empty_diff_manifest(r) for r in config.regions}

    v1 = _rel(
        config,
        "degas_dc_global_images_OS1.0.6.0.UNEMIDC_20241115.0000.00_14.0_global_dc_77cb79d38d.tgz",
        "2026-01-01T00:00:00Z",
    )
    v2 = _rel(
        config,
        "degas_dc_global_images_OS2.0.5.0.VNEMIDC_20250109.0000.00_15.0_global_dc_25289577d7.tgz",
        "2026-01-02T00:00:00Z",
    )
    v3 = _rel(
        config,
        "degas_dc_global_images_OS3.0.6.0.WNEMIDC_20260321.0000.00_16.0_global_dc_6141a76109.tgz",
        "2026-01-03T00:00:00Z",
    )
    manifests["global_dc"]["builds"] = [v3, v2, v1]

    assets = {
        v1["version"]: {"boot.img"},
        v2["version"]: {"snapshot.json.gz"},
        v3["version"]: {"snapshot.json.gz"},
    }
    planned = plan_diffs.plan_diff_queue(
        config,
        manifests,
        diff_manifests,
        release_assets=assets,
        regions=["global_dc"],
        only_existing_snapshots=True,
    )
    assert [(p["from_version"], p["to_version"]) for p in planned] == [
        ("OS2.0.5.0.VNEMIDC", "OS3.0.6.0.WNEMIDC")
    ]
