"""Shared standard-library helpers for the Xiaomi 14T (degas) firmware dumper."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG_PATH = REPO_ROOT / "config" / "device.json"
DEFAULT_MANIFESTS_DIR = REPO_ROOT / "manifests"
DEFAULT_DIFF_MANIFESTS_DIR = DEFAULT_MANIFESTS_DIR / "diffs"


def resolve_diffs_dir(
    manifests_dir: Path | None = None,
    diffs_dir: Path | None = None,
    subdir: str = "diffs",
) -> Path:
    """Resolve the regional diff manifest directory."""
    if diffs_dir is not None:
        return diffs_dir
    base = manifests_dir or DEFAULT_MANIFESTS_DIR
    return base / subdir
