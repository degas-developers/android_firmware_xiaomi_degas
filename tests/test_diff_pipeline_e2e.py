"""End-to-end test for snapshot -> diff-queue -> apply-diff-results -> validate -> index."""

from __future__ import annotations

import importlib.util
import json
from importlib.machinery import SourceFileLoader
from pathlib import Path
from typing import Any

from scripts import (
    apply_diff_results,
    diff_firmware,
    publish_release,
    snapshot_firmware,
    update_index,
    validate_manifests,
)
from scripts.lib import REPO_ROOT
from scripts.lib.config import load_config
from scripts.lib.diff_manifest import empty_diff_manifest, load_diff_manifest, save_diff_manifest
from scripts.lib.manifest import build_entry_from_parsed, empty_manifest, save_manifest
from scripts.lib.parser import parse_fastboot_filename


def _load_fwdump():
    path = REPO_ROOT / "fwdump"
    loader = SourceFileLoader("fwdump_cli", str(path))
    spec = importlib.util.spec_from_loader("fwdump_cli", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


def test_end_to_end_diff_queue_and_readme_index(tmp_path: Path, monkeypatch: Any) -> None:
    config = load_config()
    manifests_dir = tmp_path / "manifests"
    manifests_dir.mkdir()
    for r in config.regions:
        save_manifest(empty_manifest(r), manifests_dir)
        save_diff_manifest(empty_diff_manifest(r), manifests_dir)

    b1 = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS1.0.6.0.UNEMIDC_20241115.0000.00_14.0_global_dc_77cb79d38d.tgz",
            config,
        ),
        status="released",
        release_tag="OS1.0.6.0.UNEMIDC",
        released_at="2026-01-01T00:00:00Z",
        md5="77cb79d38d" + "0" * 22,
        size_bytes=6_500_000_000,
    )
    b2 = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS2.0.5.0.VNEMIDC_20250109.0000.00_15.0_global_dc_25289577d7.tgz",
            config,
        ),
        status="released",
        release_tag="OS2.0.5.0.VNEMIDC",
        released_at="2026-01-02T00:00:00Z",
        md5="25289577d7" + "0" * 22,
        size_bytes=6_800_000_000,
    )
    b3 = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS3.0.6.0.WNEMIDC_20260321.0000.00_16.0_global_dc_6141a76109.tgz",
            config,
        ),
        status="released",
        release_tag="OS3.0.6.0.WNEMIDC",
        released_at="2026-01-03T00:00:00Z",
        md5="6141a76109" + "0" * 22,
        size_bytes=7_200_000_000,
    )
    m = empty_manifest("global_dc")
    m["builds"] = [b3, b2, b1]
    save_manifest(m, manifests_dir)

    # Create three local snapshot.json.gz files served by fake GitHubClient.
    snaps_dir = tmp_path / "remote_snaps"
    snaps_dir.mkdir()
    for b, patch, sec_val in (
        (b1, "2024-11-01", "a"),
        (b2, "2025-01-01", "b"),
        (b3, "2026-03-01", "c"),
    ):
        snap = {
            "schema_version": 1,
            "device": "degas",
            "version": b["version"],
            "region": "global_dc",
            "build_date": b["build_date"],
            "android": b["android"],
            "hyperos": b["hyperos"],
            "anti_version": "1",
            "misc": {},
            "fastboot_files": {"images/modem.img": {"size_bytes": 100, "sha256": sec_val * 64}},
            "fastboot_scripts": {},
            "scatter_partitions": [],
            "vbmeta": {},
            "boot": {},
            "device_tree": {},
            "super": {"partitions": {}},
            "partitions": {
                "system": {
                    "entries": {"system/build.prop": {"t": "f", "size": 50, "sha256": sec_val * 64}},
                    "texts": {},
                    "props": {"system/build.prop": {"ro.build.version.security_patch": patch}},
                    "packages": {},
                    "elf": {},
                    "kernel_modules": {},
                }
            },
        }
        snapshot_firmware.write_snapshot_gz(snap, snaps_dir / f"{b['version']}.snapshot.json.gz")

    uploaded_assets: dict[str, list[str]] = {}
    updated_bodies: dict[str, str] = {}

    class _FakeGH:
        def __init__(self, repo: str, token: str | None = None) -> None:
            self.repo = repo
            self.token = token or "fake-token"

        def list_releases(self) -> list[dict[str, Any]]:
            return [
                {
                    "id": idx,
                    "tag_name": ver,
                    "draft": False,
                    "body": updated_bodies.get(ver, "## Release"),
                    "assets": [
                        {
                            "id": idx * 10,
                            "name": "snapshot.json.gz",
                            "size": (snaps_dir / f"{ver}.snapshot.json.gz").stat().st_size,
                            "browser_download_url": f"https://example.invalid/{ver}/snapshot.json.gz",
                        }
                    ],
                }
                for idx, ver in enumerate((b1["version"], b2["version"], b3["version"]), 1)
            ]

        def get_release_by_tag(self, tag: str, include_drafts: bool = False) -> dict[str, Any] | None:
            for r in self.list_releases():
                if r["tag_name"] == tag:
                    return r
            return None

        def download_asset(self, asset: dict[str, Any], dest: Path) -> None:
            tag = asset["browser_download_url"].split("/")[-2]
            dest.write_bytes((snaps_dir / f"{tag}.snapshot.json.gz").read_bytes())

        def upload_asset(self, release: dict[str, Any], file_path: Path) -> dict[str, Any]:
            uploaded_assets.setdefault(release["tag_name"], []).append(file_path.name)
            return {"name": file_path.name, "size": file_path.stat().st_size}

        def update_release(self, release_id: int, **kwargs: Any) -> dict[str, Any]:
            tag = [b1["version"], b2["version"], b3["version"]][release_id - 1]
            if "body" in kwargs and kwargs["body"] is not None:
                updated_bodies[tag] = kwargs["body"]
            return {"id": release_id, "tag_name": tag}

    fwdump_mod = _load_fwdump()
    monkeypatch.setattr(fwdump_mod, "GitHubClient", _FakeGH)
    monkeypatch.setattr(snapshot_firmware, "GitHubClient", _FakeGH)
    monkeypatch.setattr(diff_firmware, "GitHubClient", _FakeGH)

    results_dir = tmp_path / "diff_results"
    rc = fwdump_mod.main(
        [
            "diff-queue",
            "--region",
            "global_dc",
            "--publish",
            "--manifests-dir",
            str(manifests_dir),
            "--results-dir",
            str(results_dir),
        ]
    )
    assert rc == 0
    assert "diff-OS1.0.6.0.UNEMIDC-to-OS2.0.5.0.VNEMIDC.md" in uploaded_assets["OS2.0.5.0.VNEMIDC"]
    assert "diff-OS2.0.5.0.VNEMIDC-to-OS3.0.6.0.WNEMIDC.md" in uploaded_assets["OS3.0.6.0.WNEMIDC"]
    assert "### Changes Since `OS2.0.5.0.VNEMIDC`" in updated_bodies["OS3.0.6.0.WNEMIDC"]
    assert "blob/diffs/global_dc/diff-OS2.0.5.0.VNEMIDC-to-OS3.0.6.0.WNEMIDC.md" in (
        updated_bodies["OS3.0.6.0.WNEMIDC"]
    )

    res_files = sorted(str(p) for p in results_dir.glob("*.json"))
    assert len(res_files) == 2
    assert apply_diff_results.main(["--manifests-dir", str(manifests_dir), *res_files]) == 0
    assert validate_manifests.main(["--manifests-dir", str(manifests_dir)]) == 0

    dm = load_diff_manifest("global_dc", manifests_dir)["diffs"]
    # Latest-to-oldest order in manifest.
    assert [(d["from_version"], d["to_version"]) for d in dm] == [
        ("OS2.0.5.0.VNEMIDC", "OS3.0.6.0.WNEMIDC"),
        ("OS1.0.6.0.UNEMIDC", "OS2.0.5.0.VNEMIDC"),
    ]

    readme = tmp_path / "README.md"
    readme.write_text(
        "# Test\n"
        f"{update_index.LATEST_START}\nold\n{update_index.LATEST_END}\n\n"
        f"{update_index.ARCHIVE_START}\nold\n{update_index.ARCHIVE_END}\n\n"
        f"{update_index.DIFFS_START}\nold\n{update_index.DIFFS_END}\n",
        encoding="utf-8",
    )
    index_json = tmp_path / "index.json"
    assert (
        update_index.main(
            [
                "--readme",
                str(readme),
                "--index-json",
                str(index_json),
                "--manifests-dir",
                str(manifests_dir),
            ]
        )
        == 0
    )
    assert (
        update_index.main(
            [
                "--readme",
                str(readme),
                "--index-json",
                str(index_json),
                "--manifests-dir",
                str(manifests_dir),
                "--check",
            ]
        )
        == 0
    )

    readme_text = readme.read_text(encoding="utf-8")
    latest_section = readme_text.split(update_index.LATEST_START)[1].split(update_index.LATEST_END)[0]
    archive_section = readme_text.split(update_index.ARCHIVE_START)[1].split(update_index.ARCHIVE_END)[0]
    diffs_section = readme_text.split(update_index.DIFFS_START)[1].split(update_index.DIFFS_END)[0]
    assert "blob/diffs/global_dc/diff-OS2.0.5.0.VNEMIDC-to-OS3.0.6.0.WNEMIDC.md" in latest_section
    assert "blob/diffs/global_dc/diff-OS1.0.6.0.UNEMIDC-to-OS2.0.5.0.VNEMIDC.md" in archive_section
    assert "blob/diffs/global_dc/diff-OS2.0.5.0.VNEMIDC-to-OS3.0.6.0.WNEMIDC.md" in archive_section
    assert "2/2 diffs" in diffs_section
    assert diffs_section.index("OS3.0.6.0.WNEMIDC") < diffs_section.index("OS1.0.6.0.UNEMIDC")
    assert "blob/diffs/global_dc/diff-OS2.0.5.0.VNEMIDC-to-OS3.0.6.0.WNEMIDC.md" in diffs_section

    idx_data = json.loads(index_json.read_text(encoding="utf-8"))
    assert idx_data["summary"]["total_diffs"] == 2
    assert idx_data["regions"]["global_dc"]["diff_count"] == 2
    latest_diff = idx_data["regions"]["global_dc"]["builds"][0]["diff"]
    assert latest_diff["from_version"] == "OS2.0.5.0.VNEMIDC"
    assert latest_diff["md_url"].endswith(
        "/blob/diffs/global_dc/diff-OS2.0.5.0.VNEMIDC-to-OS3.0.6.0.WNEMIDC.md"
    )
    assert "/releases/download/" in latest_diff["md_download_url"]


def test_retroactive_unsnapshotted_releases_and_new_dump_republish(
    tmp_path: Path, monkeypatch: Any
) -> None:
    config = load_config()
    manifests_dir = tmp_path / "manifests"
    manifests_dir.mkdir()
    for r in config.regions:
        save_manifest(empty_manifest(r), manifests_dir)
        save_diff_manifest(empty_diff_manifest(r), manifests_dir)

    b1 = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS1.0.6.0.UNEMIDC_20241115.0000.00_14.0_global_77cb79d38d.tgz",
            config,
        ),
        status="released",
        release_tag="OS1.0.6.0.UNEMIDC",
        released_at="2026-01-01T00:00:00Z",
        md5="77cb79d38d" + "0" * 22,
        size_bytes=6_500_000_000,
    )
    b2 = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS2.0.5.0.VNEMIDC_20250109.0000.00_15.0_global_25289577d7.tgz",
            config,
        ),
        status="released",
        release_tag="OS2.0.5.0.VNEMIDC",
        released_at="2026-01-02T00:00:00Z",
        md5="25289577d7" + "0" * 22,
        size_bytes=6_800_000_000,
    )
    b3 = build_entry_from_parsed(
        parse_fastboot_filename(
            "degas_dc_global_images_OS3.0.6.0.WNEMIDC_20260321.0000.00_16.0_global_6141a76109.tgz",
            config,
        ),
        status="pending",
    )
    m = empty_manifest("global_dc")
    m["builds"] = [b3, b2, b1]
    save_manifest(m, manifests_dir)

    # In-memory GitHub Release store starting WITHOUT snapshot.json.gz on historical b1, b2.
    next_id = [100]
    releases_by_tag: dict[str, dict[str, Any]] = {}
    asset_blobs: dict[int, bytes] = {}

    def _seed_release(tag: str, anti: str) -> None:
        rid = next_id[0]
        next_id[0] += 1
        layout_bytes = json.dumps(
            {
                "version": tag,
                "files": [
                    {"path": "anti_version.txt", "asset": "anti_version.txt", "split": False}
                ],
            }
        ).encode("utf-8")
        anti_bytes = f"{anti}\n".encode("utf-8")
        aid1, aid2 = rid * 100 + 1, rid * 100 + 2
        asset_blobs[aid1] = layout_bytes
        asset_blobs[aid2] = anti_bytes
        releases_by_tag[tag] = {
            "id": rid,
            "tag_name": tag,
            "draft": False,
            "body": "## Stock Release",
            "published_at": "2026-01-02T00:00:00Z",
            "assets": [
                {
                    "id": aid1,
                    "name": "layout.json",
                    "size": len(layout_bytes),
                    "browser_download_url": f"https://example.invalid/{aid1}/layout.json",
                },
                {
                    "id": aid2,
                    "name": "anti_version.txt",
                    "size": len(anti_bytes),
                    "browser_download_url": f"https://example.invalid/{aid2}/anti_version.txt",
                },
            ],
        }

    _seed_release(b1["version"], "1")
    _seed_release(b2["version"], "2")

    class _StatefulFakeGH:
        def __init__(self, repo: str, token: str | None = None) -> None:
            self.repo = repo
            self.token = token or "fake-token"

        def list_releases(self) -> list[dict[str, Any]]:
            return list(releases_by_tag.values())

        def get_release_by_tag(self, tag: str, include_drafts: bool = False) -> dict[str, Any] | None:
            rel = releases_by_tag.get(tag)
            if rel and (include_drafts or not rel.get("draft", False)):
                return rel
            return None

        def get_release(self, release_id: int) -> dict[str, Any]:
            for rel in releases_by_tag.values():
                if rel["id"] == release_id:
                    return rel
            raise RuntimeError(f"Missing release {release_id}")

        def create_release(self, tag: str, name: str, body: str, *, draft: bool = True) -> dict[str, Any]:
            rid = next_id[0]
            next_id[0] += 1
            rel = {
                "id": rid,
                "tag_name": tag,
                "name": name,
                "draft": draft,
                "body": body,
                "published_at": "2026-01-03T00:00:00Z",
                "upload_url": f"https://example.invalid/upload/{rid}{{?name}}",
                "assets": [],
            }
            releases_by_tag[tag] = rel
            return rel

        def update_release(self, release_id: int, **kwargs: Any) -> dict[str, Any]:
            rel = self.get_release(release_id)
            for k, v in kwargs.items():
                if v is not None:
                    rel[k] = v
            return rel

        def delete_release(self, release_id: int) -> None:
            for tag, rel in list(releases_by_tag.items()):
                if rel["id"] == release_id:
                    del releases_by_tag[tag]

        def delete_asset(self, asset_id: int) -> None:
            asset_blobs.pop(asset_id, None)
            for rel in releases_by_tag.values():
                rel["assets"] = [a for a in rel["assets"] if a["id"] != asset_id]

        def download_asset(self, asset: dict[str, Any], dest: Path, *, no_aria2: bool = False) -> None:
            aid = int(asset["browser_download_url"].split("/")[-2])
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(asset_blobs[aid])

        def upload_asset(self, release: dict[str, Any], file_path: Path) -> dict[str, Any]:
            aid = next_id[0]
            next_id[0] += 1
            data = file_path.read_bytes()
            asset_blobs[aid] = data
            rec = {
                "id": aid,
                "name": file_path.name,
                "size": len(data),
                "browser_download_url": f"https://example.invalid/{aid}/{file_path.name}",
            }
            release["assets"].append(rec)
            return rec

    fwdump_mod = _load_fwdump()
    monkeypatch.setattr(fwdump_mod, "GitHubClient", _StatefulFakeGH)
    monkeypatch.setattr(snapshot_firmware, "GitHubClient", _StatefulFakeGH)
    monkeypatch.setattr(diff_firmware, "GitHubClient", _StatefulFakeGH)
    monkeypatch.setattr(publish_release, "GitHubClient", _StatefulFakeGH)

    # 1) Direct local `./fwdump diff b1 b2` works out-of-the-box without pre-existing snapshot.json.gz.
    direct_out = tmp_path / "direct_diff"
    assert (
        diff_firmware.main(
            [
                b1["version"],
                b2["version"],
                "-o",
                str(direct_out),
                "--allow-partial",
                "--manifests-dir",
                str(manifests_dir),
            ]
        )
        == 0
    )
    assert (direct_out / f"diff-{b1['version']}-to-{b2['version']}.md").is_file()

    # 2) Retroactive `./fwdump diff-queue --publish` auto-builds & uploads snapshot.json.gz + diff assets.
    res_dir = tmp_path / "diff_results"
    assert (
        fwdump_mod.main(
            [
                "diff-queue",
                "--region",
                "global_dc",
                "--publish",
                "--allow-partial",
                "--manifests-dir",
                str(manifests_dir),
                "--results-dir",
                str(res_dir),
            ]
        )
        == 0
    )
    assert "snapshot.json.gz" in {a["name"] for a in releases_by_tag[b1["version"]]["assets"]}
    assert "snapshot.json.gz" in {a["name"] for a in releases_by_tag[b2["version"]]["assets"]}
    b2_assets = {a["name"] for a in releases_by_tag[b2["version"]]["assets"]}
    assert f"diff-{b1['version']}-to-{b2['version']}.md" in b2_assets
    assert f"diff-{b1['version']}-to-{b2['version']}.json" in b2_assets
    assert f"### Changes Since `{b1['version']}`" in releases_by_tag[b2["version"]]["body"]

    # 3) Simulate a newly dumped release b3 arriving with staged snapshot.json.gz + layout.json.
    b3_assets_dir = tmp_path / "b3_assets"
    b3_assets_dir.mkdir()
    (b3_assets_dir / "anti_version.txt").write_text("2\n", encoding="utf-8")
    (b3_assets_dir / "layout.json").write_text(
        json.dumps(
            {
                "version": b3["version"],
                "files": [{"path": "anti_version.txt", "asset": "anti_version.txt", "split": False}],
            }
        ),
        encoding="utf-8",
    )
    b3_snap = snapshot_firmware.build_snapshot_from_assets_dir(
        b3_assets_dir,
        config=config,
        manifests_dir=manifests_dir,
        version=b3["version"],
        allow_partial=True,
    )
    snapshot_firmware.write_snapshot_gz(b3_snap, b3_assets_dir / "snapshot.json.gz")
    (b3_assets_dir / "SHA256SUMS").write_text("00  layout.json\n", encoding="utf-8")

    pub_res = publish_release.publish_release_from_assets(
        b3_assets_dir,
        config=config,
        manifests_dir=manifests_dir,
        version=b3["version"],
        repo=config.repository(),
    )
    assert pub_res["version"] == b3["version"]

    # Mark b3 released in manifest (simulating apply-results) and run --only-existing-snapshots.
    b3["status"] = "released"
    b3["release_tag"] = b3["version"]
    b3["released_at"] = "2026-01-03T00:00:00Z"
    save_manifest(m, manifests_dir)
    rc_apply = apply_diff_results.main(
        ["--manifests-dir", str(manifests_dir), *map(str, res_dir.glob("*.json"))]
    )
    assert rc_apply == 0

    res_dir2 = tmp_path / "diff_results_2"
    assert (
        fwdump_mod.main(
            [
                "diff-queue",
                "--only-existing-snapshots",
                "--publish",
                "--allow-partial",
                "--manifests-dir",
                str(manifests_dir),
                "--results-dir",
                str(res_dir2),
            ]
        )
        == 0
    )
    assert f"### Changes Since `{b2['version']}`" in releases_by_tag[b3["version"]]["body"]

    # Re-publishing b3 with --force preserves its generated diff summary block inside release notes.
    publish_release.publish_release_from_assets(
        b3_assets_dir,
        config=config,
        manifests_dir=manifests_dir,
        version=b3["version"],
        repo=config.repository(),
        force=True,
    )
    assert f"### Changes Since `{b2['version']}`" in releases_by_tag[b3["version"]]["body"]

