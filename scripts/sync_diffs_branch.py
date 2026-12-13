#!/usr/bin/env python3
"""Mirror rendered Markdown firmware diff reports (`diff-*.md`) to an orphan `diffs` branch."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.lib import DEFAULT_CONFIG_PATH, DEFAULT_MANIFESTS_DIR, REPO_ROOT  # noqa: E402
from scripts.lib.config import DeviceConfig, load_config  # noqa: E402
from scripts.lib.diff_manifest import load_all_diff_manifests, sort_diffs  # noqa: E402
from scripts.lib.http import download_file_urllib  # noqa: E402
from scripts.lib.log import configure_logging  # noqa: E402


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _run_git(
    cwd: Path,
    *args: str,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        text=True,
        capture_output=True,
        check=False,
    )
    if check and proc.returncode != 0:
        msg = (proc.stderr or proc.stdout or f"git {' '.join(args)} failed").strip()
        raise RuntimeError(f"git {' '.join(args)} failed: {msg}")
    return proc


def _git_ref_exists(repo_dir: Path, ref: str) -> bool:
    proc = _run_git(repo_dir, "rev-parse", "--verify", "--quiet", ref, check=False)
    return proc.returncode == 0


def _remote_exists(repo_dir: Path, remote: str) -> bool:
    if not remote:
        return False
    proc = _run_git(repo_dir, "remote", "get-url", remote, check=False)
    return proc.returncode == 0


def _clear_worktree_contents(wt_path: Path) -> None:
    _run_git(wt_path, "rm", "-rf", "--quiet", "--ignore-unmatch", ".", check=False)
    for child in list(wt_path.iterdir()):
        if child.name == ".git":
            continue
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def _render_diffs_branch_readme(
    config: DeviceConfig,
    repo: str,
    diff_manifests: dict[str, dict[str, Any]],
) -> str:
    lines = [
        f"# {config.name} ({config.codename}) Firmware Diff Reports",
        "",
        (
            "This orphan branch hosts rendered Markdown (`diff-*.md`) reports for native browser viewing "
            f"from the main archive repository: [{repo}](https://github.com/{repo})."
        ),
        "",
        "| Region | Code | Reports | Latest Transition | Latest Report |",
        "|---|---|---:|---|---|",
    ]
    for region_key, region_cfg in config.regions.items():
        diffs = sort_diffs(list(diff_manifests.get(region_key, {}).get("diffs", [])))
        if diffs:
            latest = diffs[0]
            trans = f"`{latest['from_version']}` -> `{latest['to_version']}`"
            report_link = f"[{latest['md_asset']}](./{region_key}/{latest['md_asset']})"
        else:
            trans = "-"
            report_link = "-"
        lines.append(f"| {region_cfg.name} | `{region_cfg.code}` | {len(diffs)} | {trans} | {report_link} |")
    lines.append("")
    return "\n".join(lines)


def _find_local_md(local_dir: Path | None, region: str, md_asset: str) -> Path | None:
    if local_dir is None or not local_dir.exists():
        return None
    for cand in (local_dir / region / md_asset, local_dir / md_asset):
        if cand.is_file():
            return cand
    return None


def _populate_worktree(
    wt_path: Path,
    *,
    config: DeviceConfig,
    diff_manifests: dict[str, dict[str, Any]],
    repo: str,
    local_dir: Path | None,
    force: bool,
    downloader: Callable[[str, Path], None],
    logger: Any = None,
) -> dict[str, int]:
    synced = 0
    skipped = 0
    removed = 0
    total = 0

    expected_by_region: dict[str, set[str]] = {rk: set() for rk in config.regions}
    for region_key in config.regions:
        diffs = sort_diffs(list(diff_manifests.get(region_key, {}).get("diffs", [])))
        for entry in diffs:
            total += 1
            md_asset = entry["md_asset"]
            expected_by_region[region_key].add(md_asset)
            dest = wt_path / region_key / md_asset
            expected_sha = entry.get("md_sha256") or ""

            if dest.is_file() and not force:
                if not expected_sha or _sha256_file(dest) == expected_sha:
                    skipped += 1
                    continue

            dest.parent.mkdir(parents=True, exist_ok=True)
            local_src = _find_local_md(local_dir, region_key, md_asset)
            if local_src is not None:
                shutil.copy2(local_src, dest)
            else:
                url = f"https://github.com/{repo}/releases/download/{entry['release_tag']}/{md_asset}"
                if logger:
                    logger.info("Fetching %s from release %s...", md_asset, entry["release_tag"])
                downloader(url, dest)

            if expected_sha:
                actual_sha = _sha256_file(dest)
                if actual_sha != expected_sha:
                    dest.unlink(missing_ok=True)
                    raise RuntimeError(
                        f"SHA-256 mismatch for {region_key}/{md_asset}: "
                        f"got {actual_sha}, expected {expected_sha}"
                    )
            synced += 1

    # Remove orphaned reports in tracked region directories if a diff manifest entry was pruned.
    for region_key, expected_names in expected_by_region.items():
        region_dir = wt_path / region_key
        if not region_dir.is_dir():
            continue
        for child in list(region_dir.iterdir()):
            if child.is_file() and child.name not in expected_names:
                child.unlink()
                removed += 1
        if not any(region_dir.iterdir()):
            region_dir.rmdir()

    readme_path = wt_path / "README.md"
    readme_text = _render_diffs_branch_readme(config, repo, diff_manifests)
    if not readme_path.is_file() or readme_path.read_text(encoding="utf-8") != readme_text:
        readme_path.write_text(readme_text, encoding="utf-8")

    return {"total": total, "synced": synced, "skipped": skipped, "removed": removed}


def _commit_worktree(wt_path: Path, message: str) -> bool:
    status = _run_git(wt_path, "status", "--porcelain")
    if not status.stdout.strip():
        return False

    _run_git(wt_path, "add", "-A")
    use_bot = os.environ.get("GITHUB_ACTIONS") == "true"
    name_proc = _run_git(wt_path, "config", "--get", "user.name", check=False)
    email_proc = _run_git(wt_path, "config", "--get", "user.email", check=False)

    git_args: list[str] = ["-c", "commit.gpgsign=false"]
    if use_bot or not name_proc.stdout.strip() or not email_proc.stdout.strip():
        git_args.extend(
            [
                "-c",
                "user.name=github-actions[bot]",
                "-c",
                "user.email=github-actions[bot]@users.noreply.github.com",
            ]
        )
    git_args.extend(["commit", "-m", message])
    _run_git(wt_path, *git_args)
    return True


def sync_diffs_branch(
    *,
    config: DeviceConfig,
    manifests_dir: Path = DEFAULT_MANIFESTS_DIR,
    repo: str | None = None,
    repo_dir: Path = REPO_ROOT,
    branch: str | None = None,
    remote: str = "origin",
    local_dir: Path | None = None,
    push: bool = False,
    force: bool = False,
    dry_run: bool = False,
    downloader: Callable[[str, Path], None] | None = None,
    logger: Any = None,
) -> dict[str, Any]:
    """Synchronize all manifest-recorded `.md` diff reports to the orphan `diffs` branch."""
    target_branch = (branch if branch is not None else config.diff.diffs_branch).strip()
    target_repo = config.repository(repo)
    diff_manifests = load_all_diff_manifests(config, manifests_dir)

    total_entries = sum(len(dm.get("diffs", [])) for dm in diff_manifests.values())
    if not target_branch:
        if logger:
            logger.info("diffs_branch is empty; skipping diffs branch sync")
        return {
            "branch": "",
            "total": total_entries,
            "synced": 0,
            "skipped": 0,
            "removed": 0,
            "committed": False,
            "pushed": False,
        }

    if total_entries == 0:
        if logger:
            logger.info("No diff manifest entries recorded yet; skipping %s branch sync", target_branch)
        return {
            "branch": target_branch,
            "total": 0,
            "synced": 0,
            "skipped": 0,
            "removed": 0,
            "committed": False,
            "pushed": False,
        }

    fetch_fn = downloader or (lambda url, dest: download_file_urllib(url, dest, timeout=60, retries=3))
    has_remote = _remote_exists(repo_dir, remote)

    if has_remote:
        _run_git(repo_dir, "fetch", "--prune", remote, target_branch, check=False)

    remote_ref = f"refs/remotes/{remote}/{target_branch}"
    local_ref = f"refs/heads/{target_branch}"
    start_ref = (
        remote_ref
        if has_remote and _git_ref_exists(repo_dir, remote_ref)
        else (local_ref if _git_ref_exists(repo_dir, local_ref) else None)
    )

    with tempfile.TemporaryDirectory(prefix="degas_diffs_wt_") as tmp:
        wt_path = Path(tmp) / "wt"
        created_orphan = start_ref is None
        try:
            if start_ref is not None:
                _run_git(repo_dir, "worktree", "add", "-B", target_branch, str(wt_path), start_ref)
            else:
                _run_git(repo_dir, "worktree", "add", "--detach", str(wt_path))
                _run_git(wt_path, "checkout", "--orphan", target_branch)
                _clear_worktree_contents(wt_path)

            counts = _populate_worktree(
                wt_path,
                config=config,
                diff_manifests=diff_manifests,
                repo=target_repo,
                local_dir=local_dir,
                force=force,
                downloader=fetch_fn,
                logger=logger,
            )

            commit_msg = "chore(diffs): sync rendered markdown firmware diff reports [skip ci]"
            committed = False
            pushed = False

            if dry_run:
                dirty = bool(_run_git(wt_path, "status", "--porcelain").stdout.strip())
                if logger:
                    logger.info(
                        "Dry run for %s (%s): total=%d synced=%d skipped=%d dirty=%s",
                        target_branch,
                        "new orphan" if created_orphan else "existing",
                        counts["total"],
                        counts["synced"],
                        counts["skipped"],
                        dirty,
                    )
            else:
                committed = _commit_worktree(wt_path, commit_msg)
                local_ahead = committed or (
                    has_remote
                    and not _git_ref_exists(repo_dir, remote_ref)
                )
                if push and local_ahead:
                    if not has_remote:
                        raise RuntimeError(f"Git remote '{remote}' is not configured in {repo_dir}")
                    for attempt in range(1, 4):
                        push_proc = _run_git(
                            wt_path,
                            "push",
                            remote,
                            f"HEAD:refs/heads/{target_branch}",
                            check=False,
                        )
                        if push_proc.returncode == 0:
                            pushed = True
                            break
                        if attempt == 3:
                            err = (push_proc.stderr or push_proc.stdout).strip()
                            raise RuntimeError(
                                f"Failed to push {target_branch} to {remote} after 3 attempts: {err}"
                            )
                        time.sleep(attempt * 5)
                        fetch_retry = _run_git(wt_path, "fetch", remote, target_branch, check=False)
                        if fetch_retry.returncode == 0 and _git_ref_exists(repo_dir, remote_ref):
                            _run_git(wt_path, "reset", "--hard", remote_ref)
                            counts = _populate_worktree(
                                wt_path,
                                config=config,
                                diff_manifests=diff_manifests,
                                repo=target_repo,
                                local_dir=local_dir,
                                force=force,
                                downloader=fetch_fn,
                                logger=logger,
                            )
                            _commit_worktree(wt_path, commit_msg)

            return {
                "branch": target_branch,
                "created_orphan": created_orphan,
                **counts,
                "committed": committed,
                "pushed": pushed,
            }
        finally:
            _run_git(repo_dir, "worktree", "remove", "--force", str(wt_path), check=False)
            _run_git(repo_dir, "worktree", "prune", check=False)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Mirror rendered Markdown firmware diffs to an orphan git branch for browser viewing."
    )
    parser.add_argument("--branch", help="Target orphan branch name (default from config/device.json).")
    parser.add_argument("--remote", default="origin", help="Git remote name (default: origin).")
    parser.add_argument("--repo-dir", type=Path, default=REPO_ROOT, help="Local git repository root.")
    parser.add_argument(
        "--local-dir",
        type=Path,
        help="Optional directory with local `<region>/diff-*.md` or `diff-*.md` files.",
    )
    parser.add_argument("--push", action="store_true", help="Push updated branch to remote.")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-download or recopy `.md` files even when SHA-256 already matches.",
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
    logger = configure_logging(args.verbose, name="sync_diffs_branch")
    config = load_config(args.config)

    try:
        summary = sync_diffs_branch(
            config=config,
            manifests_dir=args.manifests_dir,
            repo=args.repo,
            repo_dir=args.repo_dir,
            branch=args.branch,
            remote=args.remote,
            local_dir=args.local_dir,
            push=args.push,
            force=args.force,
            dry_run=args.dry_run,
            logger=logger,
        )
    except Exception as exc:
        logger.error("Failed to sync diffs branch: %s", exc)
        return 1

    if args.json_output:
        print(json.dumps(summary, indent=2))
    else:
        logger.info(
            "Diffs branch '%s': %d total (%d synced, %d skipped, %d removed, committed=%s, pushed=%s)",
            summary["branch"] or "-",
            summary["total"],
            summary["synced"],
            summary["skipped"],
            summary["removed"],
            summary["committed"],
            summary["pushed"],
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
