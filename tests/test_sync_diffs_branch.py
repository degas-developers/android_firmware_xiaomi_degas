"""Tests for mirroring rendered Markdown diff reports onto the orphan `diffs` branch."""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import pytest

from scripts import sync_diffs_branch
from scripts.lib.config import load_config
from scripts.lib.diff_manifest import save_diff_manifest


def _git(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            "git",
            "-c",
            "commit.gpgsign=false",
            "-c",
            "user.name=Test",
            "-c",
            "user.email=t@example.com",
            *args,
        ],
        cwd=str(cwd),
        text=True,
        capture_output=True,
        check=True,
    )


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _make_sample_entry(
    region: str,
    from_ver: str,
    to_ver: str,
    from_date: str,
    to_date: str,
    md_bytes: bytes,
) -> dict:
    return {
        "region": region,
        "from_version": from_ver,
        "to_version": to_ver,
        "from_build_date": from_date,
        "to_build_date": to_date,
        "release_tag": to_ver,
        "md_asset": f"diff-{from_ver}-to-{to_ver}.md",
        "json_asset": f"diff-{from_ver}-to-{to_ver}.json",
        "md_sha256": _sha256_bytes(md_bytes),
        "json_sha256": "0" * 64,
        "generated_at": "2026-12-13T00:00:00Z",
        "highlights": {
            "hyperos_from": "1.0",
            "hyperos_to": "2.0",
            "android_from": "14.0",
            "android_to": "15.0",
            "security_patch_from": "2024-11-01",
            "security_patch_to": "2024-12-01",
            "arb_changed": False,
            "arb_status": "unchanged",
            "kernel_changed": False,
            "dtb_changed": True,
            "dtbo_changed": True,
            "modem_changed": True,
            "images_changed": 40,
            "super_resized": 7,
            "props_changed": 12,
            "apks_added": 2,
            "apks_removed": 1,
            "apks_updated": 50,
            "apex_updated": 3,
        },
    }


def _init_bare_and_clone(tmp_path: Path) -> tuple[Path, Path]:
    bare = tmp_path / "remote.git"
    bare.mkdir()
    _git(bare, "init", "--bare", "--initial-branch=main")

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "--initial-branch=main")
    _git(repo, "remote", "add", "origin", str(bare))
    (repo / "placeholder.txt").write_text("main\n", encoding="utf-8")
    _git(repo, "add", "placeholder.txt")
    _git(repo, "commit", "-m", "init main")
    _git(repo, "push", "-u", "origin", "main")
    return bare, repo


def test_sync_diffs_branch_orphan_creation_idempotency_and_sha_check(tmp_path: Path) -> None:
    config = load_config()
    bare, repo_dir = _init_bare_and_clone(tmp_path)
    manifests_dir = tmp_path / "manifests"
    manifests_dir.mkdir()
    for region_key in config.regions:
        save_diff_manifest(
            {"schema_version": 1, "region": region_key, "diffs": []},
            manifests_dir=manifests_dir,
        )

    md1 = b"# Diff 1\n\nOS1 -> OS2\n"
    md2 = b"# Diff 2\n\nOS2 -> OS3\n"
    e1 = _make_sample_entry(
        "global_dc", "OS1.0.6.0.UNEMIDC", "OS2.0.5.0.VNEMIDC", "2024-11-01", "2024-12-01", md1
    )
    e2 = _make_sample_entry(
        "eea", "OS2.0.5.0.VNEEUXM", "OS2.0.103.0.VNEEUXM", "2025-01-01", "2025-02-01", md2
    )
    save_diff_manifest(
        {"schema_version": 1, "region": "global_dc", "diffs": [e1]},
        manifests_dir=manifests_dir,
    )
    save_diff_manifest(
        {"schema_version": 1, "region": "eea", "diffs": [e2]},
        manifests_dir=manifests_dir,
    )

    local_dir = tmp_path / "local_mds"
    (local_dir / "global_dc").mkdir(parents=True)
    (local_dir / "global_dc" / e1["md_asset"]).write_bytes(md1)

    fetched_urls: list[str] = []

    def _fake_download(url: str, dest: Path) -> None:
        fetched_urls.append(url)
        dest.write_bytes(md2)

    res1 = sync_diffs_branch.sync_diffs_branch(
        config=config,
        manifests_dir=manifests_dir,
        repo="example/repo",
        repo_dir=repo_dir,
        local_dir=local_dir,
        push=True,
        downloader=_fake_download,
    )
    assert res1["branch"] == "diffs"
    assert res1["created_orphan"] is True
    assert res1["total"] == 2
    assert res1["synced"] == 2
    assert res1["skipped"] == 0
    assert res1["committed"] is True
    assert res1["pushed"] is True
    assert fetched_urls == [
        f"https://github.com/example/repo/releases/download/OS2.0.103.0.VNEEUXM/{e2['md_asset']}"
    ]

    # Verify main was untouched and diffs is a true orphan branch with no common ancestor.
    main_files = _git(bare, "ls-tree", "-r", "--name-only", "refs/heads/main").stdout.splitlines()
    assert main_files == ["placeholder.txt"]
    diffs_files = set(_git(bare, "ls-tree", "-r", "--name-only", "refs/heads/diffs").stdout.splitlines())
    assert diffs_files == {
        "README.md",
        f"global_dc/{e1['md_asset']}",
        f"eea/{e2['md_asset']}",
    }
    merge_base = subprocess.run(
        ["git", "merge-base", "refs/heads/main", "refs/heads/diffs"],
        cwd=str(bare),
        capture_output=True,
        check=False,
    )
    assert merge_base.returncode != 0

    # Second run is completely idempotent and skips both already-synced files.
    fetched_urls.clear()
    res2 = sync_diffs_branch.sync_diffs_branch(
        config=config,
        manifests_dir=manifests_dir,
        repo="example/repo",
        repo_dir=repo_dir,
        push=True,
        downloader=_fake_download,
    )
    assert res2["created_orphan"] is False
    assert res2["synced"] == 0
    assert res2["skipped"] == 2
    assert res2["committed"] is False
    assert res2["pushed"] is False
    assert fetched_urls == []

    # Incremental addition only fetches the new file; bad SHA-256 aborts cleanly.
    md3 = b"# Diff 3\n\nOS3 -> OS3.1\n"
    e3 = _make_sample_entry(
        "global_dc", "OS2.0.5.0.VNEMIDC", "OS3.0.3.0.WNEMIDC", "2024-12-01", "2026-01-01", md3
    )
    save_diff_manifest(
        {"schema_version": 1, "region": "global_dc", "diffs": [e3, e1]},
        manifests_dir=manifests_dir,
    )

    with pytest.raises(RuntimeError, match="SHA-256 mismatch"):
        sync_diffs_branch.sync_diffs_branch(
            config=config,
            manifests_dir=manifests_dir,
            repo="example/repo",
            repo_dir=repo_dir,
            push=True,
            downloader=lambda _u, d: d.write_bytes(b"corrupt"),
        )

    res3 = sync_diffs_branch.sync_diffs_branch(
        config=config,
        manifests_dir=manifests_dir,
        repo="example/repo",
        repo_dir=repo_dir,
        push=True,
        downloader=lambda _u, d: d.write_bytes(md3),
    )
    assert res3["synced"] == 1
    assert res3["skipped"] == 2
    assert res3["committed"] is True
    assert res3["pushed"] is True
    diffs_files_after = set(
        _git(bare, "ls-tree", "-r", "--name-only", "refs/heads/diffs").stdout.splitlines()
    )
    assert f"global_dc/{e3['md_asset']}" in diffs_files_after
