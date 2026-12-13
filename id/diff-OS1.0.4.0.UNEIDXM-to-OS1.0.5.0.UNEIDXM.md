# Firmware Diff: `OS1.0.4.0.UNEIDXM` -> `OS1.0.5.0.UNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.4.0.UNEIDXM` | `OS1.0.5.0.UNEIDXM` |
| Build Date | 2024-09-20 | 2024-10-25 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-09-01 | 2024-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (43 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~48 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +10 / -10 / ~664 (13225 unchanged, 448 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~9 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~16 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 16 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/drm_dma_helper.ko`
- Changed: `vendor_boot/lib/modules/industrialio-triggered-buffer.ko`
- Changed: `vendor_boot/lib/modules/mediatek-drm.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml-mt6897.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_boot/lib/modules/syscon-reboot-mode.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/syscon-reboot-mode.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

</details>

<details>
<summary>Ramdisk config diffs (1 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Fri Sep 20 11:12:18 UTC 2024
-ro.bootimage.build.date.utc=1726830738
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys
+ro.bootimage.build.date=Fri Oct 25 11:59:27 UTC 2024
+ro.bootimage.build.date.utc=1729857567
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.4.0.UNEIDXM
+ro.bootimage.build.version.incremental=V816.0.5.0.UNEIDXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `334c5674c8fe` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `ae76c4e400af` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `95ea9af5f268` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b35ddb7f8be3` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `7cc48b43304c` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `892e71dede1b` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `e141ad28a9f4` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8643e066e1d7` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `29e658fb5824` | - |
| `images/crclist.txt` | changed | 578 B | 580 B | +2 B | `2b4468dd7f5e` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `631e3eed43dd` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `8f4c0fdc2d41` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `f584993c5243` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `5f8366a57aee` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `dc5876a01253` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `f9dda71c26ef` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `d7595ba83720` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `e51906833c4a` | `b2c0c7d76_202409201117` -> `b2c0c7d76_202410251204` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `8c1b883fc661` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `df98cc52d264` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `28955a6e1f2f` | - |
| `images/modem.img` | changed | 87.28 MiB | 87.30 MiB | +18.8 KiB | `3e23a8888e1d` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `d6636da63c8e` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `85acd8545632` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `c55de8114f9d` | `20240920-111721` -> `20241025-120438` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `4ce2c5a11387` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `9a89cf6d1356` | - |
| `images/sparsecrclist.txt` | changed | 760 B | 759 B | -1 B | `74a035fbb1b5` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `86f69af7422b` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `d5418ac5bad8` | - |
| `images/super.img` | changed | 7.14 GiB | 7.16 GiB | +17.16 MiB | `58003ae5c527` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `a06ed68603df` | - |
| `images/userdata.img` | changed | 934.52 MiB | 934.52 MiB | 0 B | `151e2b1dd1fe` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `6bdb624422b2` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `2c5ec157c3c7` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f0c9979afc3b` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `15a5339e3382` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8b3643a29ca7` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `28067496352e` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x334081e9
-init_boot_a 0x9cf0c960
-mcupm_a 0x2aff16
-mcf_ota_a 0xa9e11436
-gz_a 0x79b99b61
-spmfw_a 0x1def2ba6
-mvpu_algo_a 0x8cc5b5aa
-pi_img_a 0xd38f932b
-connsys_bt_a 0x5b93dafb
-connsys_gnss_a 0x7fd890a6
-vbmeta_vendor_a 0x2cef5801
-connsys_wifi_a 0x95cf4728
-preloader2 0xbd384434
-dtbo_a 0x7cb14250
-gpueb_a 0x1322bb94
-vbmeta_a 0xb85d58b4
-scp_a 0x9c4c87ce
-boot_a 0x8f50a9a1
-preloader1 0xbd384434
-lk_a 0x2e4d6a4
-ccu_a 0x8e24ed3e
-vcp_a 0x9da01032
-apusys_a 0x3fce1745
-dpm_a 0xf65860e9
-sspm_a 0xeb6be85e
-tee_a 0xe1efe190
-vbmeta_system_a 0x7dc75bb7
-logo_a 0xe6940f2d
+vendor_boot_a 0xaa96ac02
+init_boot_a 0xd75c058e
+mcupm_a 0x6ce4cbb3
+mcf_ota_a 0x6334549e
+gz_a 0x56877e12
+spmfw_a 0xdc2353c3
+mvpu_algo_a 0x9a1862dc
+pi_img_a 0x84d7f29b
+connsys_bt_a 0xdaa43c7d
+connsys_gnss_a 0x3607ac0e
+vbmeta_vendor_a 0x1186272
+connsys_wifi_a 0x617e0a69
+preloader2 0xdf1eb27d
+dtbo_a 0x6da66d38
+gpueb_a 0xd6d624fe
+vbmeta_a 0xf1788d54
+scp_a 0x2ed3645e
+boot_a 0xe8b2b57c
+preloader1 0xdf1eb27d
+lk_a 0xd11625ec
+ccu_a 0xc6ed669c
+vcp_a 0xabced3f6
+apusys_a 0xd24212be
+dpm_a 0x51d0d82d
+sspm_a 0x417dfef9
+tee_a 0xa7f49945
+vbmeta_system_a 0x6feeea95
+logo_a 0x89dc4891
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 58 0x4449361e 0x9ef6c783 0xf7e85a52 0xf0837094 0x1fc3ba5f 0x68e756d9 0x22be5657 0x6075d9cf 0x18a10d79 0x4cf022a1 0xf457e8a1 0x87b20254 0x591d6a27 0x5ddd6635 0x293dc858 0x65f4a9b4 0x13e58219 0xa49a9f17 0xf9574055 0xd5248c6f 0x7240fd59 0xdb3cb40b 0x31ffcd32 0xf2ba8216 0x81fd9d07 0x97faa9ab 0x789121ec 0x5f9bb17a 0x41df2a5a 0xf685edf4 0x9de93959 0xdf9cdea9 0x83cc752d 0x388f998a 0xaf34f6cf 0x387078c1 0xb5995f31 0x50759c37 0xab0527c7 0x504772fe 0xe0643cab 0xcf001779 0x9c853ac 0xbaf45fea 0xbcf4ff11 0xa7ed2112 0x87c3a07d 0x51a12b64 0x22d08ce2 0x14766bbf 0x21149239 0x2b83ac38 0x1cfbdb7a 0xbf604966 0x83c2d7e1 0xf885a081 0x3305c7f6 0xd8d31847
-userdata 8 0xd7a147c7 0x8fe56cb0 0xe6b8a511 0xf1ebf152 0x49563f98 0xd179063b 0xe1b6d6d7 0xc9999a7b
+super 58 0x6eaf56a7 0x96d36285 0x6fab8e33 0x499abe55 0xb29fb470 0x26633f5b 0x4569f6c4 0x6aed943a 0x215a1dc5 0x75bb4b25 0x207e04ea 0x2ad166cf 0x3c55af19 0x16255402 0x99fd7c66 0x1a5d912c 0x62af0114 0x6399714b 0x29190a1e 0x9fd3d36f 0xa6529ce9 0x170325a7 0xbc48d709 0xa34cb24 0x1332e89b 0x30338e21 0x1dc8a363 0xfc1e201d 0x1ae5b204 0xb439928b 0x3f9e106c 0x332c4cc9 0x8076df40 0x2adbf17c 0x63a4936 0xbb2c404b 0x8a91fc76 0xa20fa431 0xe071dd53 0x530eb04f 0xe615fb8b 0xf4182e82 0x789508d4 0xc6bc096c 0x5adacb2a 0x25a12180 0xb7ef24b1 0x2b8037b0 0x477158dd 0x2462dd29 0xbfb15cf7 0xe77e5cf3 0xa2cddc59 0xae67fca9 0x4eaa9f81 0xddc6d9d8 0x4770476b 0x49ca1323
+userdata 8 0x86a06c31 0x8fe56cb0 0x9faa49de 0xf1ebf152 0xcda19574 0x3c1a3db4 0xe1b6d6d7 0xee8ac588
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 786.88 MiB | 789.07 MiB | +2.19 MiB | 132 -> 132 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.75 GiB | 2.76 GiB | +14.95 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.60 MiB | 664.65 MiB | +48.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.95 MiB | 521.02 MiB | +68.0 KiB | 1651 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.02 MiB | 16.97 MiB | -44.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.4.0.UNEIDXM` | `OS1.0.5.0.UNEIDXM` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202406` | `14_202408` |
| `system` | `ro.build.version.security_patch` | changed | `2024-09-01` | `2024-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-08-01` | `2024-10-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Sep 20 11:12:18 UTC 2024` | `Fri Oct 25 11:59:27 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1726830738` | `1729857567` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Sep 20 11:12:18 UTC 2024` | `Fri Oct 25 11:59:27 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1726830738` | `1729857567` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `product` | `ro.product.build.date` | `Fri Sep 20 11:11:40 UTC 2024` | `Fri Oct 25 11:54:17 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1726830700` | `1729857257` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `system` | `ro.build.date` | `Fri Sep 20 11:11:38 UTC 2024` | `Fri Oct 25 11:54:16 UTC 2024` |
| `system` | `ro.build.date.utc` | `1726830698` | `1729857256` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.4.0.UNEIDXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.5.0.UNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-335406-sdhgz-lqvfz-v2ft8` | `pangu-build-component-system-285524-f875v-7j7zs-wrs9w` |
| `system` | `ro.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `system` | `ro.system.build.date` | `Fri Sep 20 11:11:38 UTC 2024` | `Fri Oct 25 11:54:16 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1726830698` | `1729857256` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Sep 20 11:12:18 UTC 2024` | `Fri Oct 25 11:59:27 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1726830738` | `1729857567` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Sep 20 11:11:38 UTC 2024` | `Fri Oct 25 11:54:16 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1726830698` | `1729857256` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Sep 20 11:12:18 UTC 2024` | `Fri Oct 25 11:59:27 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1726830738` | `1729857567` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Sep 20 11:12:18 UTC 2024` | `Fri Oct 25 11:59:27 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1726830738` | `1729857567` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Sep 20 11:11:38 UTC 2024` | `Fri Oct 25 11:54:16 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1726830698` | `1729857256` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.4.0.UNEIDXM` | `V816.0.5.0.UNEIDXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~51)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342112000` -> `342410000` | +60.0 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.6.6R` -> `6.8.4R` | -2.38 MiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.626720042` -> `1.0.667532867` | +262.5 KiB |
| apk | `com.google.android.contacts` | updated | `4.22.37.586680692` -> `4.39.53.668481974` | +1.16 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.4-gn` -> `14.17.0.3-gn` | +6.29 MiB |
| apk | `com.miui.videoplayer` | updated | `2024081300(MiVideo-GROM)` -> `2024092501(MiVideo-GROM)` | +209.8 KiB |
| apk | `com.xiaomi.calendar` | updated | `15.2.1` -> `15.2.3` | -131.7 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.7` -> `13.2204.8` | -863.4 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.deskclock` | updated | `15.31.0` -> `15.36.0` | +16.2 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.thememanager` | updated | `2.3.7.16-global` -> `2.6.1.19-global` | +93.7 KiB |
| apk | `com.android.updater` | updated | `8.5.9` -> `8.6.4` | +20.1 KiB |
| apk | `com.google.android.apps.turbo` | updated | `1.26.0.539008430.release` -> `1.27.0.633116649.android` | +1.05 MiB |
| apk | `com.google.android.configupdater` | updated | `14-11666125` -> `14-11896256` | 0 B |
| apk | `com.google.android.gms` | updated | `24.15.18 (190400-627556096)` -> `24.28.35 (190400-657754416)` | +9.46 MiB |
| apk | `com.google.android.partnersetup` | updated | `100.625721766` -> `100.642292252` | +8.2 KiB |
| apk | `com.google.android.syncadapters.calendar` | updated | `2022.30.2-463576837-release` -> `2024.14.0-622676295-release` | +512.8 KiB |
| apk | `com.google.android.youtube` | updated | `19.17.34` -> `19.20.33` | +8.34 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-230637` -> `V1-230648` | +268.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.15` -> `3.1.0.20` | 0 B |
| apk | `com.mi.healthglobal` | updated | `1.0.17.0` -> `1.0.18.0` | 0 B |
| apk | `com.miui.accessibility` | updated | `V0.3.1.00.GL` -> `V0.3.2.00.GL` | +1 B |
| apk | `com.miui.backup` | updated | `6.5.2.6` -> `6.5.3.0` | +44.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8358-09141131` -> `RELEASE-4.39.14.8360-10111041` | -4.0 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.0.30` -> `1.12.0.0.35` | 0 B |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | -1.4 KiB |
| apk | `com.miui.miwallpaper` | updated | `3.5.0-ALPHA-09121409` -> `3.5.1-ALPHA-10141444` | -148 B |
| apk | `com.miui.notes` | updated | `7.5.9` -> `7.7.7` | -204.1 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.75-240801.1.1` -> `9.11.77-241015.1.1` | +102.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.5-240830.1.1` -> `9.3.4-241022.1.1` | +569.2 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +148.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `miui.systemui.plugin` | updated | `15.0.4.25.0` -> `15.0.4.54.0` | +156.4 KiB |
| apk | `com.android.htmlviewer` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `14` -> `14` | +52.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk` | updated | `14` -> `14` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +17.1 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +112.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.wdstechnology.android.kryten` | updated | `1.0.0` -> `1.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 2 symbol ABI changed, 26 rebuilt)</summary>

- Dependencies changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +libmtkcam.atmseventmgr.so
- Symbols changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +imports (2): `_ZN5NSCam12ATMsEventMgr11getInstanceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_devicemgr.so`: +imports (1): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`; -imports (1): `strcmp`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 4 | 8 | 120 | 0 |
| `odm` | 0 | 0 | 97 | 956 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 116 | 1540 | 82 |
| `system` | 6 | 6 | 280 | 2772 | 261 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 119 | 1532 | 105 |
| `vendor` | 0 | 0 | 32 | 5992 | 0 |
| `vendor_dlkm` | 0 | 0 | 10 | 239 | 0 |
