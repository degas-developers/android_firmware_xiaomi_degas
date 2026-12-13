# Firmware Diff: `OS3.0.304.0.WNEIDXM` -> `OS3.0.305.0.WNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| Build Date | 2026-07-10 | 2026-09-28 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-07-01 | 2026-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~14 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +1 / -0 / ~1087 (15677 unchanged, 914 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~3 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.157-android14-11-g817c5bb85e20 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

</details>

<details>
<summary>Ramdisk config diffs (1 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -9,11 +9,11 @@
 ro.product.bootimage.name=missi
 ro.product.exaid.supported=false
-ro.bootimage.build.date=Fri Jul 10 13:58:10 CST 2026
-ro.bootimage.build.date.utc=1783663090
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEIDXM:user/release-keys
+ro.bootimage.build.date=Mon Sep 28 14:45:33 CST 2026
+ro.bootimage.build.date.utc=1790577933
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEIDXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.304.0.WNEIDXM
+ro.bootimage.build.version.incremental=OS3.0.305.0.WNEIDXM
 ro.bootimage.build.version.release=16
 ro.bootimage.build.version.release_or_codename=16
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `7f370033771d` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `1b58a575dff4` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `c4f1b533260d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `987083ec3bcb` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `5eda57806557` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `c72633d5c269` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `cc9da8de964a` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `52df35700f5e` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `9e4db195e941` | - |
| `images/crclist.txt` | changed | 578 B | 579 B | +1 B | `3aec5ff9e7ba` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `6adad1eeb6c9` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1b1a2ac1e3b2` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `65d37b4cff29` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `2aacd48ff9a3` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `bce8a1cf17e5` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `9ee2754586c7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `9f71758d83f8` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `9857bbac5204` | `84c6ff760_202607100559` -> `84c6ff760_202609280647` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `231128753c86` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `026f7eee0329` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `010540998664` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.35 MiB | +54.8 KiB | `1a18df1ddbb6` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35_2026` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39_2026` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `1a31534c68cc` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `734cd21e0792` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `65460a6f7c24` | `20260710-055910` -> `20260928-064716` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `18fa4e90364a` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `d6107fe884c6` | - |
| `images/sparsecrclist.txt` | changed | 855 B | 857 B | +2 B | `6e09991d74ab` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `d67e086b10bf` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `9118ff16cece` | - |
| `images/super.img` | changed | 8.24 GiB | 8.25 GiB | +5.14 MiB | `4a37aa7dcf50` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `734216129090` | - |
| `images/userdata.img` | changed | 916.51 MiB | 916.51 MiB | 0 B | `d100f3555e50` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `475313f8a382` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e15b24ba2b27` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9d4d317bcb1d` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `718507980bd1` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1e657e05be96` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `40b1ac145e9d` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x2cab2e30
-init_boot_a 0xc093bed5
-mcupm_a 0x4677e28f
-mcf_ota_a 0xecf70eeb
-gz_a 0xe6289545
-spmfw_a 0xd3ebec32
-mvpu_algo_a 0x3ab89c70
-pi_img_a 0xe0bcb68
-connsys_bt_a 0xa5b0e10e
-connsys_gnss_a 0xb01d4d98
-vbmeta_vendor_a 0xa1910f87
-connsys_wifi_a 0x53ccb81c
-preloader2 0xcde6bb05
-dtbo_a 0x6fd1a20a
-gpueb_a 0xbde5e3cc
-vbmeta_a 0xc83139f6
-scp_a 0x3ac84bb5
-boot_a 0xe1bceef5
-preloader1 0xcde6bb05
-lk_a 0x34d4c3f5
-ccu_a 0x481e04d
-vcp_a 0xbd34095e
-apusys_a 0x837e098b
-dpm_a 0x59407ce
-sspm_a 0x59394bef
-tee_a 0xacd8fade
-vbmeta_system_a 0xc9b2576e
-logo_a 0x847592e2
+vendor_boot_a 0xf708079c
+init_boot_a 0x289b7901
+mcupm_a 0xba76a1
+mcf_ota_a 0x63089332
+gz_a 0x87381152
+spmfw_a 0x2ddea297
+mvpu_algo_a 0x7e638ae4
+pi_img_a 0x3f9e21cd
+connsys_bt_a 0x99c5d7d8
+connsys_gnss_a 0xd3869b69
+vbmeta_vendor_a 0xef840617
+connsys_wifi_a 0x29eb63e1
+preloader2 0xbd10bf54
+dtbo_a 0x7e2bb6eb
+gpueb_a 0x4368aa19
+vbmeta_a 0xb7b5477c
+scp_a 0xff41d046
+boot_a 0x610fedbc
+preloader1 0xbd10bf54
+lk_a 0x6cec6109
+ccu_a 0x2b5c8be8
+vcp_a 0x7e1d20f2
+apusys_a 0xe65ede9e
+dpm_a 0x65ef9dd5
+sspm_a 0x7257c865
+tee_a 0x9b696a5a
+vbmeta_system_a 0x6fb38bdc
+logo_a 0xb29997b2
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0xe0a6d0f4 0x80471780 0x12e95cd6 0x7f6af5c5 0x40b78aa9 0x84e805d1 0x85a82b77 0x64a47204 0xf8f26ffd 0x76a44f2 0xa528077 0xd7561593 0xeeec88bb 0x851e0541 0x82d6a7e3 0xb87228ce 0x2bcaa0d6 0x5219126a 0x54940cfd 0xea09cc7c 0xe9d03348 0xa8000be6 0x9d075e0a 0x23364084 0x56739a89 0x10d30417 0x5d917daf 0xb282e3b7 0x4520b507 0x99206e46 0x96e1d5e2 0xdbd871d0 0xf44b5d58 0x1b371248 0x9c729297 0x138df25d 0x3f7a0522 0x55fb442 0xbe419152 0x995703a 0x72898ca1 0x4d75afd4 0xc5334839 0x61db4c9f 0x4d586e8e 0xa97cef44 0xc6204571 0xfdc656ac 0xfe693cbf 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0xa5b8f493 0x287cf738 0x1a0e7f8a 0x2e5fd772 0x145ffc39 0x12f29203 0x4f5f4fe8 0xa6914475 0x8b7b916d 0x76ee918 0x163b0c00 0x275eadd0 0x97b469f8 0x947c5211
-userdata 8 0xae67b0d6 0x48fce8d9 0x39f33cce 0xc0aaeea0 0xf79ca94c 0xf9b87176 0xfb6c291d 0x116472b7
+super 67 0x1b55d080 0x80471780 0x12e95cd6 0x6531fc0 0x40b78aa9 0x84e805d1 0xa4b20dc0 0xc8b3720d 0x715d86d1 0xdf1a1564 0x36dc1c8f 0x5a4b614d 0x3e458ecf 0x2518ceb6 0x1c2bb4c0 0xe4f02a03 0xe163e554 0x23d621e1 0x7205a24d 0x3d6f2ccc 0xac34bc06 0x5145ddf2 0xc086b567 0xf0129829 0x8a758576 0x16a170df 0x7f659d1b 0xcb992af2 0x8108b792 0x25f24974 0xdc900c84 0xf32bbb94 0x791e6b11 0xec80047c 0x2884e5d7 0x28e9fe1e 0x39a5d867 0xcf477489 0x258de1c2 0xc2571d66 0x3e1f78ec 0xf0ecffd 0xed5d6360 0xe4b86850 0x58c06ce4 0x7f974e31 0xec68cc6 0x10976034 0xd28b285d 0x35a82239 0x5d057410 0x50d20654 0x8154a748 0x70587684 0xb96f271a 0x1e45e44e 0x910b4e8f 0xd528014b 0x4003deee 0xca38a91b 0x6bf90c5b 0x32f274e0 0x571bb65a 0xccbf3fbf 0xe070d5ca 0xd2f4b628 0xfb0ecedd
+userdata 8 0xf9b84bf4 0x48fce8d9 0x39f33cce 0xc0aaeea0 0xf79ca94c 0xf9b87176 0xfb6c291d 0x116472b7
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 901.96 MiB | 901.96 MiB | 0 B | 234 -> 235 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.18 GiB | 3.18 GiB | +5.17 MiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 839.62 MiB | 839.61 MiB | -4.0 KiB | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.13 MiB | 7.13 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | -4.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -8.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | -4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.304.0.WNEIDXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `system` | `ro.build.version.security_patch` | changed | `2026-07-01` | `2026-09-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-02-01` | `2026-08-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Jul 10 05:54:13 UTC 2026` | `Mon Sep 28 06:41:13 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1783662853` | `1790577673` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Jul 10 05:54:13 UTC 2026` | `Mon Sep 28 06:41:13 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1783662853` | `1790577673` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `product` | `ro.product.build.date` | `Fri Jul 10 13:58:57 CST 2026` | `Mon Sep 28 14:46:20 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1783663137` | `1790577980` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `system` | `ro.build.date` | `Fri Jul 10 13:58:10 CST 2026` | `Mon Sep 28 14:45:33 CST 2026` |
| `system` | `ro.build.date.utc` | `1783663090` | `1790577933` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.304.0.WNEIDXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.305.0.WNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1203685-sfb0g-pqptm-9kqgv` | `pangu-build-component-system-1315593-138vs-gg60f-pnmjj` |
| `system` | `ro.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `system` | `ro.system.build.date` | `Fri Jul 10 13:58:10 CST 2026` | `Mon Sep 28 14:45:33 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1783663090` | `1790577933` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Jul 10 05:54:13 UTC 2026` | `Mon Sep 28 06:41:13 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1783662853` | `1790577673` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Jul 10 13:58:10 CST 2026` | `Mon Sep 28 14:45:33 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1783663090` | `1790577933` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Jul 10 05:54:13 UTC 2026` | `Mon Sep 28 06:41:13 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1783662853` | `1790577673` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Jul 10 05:54:13 UTC 2026` | `Mon Sep 28 06:41:13 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1783662853` | `1790577673` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.304.0.WNEIDXM` | `OS3.0.305.0.WNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEIDXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- System features: +1 / -0 (+`com.google.android.feature.qsb_at_bottom`)
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24888 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~17)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | -8.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | -8.0 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | -876 B |
| apk | `com.xiaomi.aicr` | updated | `3.17.3` -> `3.63.2` | +7.40 MiB |
| apk | `miui.systemui.plugin` | updated | `17.1.5.4.0` -> `17.1.5.51.0` | -1.6 KiB |
| apk | `com.android.phone` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.telephony` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 89 rebuilt)</summary>

- Symbols changed `system_ext/lib64/libhyper_os_aidl.dylib.so`: -exports (25): `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE14reserve_rehashNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE7reserveNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_8DebugMap7entriesRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlERINtNtB18_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtNtCs9ayzTb0J3Pg_3std11collections4hash3map4IterB13_B1J_EEB2d_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner13drop_elementsTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1f_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2j_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner16drop_inner_tableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1i_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENtNtB1i_5alloc6GlobalEB2m_`, `_RINvMsi_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_12RawIterRangeTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB10_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE9next_implKb0_EB24_`, `_RINvYNtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateNtNtCsfFOaid8y7no_4core4hash11BuildHasher8hash_oneRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEECs1i9ydcgvz0_13hyper_os_aidl`, `_RNvMNtCskdRUI4vCKvA_9hashbrown11rustc_entryINtNtB4_3map7HashMapTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB14_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoENtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE11rustc_entryB28_` (+17 more in diff JSON); +exports (43): `_RINvMs5_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel5writeRINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2n_`, `_RINvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_9DebugList7entriesRINtNtCsbT0JEzhv6Ol_5alloc4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtBa_5slice4iter4IterB14_EEB1O_`, `_RINvMs8_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel4readINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2l_`, `_RINvMs_NtCsbT0JEzhv6Ol_5alloc3vecINtB5_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE11resize_withNvYBF_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEB1t_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters3map3MapINtNtNtBL_5slice4iter4IterINtNtB8_4sync3ArcB1i_EENCNvMs7_NtNtNtNtB1s_3ext7android6widget16remote_views_extNtB4C_20ApplicationInfoCache15write_to_parcel0EEB1u_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters4take4TakeINtNtNtB3g_7sources11repeat_with10RepeatWithNvYBG_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEEEB1u_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect13needs_reallocINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtB6_4sync3ArcB1D_EEB1P_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect18from_iter_in_placeINtNtNtNtCsfFOaid8y7no_4core4iter8adapters10filter_map9FilterMapINtNtB4_9into_iter8IntoIterINtNtB1f_6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENCNvMs7_NtNtNtNtB36_3ext7android6widget16remote_views_extNtB4F_20ApplicationInfoCache16read_from_parcels_0EINtNtB6_4sync3ArcB2W_EEB38_` (+35 more in diff JSON)
- Symbols changed `system/system/bin/dumpsys`: +imports (2): `__write_chk`, `fcntl`; -imports (1): `_ZN7android4base10WriteFullyENS0_11borrowed_fdEPKvm`
- Symbols changed `system_ext/lib64/libhyper_os_appwidget_private.dylib.so`: +imports (1): `_RNvMs7_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache17update_and_get_id`; -imports (1): `_RNvMs8_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache3put`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 4 | 230 | 0 |
| `odm` | 0 | 0 | 20 | 1161 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 78 | 1765 | 68 |
| `system` | 0 | 0 | 579 | 3646 | 540 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 379 | 2517 | 306 |
| `vendor` | 0 | 0 | 19 | 6037 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
