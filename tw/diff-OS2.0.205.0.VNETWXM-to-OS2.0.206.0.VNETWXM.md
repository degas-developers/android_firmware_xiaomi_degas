# Firmware Diff: `OS2.0.205.0.VNETWXM` -> `OS2.0.206.0.VNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| Build Date | 2025-10-15 | 2025-11-17 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-10-01 | 2025-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~20 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +1 / -0 / ~296 (15462 unchanged, 214 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64`)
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
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Tue Oct 14 19:32:52 UTC 2025
-ro.bootimage.build.date.utc=1760470372
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys
+ro.bootimage.build.date=Mon Nov 17 06:41:24 UTC 2025
+ro.bootimage.build.date.utc=1763361684
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.205.0.VNETWXM
+ro.bootimage.build.version.incremental=OS2.0.206.0.VNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `5be6f113da47` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `555f9156835c` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `5a8b7486dcdf` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `2b9b5ecf4a09` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `ca33b4e2982f` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `461d85812012` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `a71caf871479` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `f1d3dcf60a17` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `421bedcc484f` | - |
| `images/crclist.txt` | changed | 579 B | 581 B | +2 B | `7cda56982892` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `21484c3de82a` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `a0ef943abdca` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `b9f69c669fce` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `43654aa3512c` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `ebb38507e988` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `cbee9ad13dd4` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `90482ff0c501` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `487cff3911f7` | `54beb40f6_202510141937` -> `54beb40f6_202511170646` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `5aa932919f81` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `5036f5710979` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `44b5b98b6a56` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | -1.6 KiB | `266c18e9c7a7` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `b207c2ab72d7` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `ad1eaecd85dd` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `c7e94309d84e` | `20251014-193742` -> `20251117-064605` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `f0f350969464` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `cf81a63a5a69` | - |
| `images/sparsecrclist.txt` | changed | 757 B | 754 B | -3 B | `1ba1359f66e1` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `96948fc32d1f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `9ad1e6a50ca9` | - |
| `images/super.img` | changed | 7.49 GiB | 7.49 GiB | -404.0 KiB | `e71deedc1fcd` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `c819dbf4e006` | - |
| `images/userdata.img` | changed | 515.34 MiB | 515.34 MiB | 0 B | `f87fc7f4df1d` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `9e09a800f5b3` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `a11c97b7a491` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8cf7781fc263` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `ab48a451c650` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `a152f4212805` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `26c841c67bdb` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x47a9131f
-init_boot_a 0x2d8c6a73
-mcupm_a 0xda62a192
-mcf_ota_a 0xbb6cadb0
-gz_a 0xb7326f1
-spmfw_a 0xe5e9fa5a
-mvpu_algo_a 0x709cd1be
-pi_img_a 0x2215fd95
-connsys_bt_a 0xac9a7a2a
-connsys_gnss_a 0xa3fe3f28
-vbmeta_vendor_a 0xff3e2da8
-connsys_wifi_a 0x32dcb35a
-preloader2 0xe477af78
-dtbo_a 0xa38dba05
-gpueb_a 0xd2cf8c5c
-vbmeta_a 0x7653677a
-scp_a 0x8ee5faa7
-boot_a 0xd49ccaeb
-preloader1 0xe477af78
-lk_a 0xb15e0823
-ccu_a 0x84539421
-vcp_a 0xc8c89ed4
-apusys_a 0x5aec2326
-dpm_a 0x55caddb5
-sspm_a 0x7be6bfec
-tee_a 0x3757be99
-vbmeta_system_a 0x21ef674d
-logo_a 0xcc66114
+vendor_boot_a 0xaff30dc1
+init_boot_a 0x62b62fe0
+mcupm_a 0xcb1a4fcf
+mcf_ota_a 0xe0ac1829
+gz_a 0xf4bc2437
+spmfw_a 0xebe8a816
+mvpu_algo_a 0xb1181f48
+pi_img_a 0xcd472d09
+connsys_bt_a 0x8d18efa4
+connsys_gnss_a 0x151e58a1
+vbmeta_vendor_a 0x4664afe1
+connsys_wifi_a 0x908285f4
+preloader2 0xe520fa7a
+dtbo_a 0x55d7e1ef
+gpueb_a 0x23ebb86c
+vbmeta_a 0xcdfdae6b
+scp_a 0x3b1a5d6e
+boot_a 0x18aafd89
+preloader1 0xe520fa7a
+lk_a 0x2d84d1b7
+ccu_a 0x312f101f
+vcp_a 0x3c768a76
+apusys_a 0x633eb039
+dpm_a 0x7e0cdc26
+sspm_a 0x26189d93
+tee_a 0x6f678bd6
+vbmeta_system_a 0xbb21314a
+logo_a 0x7a9193f0
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0x2d996169 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x9368551f 0xc0f7b9ed 0x866d1a4e 0x32da749e 0x5acf4e01 0xaad70a21 0x614956df 0xfac68d8f 0xdd01bc9d 0x46cc7399 0xd9b2e33 0x45c62f5b 0x87e2bb8c 0x8fbe2ced 0x4faeadf8 0xd118fe42 0x87f30b97 0x1644e56 0xcb108f5f 0x48f92d5f 0xd91fdf41 0x463f7116 0xe488683 0xe6aa1d06 0xe9a8b968 0xff7626d5 0x3ae5b024 0xc2b1b6af 0x7f6bbfbf 0x19af01c9 0xc2bc8edf 0xa9223762 0xa1e10d95 0x416960b3 0xdc63d870 0xdd2ec65b 0x4df79e0a 0xeb016298 0xd94f177f 0x6d6dba39 0x7e95649f 0x7aa4533a 0x17461ec9 0xf66aad21 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0x969459d 0x7b647927 0x3c1f389d 0xc53ecb26 0xa53b0b83 0x8c74b264 0x32c0d159
-userdata 5 0xd7ed8b48 0x79295f72 0x8947d692 0x9d42b162 0x990a046f
+super 61 0x9f7d18da 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x2d5cad5 0x3676abf3 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x2dd99c5f 0x71a66a3e 0x92db2574 0xdc6e649d 0x7687b7b2 0xb04e4049 0xe1ddff20 0x46a61cfe 0x1112efd5 0xc6d83415 0x9ed40b1f 0xc18ea3e5 0xf118e5d9 0xba9d79d0 0xb72a8276 0x1d534f82 0x165d25c4 0x86317e3d 0x90f0cad5 0xd115dde0 0xec302940 0x11aae58 0x67ba80f7 0x79e66377 0x9dfbf74 0x450ba4f 0xe8fa5a4 0xe40f6a98 0x2148d765 0xd6a4401c 0x3f4cedc4 0x1fd5c8e0 0x1b86fa
+userdata 5 0xf284bcff 0x79295f72 0x8947d692 0x9d42b162 0x990a046f
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 611.07 MiB | 611.18 MiB | +116.0 KiB | 125 -> 126 |
| `odm` | `main_a` | unchanged | 887.49 MiB | 887.49 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 2.99 GiB | -520.0 KiB | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.15 MiB | 782.14 MiB | -8.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 697.09 MiB | 697.09 MiB | +4.0 KiB | 2408 -> 2408 |
| `vendor` | `main_a` | unchanged | 1.59 GiB | 1.59 GiB | 0 B | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.16 MiB | 17.15 MiB | -4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.204.0.VNETWXM` | `OS2.0.205.0.VNETWXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `system` | `ro.build.version.security_patch` | changed | `2025-10-01` | `2025-11-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-10-01` | `2025-11-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Oct 14 19:32:52 UTC 2025` | `Mon Nov 17 06:41:24 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1760470372` | `1763361684` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Oct 14 19:32:52 UTC 2025` | `Mon Nov 17 06:41:24 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1760470372` | `1763361684` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `product` | `ro.product.build.date` | `Wed Oct 15 03:35:24 CST 2025` | `Mon Nov 17 14:44:05 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1760470524` | `1763361845` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `system` | `ro.build.date` | `Wed Oct 15 03:35:07 CST 2025` | `Mon Nov 17 14:43:46 CST 2025` |
| `system` | `ro.build.date.utc` | `1760470507` | `1763361826` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNETWXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-820736-tkf35-drdgq-18wwh` | `pangu-build-component-system-353469-r4hds-m6pg1-lzq2l` |
| `system` | `ro.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `system` | `ro.system.build.date` | `Wed Oct 15 03:35:07 CST 2025` | `Mon Nov 17 14:43:46 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1760470507` | `1763361826` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Oct 14 19:32:52 UTC 2025` | `Mon Nov 17 06:41:24 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1760470372` | `1763361684` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Oct 15 03:35:07 CST 2025` | `Mon Nov 17 14:43:46 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1760470507` | `1763361826` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Oct 14 19:32:52 UTC 2025` | `Mon Nov 17 06:41:24 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1760470372` | `1763361684` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Oct 14 19:32:52 UTC 2025` | `Mon Nov 17 06:41:24 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1760470372` | `1763361684` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~22)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | -8.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.2.22` -> `6.2.24` | +219.8 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.3-gn` -> `14.39.0.6-gn` | -12.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.1` -> `16.14.2` | +52.1 KiB |
| apk | `com.android.thememanager` | updated | `2.7.8.31-global` -> `2.7.9.15-global` | +3.92 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.56` -> `3.1.0.60` | -15.5 KiB |
| apk | `com.milink.service` | updated | `16.1.6.9.2508221852` -> `16.1.7.0.2509111903-global` | +49.4 KiB |
| apk | `com.miui.accessibility` | updated | `V0.6.6.GL` -> `V0.6.7.GL` | +4.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11735-10030227` -> `RELEASE-5.39.40.11770-11031659` | +12.0 KiB |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250821` -> `15-3.0-2-20251027` | +10.0 KiB |
| apk | `com.miui.msa.global` | updated | `2024.01.02.00-release` -> `2025.09.19.00-release` | +78.1 KiB |
| apk | `com.miui.notes` | updated | `1.3.1.3` -> `1.3.2.7` | +2.37 MiB |
| apk | `com.miui.player` | updated | `9.24.05.091817i` -> `9.27.02.103122i` | -6.71 MiB |
| apk | `com.miui.securitycore` | updated | `2.4.1-2-250826` -> `2.4.4-2-251014` | +50.6 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.6.0` -> `G-16.0.6.1` | +73.2 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.6.1.60` -> `5.8.1.60` | +2.00 MiB |
| apk | `com.xiaomi.barrage` | updated | `1.1.9` -> `1.1.12` | -93.2 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.2.146.10` -> `4.2.203.10` | +69.1 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.5.18.0` -> `16.0.5.44.0` | -1.8 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | -12.0 KiB |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 16 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 5 | 120 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 37 | 1634 | 20 |
| `system` | 0 | 0 | 163 | 3849 | 158 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 40 | 2368 | 36 |
| `vendor` | 0 | 0 | 24 | 6017 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
