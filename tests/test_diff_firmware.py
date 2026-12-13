"""Tests for firmware diff computation, ARB detection, noise folding, Markdown, and release body updates."""

from __future__ import annotations

import re
from typing import Any

from scripts import diff_firmware, publish_release
from scripts.lib.config import load_config
from scripts.lib.diff_manifest import HIGHLIGHT_KEYS

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def _make_snapshot(
    version: str,
    *,
    build_date: str,
    hyperos: str,
    security_patch: str,
    anti_version: str | None,
    rollback_idx: int,
    extra_prop: str = "1",
    apk_ver: str = "1.0.0",
    needed_libs: list[str] | None = None,
    hal_ver: str = "1.0",
    dts_line: str = 'status = "okay";',
    kernel_banner: str = "Linux version 6.1.138-g111 (clang 17)",
) -> dict[str, Any]:
    return {
        "schema_version": 1,
        "device": "degas",
        "version": version,
        "region": "global_dc",
        "build_date": build_date,
        "android": "16.0",
        "hyperos": hyperos,
        "anti_version": anti_version,
        "misc": {"build_number": version},
        "fastboot_files": {
            "images/modem.img": {
                "size_bytes": 90_000_000,
                "sha256": f"m_{version}".ljust(64, "0"),
                "banners": ["MOLY.R1"],
            },
            "images/lk.img": {
                "size_bytes": 3_600_000,
                "sha256": "lk_same".ljust(64, "0"),
                "banners": ["abc_20260101"],
            },
        },
        "fastboot_scripts": {"flash_all.sh": "fastboot flash boot boot.img\n"},
        "scatter_partitions": [],
        "vbmeta": {
            "vbmeta.img": {
                "rollback_index": rollback_idx,
                "flags": 0,
                "algorithm": "SHA256_RSA2048",
                "descriptors": [],
            }
        },
        "boot": {
            "boot": {
                "linux_version": kernel_banner,
                "kernel_sha256": "k_" + version,
                "cmdline": "",
                "ramdisks": {},
                "ramdisk_texts": {},
                "ramdisk_modules": {},
            }
        },
        "device_tree": {
            "dtbo_0": {
                "sha256": "dtbo_" + version if "disabled" in dts_line else "dtbo_same",
                "size_bytes": 8000,
                "dts": f"/dts-v1/;\n/ {{\n  panel@0 {{\n    {dts_line}\n  }};\n}};\n",
            }
        },
        "super": {
            "partitions": {
                "system": {
                    "group": "main_a",
                    "size_bytes": 900_000_000 if extra_prop == "1" else 905_000_000,
                }
            }
        },
        "partitions": {
            "system": {
                "entries": {
                    "system/build.prop": {"t": "f", "size": 100, "sha256": "p_" + version},
                    "system/app/MiuiGallery/MiuiGallery.apk": {
                        "t": "f",
                        "size": 2000,
                        "sha256": "a_" + apk_ver,
                    },
                    "system/app/MiuiGallery/oat/arm64/MiuiGallery.odex": {
                        "t": "f",
                        "size": 500,
                        "sha256": "o_" + apk_ver,
                    },
                    "system/lib64/libcam.so": {"t": "f", "size": 4000, "sha256": "so_" + version},
                    "system/etc/vintf/manifest.xml": {"t": "f", "size": 300, "sha256": "v_" + hal_ver},
                    "system/etc/selinux/plat_sepolicy.cil": {
                        "t": "f",
                        "size": 400,
                        "sha256": "cil_" + version,
                    },
                },
                "texts": {
                    "system/etc/vintf/manifest.xml": (
                        '<manifest><hal format="aidl"><name>android.hardware.power</name>'
                        f"<version>{hal_ver}</version></hal></manifest>"
                    ),
                    "system/etc/selinux/plat_sepolicy.cil": (
                        "(type system_app)\n(allow system_app self (file (read)))\n"
                        + ("(type new_vendor_t)\n" if extra_prop != "1" else "")
                    ),
                },
                "props": {
                    "system/build.prop": {
                        "ro.build.version.security_patch": security_patch,
                        "ro.system.build.date.utc": "1000" if extra_prop == "1" else "2000",
                        "ro.miui.audio.policy.engine.odm": extra_prop,
                    }
                },
                "packages": {
                    "system/app/MiuiGallery/MiuiGallery.apk": {
                        "kind": "apk",
                        "package": "com.miui.gallery",
                        "versionName": apk_ver,
                        "versionCode": apk_ver.replace(".", ""),
                    }
                },
                "elf": {
                    "system/lib64/libcam.so": {
                        "arch": "aarch64",
                        "soname": "libcam.so",
                        "needed": needed_libs or ["libc.so"],
                        "build_id": "bid_" + version,
                    }
                },
                "kernel_modules": {},
            }
        },
    }


def test_compute_diff_report_highlights_and_markdown_and_arb() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS3.0.6.0.WNEMIDC",
        build_date="2026-03-21",
        hyperos="3.0",
        security_patch="2026-02-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS3.0.304.0.WNEMIDC",
        build_date="2026-10-20",
        hyperos="3.1",
        security_patch="2026-10-01",
        anti_version="2",
        rollback_idx=1,
        extra_prop="true",
        apk_ver="2.0.0",
        needed_libs=["libc.so", "libbinder.so"],
        hal_ver="2.0",
        dts_line='status = "disabled";',
        kernel_banner="Linux version 6.1.140-g222 (clang 17)",
    )

    report = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    hi = report["highlights"]
    assert set(hi.keys()) == set(HIGHLIGHT_KEYS)
    assert hi["arb_changed"] is True
    assert hi["arb_status"] == "increased"
    assert hi["kernel_changed"] is True
    assert hi["dtbo_changed"] is True
    assert hi["modem_changed"] is True
    assert hi["super_resized"] == 1
    assert hi["props_changed"] == 2  # security_patch + ro.miui.audio.policy.engine.odm
    assert hi["metadata_props_changed"] == 1  # ro.system.build.date.utc
    assert hi["vintf_changed"] == 1
    assert hi["apks_updated"] == 1
    assert hi["folded_derived_count"] == 1  # MiuiGallery.odex folded
    assert report["selinux"]["types_added"] == ["new_vendor_t"]
    assert report["native_binaries"]["deps_changed"][0]["needed_added"] == ["libbinder.so"]

    md = diff_firmware.render_diff_markdown(report, config)
    assert not EMOJI_RE.search(md)
    assert "Anti-Rollback status changed (`increased`)" in md
    assert "libbinder.so" in md
    assert "com.miui.gallery" in md

    # Missing anti_version with unchanged vbmeta should NOT false-positive arb_changed.
    old_missing = _make_snapshot(
        "OS3.0.6.0.WNEMIDC",
        build_date="2026-03-21",
        hyperos="3.0",
        security_patch="2026-02-01",
        anti_version=None,
        rollback_idx=0,
    )
    new_missing = _make_snapshot(
        "OS3.0.304.0.WNEMIDC",
        build_date="2026-10-20",
        hyperos="3.1",
        security_patch="2026-10-01",
        anti_version=None,
        rollback_idx=0,
    )
    rep2 = diff_firmware.compute_diff_report(old_missing, new_missing, config)
    assert rep2["highlights"]["arb_changed"] is False
    assert rep2["highlights"]["arb_status"] == "unknown"


def test_upsert_release_diff_summary_is_idempotent_and_preserves_notes() -> None:
    initial = "## Xiaomi 14T\n\nManual maintainer note here.\n"
    first = publish_release.upsert_release_diff_summary(initial, "### Changes Since `A`\nfirst run")
    assert "Manual maintainer note here." in first
    assert first.count(publish_release.DIFF_SUMMARY_START) == 1

    second = publish_release.upsert_release_diff_summary(first, "### Changes Since `A`\nupdated run")
    assert "Manual maintainer note here." in second
    assert "first run" not in second
    assert "updated run" in second
    assert second.count(publish_release.DIFF_SUMMARY_START) == 1


def test_package_entries_fallback_banners_vermagic_rc_hunks_and_meta() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS3.0.6.0.WNEMIDC",
        build_date="2026-03-21",
        hyperos="3.0",
        security_patch="2026-02-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS3.0.304.0.WNEMIDC",
        build_date="2026-10-20",
        hyperos="3.1",
        security_patch="2026-10-01",
        anti_version="1",
        rollback_idx=0,
    )

    # Clear parsed packages dict to exercise fallback on regular .apk/.apex entries.
    old_snap["partitions"]["system"]["packages"] = {}
    new_snap["partitions"]["system"]["packages"] = {}
    new_snap["partitions"]["system"]["entries"]["system/app/MiuiGallery/MiuiGallery.apk"]["sha256"] = "new_a"
    new_snap["partitions"]["system"]["entries"]["system/app/NewApp/NewApp.apk"] = {
        "t": "f",
        "size": 1234,
        "sha256": "brand_new",
    }

    # Unchanged modem banner (binary updated) vs changed lk banner.
    new_snap["fastboot_files"]["images/modem.img"]["sha256"] = "m_new".ljust(64, "0")
    new_snap["fastboot_files"]["images/lk.img"]["sha256"] = "lk_new".ljust(64, "0")
    new_snap["fastboot_files"]["images/lk.img"]["banners"] = ["def_20261020"]

    # Changed .ko with identical vermagic + modified init .rc file exceeding inline_diff_max_lines.
    old_snap["partitions"]["system"]["kernel_modules"] = {
        "lib/modules/aee_aed.ko": {"vermagic": "6.1.138 SMP"}
    }
    new_snap["partitions"]["system"]["kernel_modules"] = {
        "lib/modules/aee_aed.ko": {"vermagic": "6.1.138 SMP"}
    }
    old_snap["partitions"]["system"]["entries"]["lib/modules/aee_aed.ko"] = {
        "t": "f",
        "size": 100,
        "sha256": "ko_old",
    }
    new_snap["partitions"]["system"]["entries"]["lib/modules/aee_aed.ko"] = {
        "t": "f",
        "size": 100,
        "sha256": "ko_new",
    }
    old_snap["partitions"]["system"]["texts"]["system/etc/init/init.rc"] = "\n".join(
        f"line {i}" for i in range(120)
    )
    new_snap["partitions"]["system"]["texts"]["system/etc/init/init.rc"] = "\n".join(
        f"changed {i}" for i in range(120)
    )

    report = diff_firmware.compute_diff_report(
        old_snap,
        new_snap,
        config,
        from_snapshot_sha256="a" * 64,
        to_snapshot_sha256="b" * 64,
        generated_at="2026-12-12T18:00:00Z",
    )
    assert report["highlights"]["apks_added"] == 1
    assert report["highlights"]["apks_updated"] == 1
    assert report["meta"] == {
        "generated_at": "2026-12-12T18:00:00Z",
        "from_snapshot_sha256": "a" * 64,
        "to_snapshot_sha256": "b" * 64,
        "inline_diff_max_lines": config.diff.inline_diff_max_lines,
        "truncated_sections": ["init_and_fstab:system/system/etc/init/init.rc"],
    }

    md = diff_firmware.render_diff_markdown(report, config)
    assert "`MOLY.R1` (banner unchanged)" in md
    assert "`abc_20260101` -> `def_20261020`" in md
    assert "binary updated, vermagic unchanged: `6.1.138 SMP`" in md
    assert "Init `.rc` & `fstab` details (+0 / -0 / ~1)" in md
    assert "init_and_fstab:system/system/etc/init/init.rc" in md


def test_soname_only_cross_partition_move_and_row_cap_footers() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS3.0.6.0.WNEMIDC",
        build_date="2026-03-21",
        hyperos="3.0",
        security_patch="2026-02-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS3.0.304.0.WNEMIDC",
        build_date="2026-10-20",
        hyperos="3.1",
        security_patch="2026-10-01",
        anti_version="1",
        rollback_idx=0,
    )

    # SONAME-only change with identical DT_NEEDED lists.
    old_snap["partitions"]["system"]["entries"]["system/lib64/libugrab.so"] = {
        "t": "f",
        "size": 100,
        "sha256": "ug_old",
    }
    old_snap["partitions"]["system"]["elf"]["system/lib64/libugrab.so"] = {
        "arch": "aarch64",
        "soname": None,
        "needed": ["libc.so"],
        "build_id": "1",
    }
    new_snap["partitions"]["system"]["entries"]["system/lib64/libugrab.so"] = {
        "t": "f",
        "size": 100,
        "sha256": "ug_new",
    }
    new_snap["partitions"]["system"]["elf"]["system/lib64/libugrab.so"] = {
        "arch": "aarch64",
        "soname": "libugrab.so",
        "needed": ["libc.so"],
        "build_id": "2",
    }

    # Cross-partition APK move: system_ext -> product.
    old_snap["partitions"]["system_ext"] = {
        "entries": {
            "app/MiuixEditor/MiuixEditor_global.apk": {"t": "f", "size": 6000, "sha256": "mx_1"},
        },
        "props": {},
        "packages": {
            "app/MiuixEditor/MiuixEditor_global.apk": {
                "kind": "apk",
                "package": "com.miuix.editor",
                "versionCode": "16",
                "versionName": "16",
            }
        },
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }
    new_snap["partitions"]["product"] = {
        "entries": {
            "app/MiuixEditor/MiuixEditor_global.apk": {"t": "f", "size": 6000, "sha256": "mx_1"},
        },
        "props": {},
        "packages": {
            "app/MiuixEditor/MiuixEditor_global.apk": {
                "kind": "apk",
                "package": "com.miuix.editor",
                "versionCode": "16",
                "versionName": "16",
            }
        },
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }

    # Add 55 new ELF binaries to trigger the 50-item Markdown list cap footer.
    for idx in range(55):
        epath = f"system/lib64/libextra_{idx:02d}.so"
        new_snap["partitions"]["system"]["entries"][epath] = {
            "t": "f",
            "size": 128,
            "sha256": f"ex_{idx}",
        }
        new_snap["partitions"]["system"]["elf"][epath] = {
            "arch": "aarch64",
            "soname": f"libextra_{idx:02d}.so",
            "needed": [],
            "build_id": str(idx),
        }

    report = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    assert report["packages"]["moved"] == [
        {
            "kind": "apk",
            "package": "com.miuix.editor",
            "from_partition": "system_ext",
            "to_partition": "product",
            "path_from": "system_ext/app/MiuixEditor/MiuixEditor_global.apk",
            "path_to": "product/app/MiuixEditor/MiuixEditor_global.apk",
            "version_name_from": "16",
            "version_name_to": "16",
        }
    ]
    assert "native_binaries:added_md_list" in report["meta"]["truncated_sections"]

    md = diff_firmware.render_diff_markdown(report, config)
    assert "- Dependencies changed `system/system/lib64/libugrab.so`: soname `none` -> `libugrab.so`" in md
    assert "added (moved from `system_ext`)" in md
    assert "removed (moved to `product`)" in md
    assert "... and 5 more added binaries in diff JSON" in md
    assert "native_binaries:added_md_list" in md


def test_major_upgrade_edge_cases_features_rc_cap_splits_vermagic_banners_props_dt() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS1.0.6.0.UNETWXM",
        build_date="2024-11-25",
        hyperos="1.0",
        security_patch="2024-11-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS2.0.1.0.VNETWXM",
        build_date="2025-01-02",
        hyperos="2.0",
        security_patch="2024-12-01",
        anti_version="1",
        rollback_idx=0,
    )

    # 1) Removed-only system feature.
    old_snap["partitions"]["system"]["texts"]["system/etc/permissions/feats.xml"] = (
        '<permissions><feature name="android.software.contextualsearch"/></permissions>'
    )
    new_snap["partitions"]["system"]["texts"]["system/etc/permissions/feats.xml"] = "<permissions/>"

    # 2) More modified .rc files than max_inline_patch_files to trigger the cap message.
    for idx in range(config.diff.max_inline_patch_files + 2):
        rc_path = f"system/etc/init/init.mod_{idx:02d}.rc"
        old_snap["partitions"]["system"]["texts"][rc_path] = "service a /system/bin/a\n"
        new_snap["partitions"]["system"]["texts"][rc_path] = f"service a /system/bin/b_{idx}\n"

    # 3) Split APKs sharing the same package name in removed section.
    for suffix in ("hdpi", "ldpi"):
        rel = f"app/NetworkStackGoogle/NetworkStackGoogle-{suffix}.apk"
        old_snap["partitions"]["system"]["entries"][rel] = {
            "t": "f",
            "size": 16384,
            "sha256": f"ns_{suffix}",
        }
        old_snap["partitions"]["system"]["packages"][rel] = {
            "kind": "apk",
            "package": "com.google.android.networkstack",
            "versionCode": "341911000",
            "versionName": "14",
        }

    # 4) Multiple changed .ko modules sharing the exact same vermagic bump.
    for ko in ("lib/modules/mod_a.ko", "lib/modules/mod_b.ko"):
        old_snap["partitions"]["system"]["entries"][ko] = {
            "t": "f",
            "size": 100,
            "sha256": f"{ko}_1",
        }
        new_snap["partitions"]["system"]["entries"][ko] = {
            "t": "f",
            "size": 100,
            "sha256": f"{ko}_2",
        }
        old_snap["partitions"]["system"]["kernel_modules"][ko] = {"vermagic": "6.1.78-old SMP"}
        new_snap["partitions"]["system"]["kernel_modules"][ko] = {"vermagic": "6.1.78-new SMP"}

    # 5) modem.img with one unchanged common banner and one changed MOLY banner + 1 added image.
    old_snap["fastboot_files"]["images/modem.img"]["banners"] = [
        "XIAOMI-MT6897-COMMON",
        "MOLY.P27",
    ]
    new_snap["fastboot_files"]["images/modem.img"]["banners"] = [
        "XIAOMI-MT6897-COMMON",
        "MOLY.P63",
    ]
    new_snap["fastboot_files"]["images/misc.img"] = {
        "size_bytes": 1024,
        "sha256": "misc_" + "0" * 59,
        "banners": [],
    }

    # 6) DT nodes matching battery and debug (dfd) subsystems.
    old_snap["device_tree"]["dtbo_0"] = {
        "sha256": "dtbo_old",
        "size_bytes": 1000,
        "dts": (
            "/dts-v1/;\n/ {\n  fragment@41 {\n    __overlay__ {\n"
            "      boot-battery-voltage = <0x350000>;\n    };\n  };\n};\n"
        ),
    }
    new_snap["device_tree"]["dtbo_0"] = {
        "sha256": "dtbo_new",
        "size_bytes": 1200,
        "dts": (
            "/dts-v1/;\n/ {\n  fragment@41 {\n    __overlay__ {\n"
            "      boot-battery-voltage = <0x362b30>;\n    };\n  };\n};\n"
        ),
    }
    old_snap["device_tree"]["vendor_boot_dtb_0"] = {
        "sha256": "vdtb_old",
        "size_bytes": 2000,
        "dts": "/dts-v1/;\n/ {\n  soc {\n    dfd-mcu {\n      enabled = <0x00>;\n    };\n  };\n};\n",
    }
    new_snap["device_tree"]["vendor_boot_dtb_0"] = {
        "sha256": "vdtb_new",
        "size_bytes": 2000,
        "dts": "/dts-v1/;\n/ {\n  soc {\n    dfd-mcu {\n      enabled = <0x01>;\n    };\n  };\n};\n",
    }

    # 7) Added property with empty-string value "".
    new_snap["partitions"]["system"]["props"]["system/build.prop"]["ro.product.product.cert"] = ""

    report = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    assert "battery" in report["device_tree"]["blobs"]["dtbo_0"]["subsystems"]
    assert "debug" in report["device_tree"]["blobs"]["vendor_boot_dtb_0"]["subsystems"]
    added_cert = [
        p for p in report["properties"]["functional"] if p["key"] == "ro.product.product.cert"
    ][0]
    assert added_cert["from"] is None
    assert added_cert["to"] == ""

    md = diff_firmware.render_diff_markdown(report, config)
    assert "- System features: +0 / -1 (-`android.software.contextualsearch`)" in md
    assert "... and 2 more modified init/fstab files in diff JSON" in md
    assert len(report["init_and_fstab"]["changed"]) == config.diff.max_inline_patch_files + 2
    assert all(v["lines"] for v in report["init_and_fstab"]["changed"].values())
    assert "see diff JSON): `" not in md
    assert "`com.google.android.networkstack (NetworkStackGoogle-hdpi.apk)`" in md
    assert "`com.google.android.networkstack (NetworkStackGoogle-ldpi.apk)`" in md
    assert (
        "- Uniform vermagic change across all 2 changed modules: `6.1.78-old SMP` -> `6.1.78-new SMP`"
        in md
    )
    assert "`MOLY.P27` -> `MOLY.P63`" in md
    assert "XIAOMI-MT6897-COMMON` ->" not in md
    assert "| `system` | `ro.product.product.cert` | added | - | `\"\"` |" in md
    assert "2 total (1 modified, 1 added, 0 removed" in md
    assert "Fastboot image deltas (2 total: 1 modified, 1 added, 0 removed)" in md


def test_cust_prop_folding_multigroup_vermagic_apex_row_short_kernel_and_pmu() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS2.0.207.0.VNEEUXM",
        build_date="2025-10-10",
        hyperos="2.2",
        security_patch="2025-10-01",
        anti_version="1",
        rollback_idx=0,
        kernel_banner="Linux version 6.1.115-g111 (clang 17.0.2)",
    )
    new_snap = _make_snapshot(
        "OS3.0.4.0.WNEEUXM",
        build_date="2025-11-26",
        hyperos="3.0",
        security_patch="2025-11-01",
        anti_version="1",
        rollback_idx=0,
        kernel_banner="Linux version 6.1.138-g222 (clang 17.0.2)",
    )

    # 1) Bulk regional cust/<cc>/cust.prop removals + auxiliary prop vs core vendor/build.prop.
    for cc in ("ab", "ac", "ad", "ae"):
        old_snap["partitions"]["system"]["props"][f"cust/{cc}/cust.prop"] = {
            "persist.sys.timezone": "UTC",
            "ro.miui.cust_variant": cc,
        }
    old_snap["partitions"]["system"]["props"]["etc/mtklog-config.prop"] = {"log.tag": "V"}
    new_snap["partitions"]["system"]["props"]["etc/mtklog-config.prop"] = {"log.tag": "D"}
    old_snap["partitions"]["vendor"] = {
        "entries": {},
        "props": {},
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }
    new_snap["partitions"]["vendor"] = {
        "entries": {},
        "props": {"build.prop": {"ro.vendor.mi_fake_32bit_support": "1"}},
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }

    # 2) Dual-tree vermagic groups: GKI (system_dlkm) vs vendor (vendor_dlkm).
    old_snap["partitions"]["system_dlkm"] = {
        "entries": {
            "lib/modules/6lowpan.ko": {"t": "f", "size": 100, "sha256": "s1_a"},
            "lib/modules/8021q.ko": {"t": "f", "size": 100, "sha256": "s2_a"},
        },
        "props": {},
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {
            "lib/modules/6lowpan.ko": {"vermagic": "6.1.115-gki SMP"},
            "lib/modules/8021q.ko": {"vermagic": "6.1.115-gki SMP"},
        },
        "texts": {},
    }
    new_snap["partitions"]["system_dlkm"] = {
        "entries": {
            "lib/modules/6lowpan.ko": {"t": "f", "size": 100, "sha256": "s1_b"},
            "lib/modules/8021q.ko": {"t": "f", "size": 100, "sha256": "s2_b"},
        },
        "props": {},
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {
            "lib/modules/6lowpan.ko": {"vermagic": "6.1.138-gki SMP"},
            "lib/modules/8021q.ko": {"vermagic": "6.1.138-gki SMP"},
        },
        "texts": {},
    }
    for ko in ("apusys.ko", "mtk_fpsgo.ko", "wlan.ko"):
        rel = f"lib/modules/{ko}"
        old_snap["partitions"]["vendor"]["entries"][rel] = {"t": "f", "size": 100, "sha256": f"{ko}_1"}
        new_snap["partitions"]["vendor"]["entries"][rel] = {"t": "f", "size": 100, "sha256": f"{ko}_2"}
        old_snap["partitions"]["vendor"]["kernel_modules"][rel] = {"vermagic": "6.1.115-vnd SMP"}
        new_snap["partitions"]["vendor"]["kernel_modules"][rel] = {"vermagic": "6.1.138-vnd SMP"}

    # 3) Added, removed, and updated APEX packages.
    old_snap["partitions"]["system"]["entries"]["apex/com.android.btservices.apex"] = {
        "t": "f",
        "size": 1000,
        "sha256": "apex_rem",
    }
    old_snap["partitions"]["system"]["packages"]["apex/com.android.btservices.apex"] = {
        "kind": "apex",
        "package": "com.android.btservices",
        "versionCode": "1",
        "versionName": "15",
    }
    new_snap["partitions"]["system"]["entries"]["apex/com.android.bt.apex"] = {
        "t": "f",
        "size": 1000,
        "sha256": "apex_add",
    }
    new_snap["partitions"]["system"]["packages"]["apex/com.android.bt.apex"] = {
        "kind": "apex",
        "package": "com.android.bt",
        "versionCode": "1",
        "versionName": "16",
    }
    old_snap["partitions"]["system"]["entries"]["apex/com.android.art.apex"] = {
        "t": "f",
        "size": 1000,
        "sha256": "art_1",
    }
    old_snap["partitions"]["system"]["packages"]["apex/com.android.art.apex"] = {
        "kind": "apex",
        "package": "com.android.art",
        "versionCode": "1",
        "versionName": "15",
    }
    new_snap["partitions"]["system"]["entries"]["apex/com.android.art.apex"] = {
        "t": "f",
        "size": 1200,
        "sha256": "art_2",
    }
    new_snap["partitions"]["system"]["packages"]["apex/com.android.art.apex"] = {
        "kind": "apex",
        "package": "com.android.art",
        "versionCode": "2",
        "versionName": "16",
    }

    # 4) /pmu-a715 DT node.
    old_snap["device_tree"]["vendor_boot_dtb_0"] = {
        "sha256": "p_1",
        "size_bytes": 500,
        "dts": '/dts-v1/;\n/ {\n  pmu-a715 {\n    compatible = "arm,armv8-pmu";\n  };\n};\n',
    }
    new_snap["device_tree"]["vendor_boot_dtb_0"] = {
        "sha256": "p_2",
        "size_bytes": 500,
        "dts": '/dts-v1/;\n/ {\n  pmu-a715 {\n    compatible = "arm,armv9-pmu";\n  };\n};\n',
    }

    report = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    assert report["properties"]["cust_profiles"] == {
        "files_added": 0,
        "files_removed": 4,
        "files_modified": 0,
        "keys_changed": 8,
        "by_partition": {
            "system": {"files_added": 0, "files_removed": 4, "files_modified": 0, "keys_changed": 8}
        },
    }
    func_keys = [rec["key"] for rec in report["properties"]["functional"]]
    assert "ro.vendor.mi_fake_32bit_support" in func_keys
    assert "ro.miui.cust_variant" not in func_keys
    assert func_keys.index("ro.vendor.mi_fake_32bit_support") < func_keys.index("log.tag")
    assert "cpu_pmu" in report["device_tree"]["blobs"]["vendor_boot_dtb_0"]["subsystems"]

    md = diff_firmware.render_diff_markdown(report, config)
    assert "4 regional cust/opcust *.prop profiles folded" in md
    assert "- Regional `cust`/`opcust` `*.prop` profiles folded: `system` (4 removed, 8 keys)" in md
    assert "| APEX modules added / removed / updated | +1 / -1 / ~1 |" in md
    assert "- **Kernel version changed:** `Linux version 6.1.115-g111` -> `Linux version 6.1.138-g222`" in md
    assert "(clang 17.0.2)" not in md
    assert "- Vermagic group (3 modules in `vendor`): `6.1.115-vnd SMP` -> `6.1.138-vnd SMP`" in md
    assert "- Vermagic group (2 modules in `system_dlkm`): `6.1.115-gki SMP` -> `6.1.138-gki SMP`" in md
    assert "  - Changed: `vendor/lib/modules/apusys.ko`" in md
    assert "  - Changed: `system_dlkm/lib/modules/6lowpan.ko`" in md


def test_a17_build_uuid_opcust_folding_super_highlights_and_power_dt_singular() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS3.0.306.0.WNEEUXM",
        build_date="2026-09-16",
        hyperos="3.1",
        security_patch="2026-09-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS4.0.2.0.XNEEUXM",
        build_date="2026-11-14",
        hyperos="4.0",
        security_patch="2026-11-01",
        anti_version="1",
        rollback_idx=0,
        extra_prop="2",
    )

    # 1) Android 17 *.build.uuid props must be metadata-only, not functional.
    old_snap["partitions"]["system"]["props"]["system/build.prop"]["ro.build.uuid"] = "uuid-old"
    new_snap["partitions"]["system"]["props"]["system/build.prop"]["ro.build.uuid"] = "uuid-new"
    old_snap["partitions"]["system"]["props"]["system/build.prop"]["ro.system.build.uuid"] = "suuid-old"
    new_snap["partitions"]["system"]["props"]["system/build.prop"]["ro.system.build.uuid"] = "suuid-new"

    # 2) Carrier opcust/*/AppID/*.prop folding on mi_ext.
    old_snap["partitions"]["mi_ext"] = {
        "entries": {},
        "props": {
            "product/opcust/BY/AppID/partner.prop": {"ro.facebook.partnerid": "123"},
            "product/opcust/DT/AppID/partner.prop": {"ro.netflix.channel": "abc"},
        },
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }
    new_snap["partitions"]["mi_ext"] = {
        "entries": {},
        "props": {},
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }

    # 3) New dynamic partition mi_product alongside resized system + added/removed APEX.
    new_snap["super"]["partitions"]["mi_product"] = {"group": "main_a", "size_bytes": 348_160}
    old_snap["partitions"]["system"]["packages"]["apex/old.apex"] = {
        "kind": "apex",
        "package": "com.example.old",
        "versionCode": "1",
        "versionName": "1",
    }
    new_snap["partitions"]["system"]["packages"]["apex/new.apex"] = {
        "kind": "apex",
        "package": "com.example.new",
        "versionCode": "1",
        "versionName": "1",
    }

    # 4) Single power-off-time-sec DT delta -> 'power' subsystem + '1 property delta'.
    old_snap["device_tree"]["dtbo_0"] = {
        "sha256": "dtbo_p1",
        "size_bytes": 8000,
        "dts": "/dts-v1/;\n/ {\n  fragment@0 {\n    power-off-time-sec = <0x00>;\n  };\n};\n",
    }
    new_snap["device_tree"]["dtbo_0"] = {
        "sha256": "dtbo_p2",
        "size_bytes": 8000,
        "dts": "/dts-v1/;\n/ {\n  fragment@0 {\n    power-off-time-sec = <0x01>;\n  };\n};\n",
    }

    report = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    hi = report["highlights"]
    assert set(hi.keys()) == set(HIGHLIGHT_KEYS)
    assert hi["super_resized"] == 1
    assert hi["super_added"] == 1
    assert hi["super_removed"] == 0
    assert hi["apex_added"] == 1
    assert hi["apex_removed"] == 1

    func_keys = {r["key"] for r in report["properties"]["functional"]}
    meta_keys = {r["key"] for r in report["properties"]["metadata_only"]}
    assert "ro.build.uuid" in meta_keys and "ro.build.uuid" not in func_keys
    assert "ro.system.build.uuid" in meta_keys and "ro.system.build.uuid" not in func_keys
    assert "ro.facebook.partnerid" not in func_keys
    assert report["properties"]["cust_profiles"]["by_partition"]["mi_ext"]["files_removed"] == 2
    assert "power" in report["device_tree"]["blobs"]["dtbo_0"]["subsystems"]

    md = diff_firmware.render_diff_markdown(report, config)
    assert "2 regional cust/opcust *.prop profiles folded" in md
    assert "`mi_ext` (2 removed, 2 keys)" in md
    assert "1 property delta; subsystems: power)" in md
    assert "1 property deltas" not in md


def test_secondary_prop_files_disambiguated_in_markdown_table() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS1.0.7.0.UNEIDXM",
        build_date="2024-11-25",
        hyperos="1.0",
        security_patch="2024-11-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS2.0.6.0.VNEIDXM",
        build_date="2025-02-10",
        hyperos="2.0",
        security_patch="2024-12-01",
        anti_version="1",
        rollback_idx=0,
    )

    old_snap["partitions"]["odm"] = {
        "entries": {},
        "props": {
            "etc/build.prop": {"ro.vendor.odm_main": "a"},
            "etc/degas_jp_kd_build.prop": {"ro.product.odm.marketname": "Xiaomi 14T"},
        },
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }
    new_snap["partitions"]["odm"] = {
        "entries": {},
        "props": {
            "etc/build.prop": {"ro.vendor.odm_main": "b"},
            "etc/degas_jp_kd_build.prop": {"ro.product.odm.marketname": "degas"},
        },
        "packages": {},
        "elf": {},
        "vintf": [],
        "sepolicy": [],
        "kernel_modules": {},
        "texts": {},
    }
    old_snap["partitions"]["system"]["props"]["system/system_dlkm/etc/build.prop"] = {
        "ro.dlkm.old": "1"
    }

    report = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    func_keys = [r["key"] for r in report["properties"]["functional"]]
    assert func_keys.index("ro.vendor.odm_main") < func_keys.index("ro.product.odm.marketname")
    assert func_keys.index("ro.vendor.odm_main") < func_keys.index("ro.dlkm.old")

    md = diff_firmware.render_diff_markdown(report, config)
    assert "| `odm` | `ro.vendor.odm_main` | changed | `a` | `b` |" in md
    assert (
        "| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | "
        "`Xiaomi 14T` | `degas` |" in md
    )
    assert "| `system` (`system/system_dlkm/etc/build.prop`) | `ro.dlkm.old` | removed | `1` | - |" in md


def test_uncapped_json_lists_and_elf_symbol_diffs_and_v1_compat() -> None:
    config = load_config()
    old_snap = _make_snapshot(
        "OS3.0.6.0.WNEMIDC",
        build_date="2026-03-21",
        hyperos="3.0",
        security_patch="2026-02-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_snap = _make_snapshot(
        "OS3.0.304.0.WNEMIDC",
        build_date="2026-10-20",
        hyperos="3.1",
        security_patch="2026-10-01",
        anti_version="1",
        rollback_idx=0,
    )

    # 1) >75 modified files in vendor + >110 DT props + >110 SELinux contexts -> uncapped in diff.json.
    old_snap["partitions"]["vendor"] = {
        "entries": {},
        "props": {},
        "packages": {},
        "elf": {},
        "kernel_modules": {},
        "texts": {},
    }
    new_snap["partitions"]["vendor"] = {
        "entries": {},
        "props": {},
        "packages": {},
        "elf": {},
        "kernel_modules": {},
        "texts": {},
    }
    for i in range(75):
        rel = f"lib64/camera_blob_{i:02d}.so"
        old_snap["partitions"]["vendor"]["entries"][rel] = {"t": "f", "size": 1000, "sha256": f"o_{i}"}
        new_snap["partitions"]["vendor"]["entries"][rel] = {"t": "f", "size": 1024, "sha256": f"n_{i}"}
        old_snap["partitions"]["vendor"]["elf"][rel] = {
            "arch": "aarch64",
            "soname": f"camera_blob_{i:02d}.so",
            "needed": ["libc.so"],
            "build_id": f"bo_{i}",
            "symbols_extracted": True,
            "imports": ["malloc"],
            "exports": [f"sym_{i}"],
        }
        new_snap["partitions"]["vendor"]["elf"][rel] = {
            "arch": "aarch64",
            "soname": f"camera_blob_{i:02d}.so",
            "needed": ["libc.so"],
            "build_id": f"bn_{i}",
            "symbols_extracted": True,
            "imports": ["malloc", f"new_imp_{i}"] if i < 65 else ["malloc"],
            "exports": [f"sym_{i}", f"new_exp_{i}"] if i < 65 else [f"sym_{i}"],
        }

    # Explicit ABI removal + import addition test on primary camera blob.
    old_snap["partitions"]["vendor"]["elf"]["lib64/camera_blob_00.so"]["exports"] = [
        "cam_legacy_v1",
        "sym_0",
    ]
    new_snap["partitions"]["vendor"]["elf"]["lib64/camera_blob_00.so"]["exports"] = [
        "cam_open_v2",
        "sym_0",
    ]

    old_snap["device_tree"]["dtbo_0"] = {
        "sha256": "dt_a",
        "size_bytes": 100,
        "dts": "/dts-v1/;\n/ {\n  node {\n"
        + "\n".join(f"    p{i} = <0x{i:x}>;" for i in range(110))
        + "\n  };\n};\n",
    }
    new_snap["device_tree"]["dtbo_0"] = {
        "sha256": "dt_b",
        "size_bytes": 120,
        "dts": "/dts-v1/;\n/ {\n  node {\n"
        + "\n".join(f"    p{i} = <0x{i + 1:x}>;" for i in range(110))
        + "\n  };\n};\n",
    }

    old_snap["partitions"]["system"]["texts"]["etc/selinux/plat_file_contexts"] = "/a u:object_r:a:s0\n"
    new_snap["partitions"]["system"]["texts"]["etc/selinux/plat_file_contexts"] = "\n".join(
        f"/p{i} u:object_r:t{i}:s0" for i in range(115)
    )

    rep = diff_firmware.compute_diff_report(old_snap, new_snap, config)
    vnd_fs = rep["filesystem_by_partition"]["by_partition"]["vendor"]
    assert len(vnd_fs["primary_modified"]) == 75
    assert "primary_modified_sample" not in vnd_fs
    assert len(rep["device_tree"]["blobs"]["dtbo_0"]["props_changed"]) == 110
    assert len(rep["selinux"]["contexts_added"]) == 115
    assert len(rep["native_binaries"]["symbols_changed"]) == 65
    assert len(rep["native_binaries"]["rebuilt_same_abi"]) == 11
    assert rep["native_binaries"]["rebuilt_same_abi_count"] == 11

    sym0 = rep["native_binaries"]["symbols_changed"][0]
    assert sym0["path"] == "vendor/lib64/camera_blob_00.so"
    assert sym0["exports_removed"] == ["cam_legacy_v1"]
    assert sym0["exports_added"] == ["cam_open_v2"]
    assert sym0["imports_added"] == ["new_imp_0"]

    md = diff_firmware.render_diff_markdown(rep, config)
    assert "65 symbol ABI changed, 11 rebuilt" in md
    assert "-exports (1): `cam_legacy_v1`" in md
    assert "+imports (1): `new_imp_0`" in md
    assert "... and 5 more symbol-changed binaries in diff JSON" in md
    assert "native_binaries:symbols_changed_md_list" in rep["meta"]["truncated_sections"]
    assert "device_tree:dtbo_0" in rep["meta"]["truncated_sections"]
    assert "selinux:contexts_added" not in rep["meta"]["truncated_sections"]

    # 2) v1 snapshot (no symbols_extracted) vs v2 snapshot produces zero false-positive symbol diffs.
    old_v1 = _make_snapshot(
        "OS3.0.6.0.WNEMIDC",
        build_date="2026-03-21",
        hyperos="3.0",
        security_patch="2026-02-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_v2 = _make_snapshot(
        "OS3.0.304.0.WNEMIDC",
        build_date="2026-10-20",
        hyperos="3.1",
        security_patch="2026-10-01",
        anti_version="1",
        rollback_idx=0,
    )
    new_v2["partitions"]["system"]["elf"]["system/lib64/libcam.so"]["symbols_extracted"] = True
    new_v2["partitions"]["system"]["elf"]["system/lib64/libcam.so"]["exports"] = ["cam_fn"]
    rep_compat = diff_firmware.compute_diff_report(old_v1, new_v2, config)
    assert rep_compat["native_binaries"]["symbols_changed"] == []






