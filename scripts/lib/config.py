"""Device, region, mirror, and source configuration loader."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from scripts.lib import DEFAULT_CONFIG_PATH


@dataclass(frozen=True)
class RegionConfig:
    """Configuration for a single official firmware region."""

    key: str
    name: str
    code: str
    branch_codename: str
    mi_community_key: str


@dataclass(frozen=True)
class HyperOSRule:
    """Regex rule mapping a firmware version string to a HyperOS release label."""

    pattern: str
    hyperos: str


DEFAULT_DERIVED_ARTIFACT_EXTENSIONS = (".odex", ".vdex", ".art", ".oat", ".fsv_meta", ".hbtf")
DEFAULT_METADATA_PROP_PATTERNS = (
    r"^ro\.(?:.*\.)?build\.date(?:\.utc)?$",
    r"^ro\.(?:.*\.)?build\.fingerprint$",
    r"^ro\.(?:.*\.)?build\.id$",
    r"^ro\.(?:.*\.)?build\.version\.incremental$",
    r"^ro\.build\.(?:host|user|display\.id|description|tags|flavor)$",
    r"^ro\.bootimage\.build\.",
    r"^ro\.mi\.os\.build\.",
)
DEFAULT_TEXT_FILE_PATTERNS = (
    r"\.prop$",
    r"\.rc$",
    r"\.xml$",
    r"\.cil$",
    r"_contexts$",
    r"\.conf$",
    r"^fstab\.",
    r"\.cfg$",
    r"\.txt$",
    r"\.json$",
    r"\.sh$",
)


@dataclass(frozen=True)
class DiffConfig:
    """Configuration for firmware snapshot extraction and diff report generation."""

    snapshot_asset_name: str = "snapshot.json.gz"
    diffs_subdir: str = "diffs"
    diffs_branch: str = "diffs"
    derived_artifact_extensions: tuple[str, ...] = DEFAULT_DERIVED_ARTIFACT_EXTENSIONS
    metadata_prop_patterns: tuple[str, ...] = DEFAULT_METADATA_PROP_PATTERNS
    text_file_patterns: tuple[str, ...] = DEFAULT_TEXT_FILE_PATTERNS
    max_text_file_bytes: int = 2_097_152
    inline_diff_max_lines: int = 80
    max_inline_patch_files: int = 25


@dataclass(frozen=True)
class DeviceConfig:
    """Top-level configuration parsed from `config/device.json`."""

    codename: str
    name: str
    soc: str
    default_repository: str
    split_threshold_bytes: int
    direct_assets: tuple[str, ...]
    mirrors: tuple[str, ...]
    sources: dict[str, str]
    regions: dict[str, RegionConfig]
    hyperos_rules: tuple[HyperOSRule, ...]
    diff: DiffConfig = DiffConfig()

    def mirror_urls(self, version: str, filename: str) -> list[str]:
        """Generate ordered CDN mirror URLs for a build version and filename."""
        return [tpl.format(version=version, filename=filename) for tpl in self.mirrors]

    def region_by_branch(self, branch_codename: str) -> str | None:
        """Look up a region key by fastboot package branch prefix (e.g., `degas_dc_global`)."""
        for key, region in self.regions.items():
            if region.branch_codename == branch_codename:
                return key
        return None

    def region_by_mi_key(self, mi_key: str) -> str | None:
        """Look up a region key by Mi Community `getlinepackagelist` item key."""
        for key, region in self.regions.items():
            if region.mi_community_key == mi_key:
                return key
        return None

    def region_by_version(self, version: str) -> str | None:
        """Look up a region key by version suffix (e.g., `WNEMIDC` -> `global_dc`)."""
        for key, region in self.regions.items():
            if version.endswith(region.code):
                return key
        return None

    def repository(self, override: str | None = None) -> str:
        """Return target `owner/repo`, preferring explicit override, then `GITHUB_REPOSITORY`."""
        return override or os.environ.get("GITHUB_REPOSITORY") or self.default_repository

    def diff_md_url(self, repo: str, region: str, release_tag: str, md_asset: str) -> str:
        """Return the browser-viewable Markdown URL on `diffs_branch`, or release download URL."""
        branch = self.diff.diffs_branch.strip()
        if branch:
            return f"https://github.com/{repo}/blob/{branch}/{region}/{md_asset}"
        return f"https://github.com/{repo}/releases/download/{release_tag}/{md_asset}"


def load_config(path: str | Path | None = None) -> DeviceConfig:
    """Load and validate `config/device.json` into a `DeviceConfig` instance."""
    cfg_path = Path(path) if path else DEFAULT_CONFIG_PATH
    with cfg_path.open("r", encoding="utf-8") as fh:
        raw: dict[str, Any] = json.load(fh)

    regions: dict[str, RegionConfig] = {}
    for key, rdata in raw["regions"].items():
        regions[key] = RegionConfig(
            key=key,
            name=rdata["name"],
            code=rdata["code"],
            branch_codename=rdata["branch_codename"],
            mi_community_key=rdata["mi_community_key"],
        )

    rules = tuple(
        HyperOSRule(pattern=rule["pattern"], hyperos=rule["hyperos"])
        for rule in raw["hyperos_rules"]
    )

    diff_raw = raw.get("diff", {})
    diff_cfg = DiffConfig(
        snapshot_asset_name=str(diff_raw.get("snapshot_asset_name", "snapshot.json.gz")),
        diffs_subdir=str(diff_raw.get("diffs_subdir", "diffs")),
        diffs_branch=str(diff_raw.get("diffs_branch", "diffs")),
        derived_artifact_extensions=tuple(
            diff_raw.get("derived_artifact_extensions", DEFAULT_DERIVED_ARTIFACT_EXTENSIONS)
        ),
        metadata_prop_patterns=tuple(
            diff_raw.get("metadata_prop_patterns", DEFAULT_METADATA_PROP_PATTERNS)
        ),
        text_file_patterns=tuple(diff_raw.get("text_file_patterns", DEFAULT_TEXT_FILE_PATTERNS)),
        max_text_file_bytes=int(diff_raw.get("max_text_file_bytes", 2_097_152)),
        inline_diff_max_lines=int(diff_raw.get("inline_diff_max_lines", 80)),
        max_inline_patch_files=int(diff_raw.get("max_inline_patch_files", 25)),
    )

    return DeviceConfig(
        codename=raw["codename"],
        name=raw["name"],
        soc=raw["soc"],
        default_repository=raw["repository"],
        split_threshold_bytes=int(raw["split_threshold_bytes"]),
        direct_assets=tuple(raw.get("direct_assets", [])),
        mirrors=tuple(raw["mirrors"]),
        sources=dict(raw["sources"]),
        regions=regions,
        hyperos_rules=rules,
        diff=diff_cfg,
    )
