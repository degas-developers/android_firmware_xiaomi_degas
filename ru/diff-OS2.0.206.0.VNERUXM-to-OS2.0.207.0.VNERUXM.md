# Firmware Diff: `OS2.0.206.0.VNERUXM` -> `OS2.0.207.0.VNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| Build Date | 2025-11-17 | 2025-12-18 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-11-01 | 2025-12-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 2 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~926 (14829 unchanged, 826 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Mon Nov 17 06:36:37 UTC 2025
-ro.bootimage.build.date.utc=1763361397
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys
+ro.bootimage.build.date=Thu Dec 18 08:46:14 UTC 2025
+ro.bootimage.build.date.utc=1766047574
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.206.0.VNERUXM
+ro.bootimage.build.version.incremental=OS2.0.207.0.VNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `cf0b2ebdc7f1` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `d881e1789bf2` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `ca0e25f80944` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8c49a0699743` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `6cbf84b644cb` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `d1669e4288f7` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `ab4ab9e3647f` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `35f2075f5480` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `97f7d4a447e7` | - |
| `images/crclist.txt` | changed | 579 B | 580 B | +1 B | `0dec26191f9c` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `9645c876b512` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `91709957fe81` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `04bec48009a5` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `3a6d9fd8c82d` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `c1d5fca353c2` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `52bab5ca521f` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `2d51de8d6326` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `2147498c1f5c` | `54beb40f6_202511170641` -> `54beb40f6_202512180851` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `103a9a5bc232` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `1f37ad560316` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `a8a31ae6554c` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | +3.8 KiB | `289c660422cc` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `f3161caeea6f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a72a84560a72` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `c0f8c45f8635` | `20251117-064122` -> `20251218-085128` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `9236caa60b2f` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `75e8813628fc` | - |
| `images/sparsecrclist.txt` | changed | 861 B | 856 B | -5 B | `258079ec56ae` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ea7839058aca` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `0bb910faf002` | - |
| `images/super.img` | changed | 7.56 GiB | 7.57 GiB | +1020.0 KiB | `5caac80212f9` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `0fa2d24a6e6a` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `86e1588c0fda` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `581d771d40a7` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0da0b48d3eb9` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `b7e1060151c6` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `46e87fd65f64` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `4396830bffd0` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `c1cb31333c38` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xd5c55a9b
-init_boot_a 0xe0f5de4b
-mcupm_a 0xcb1a4fcf
-mcf_ota_a 0xe31cb348
-gz_a 0xf4bc2437
-spmfw_a 0xebe8a816
-mvpu_algo_a 0x335bc5e5
-pi_img_a 0xcd472d09
-connsys_bt_a 0x8d18efa4
-connsys_gnss_a 0x151e58a1
-vbmeta_vendor_a 0xc22a5dfd
-connsys_wifi_a 0x908285f4
-preloader2 0xa50d246
-dtbo_a 0x90505d0c
-gpueb_a 0x23ebb86c
-vbmeta_a 0xdfd34132
-scp_a 0xa30eb306
-boot_a 0x6e673077
-preloader1 0xa50d246
-lk_a 0xf480ace1
-ccu_a 0x15779b0e
-vcp_a 0x3c768a76
-apusys_a 0x633eb039
-dpm_a 0x7e0cdc26
-sspm_a 0x26189d93
-tee_a 0xb277d0e0
-vbmeta_system_a 0x15c85504
-logo_a 0x7a9193f0
+vendor_boot_a 0xd050868
+init_boot_a 0x408e079c
+mcupm_a 0x230c1197
+mcf_ota_a 0x43b776cc
+gz_a 0x971fd8e4
+spmfw_a 0x8d78a8a4
+mvpu_algo_a 0xde19f096
+pi_img_a 0xdcdecd5d
+connsys_bt_a 0x60113917
+connsys_gnss_a 0xf7e56c89
+vbmeta_vendor_a 0x75380d63
+connsys_wifi_a 0x59d35924
+preloader2 0x14eb81e2
+dtbo_a 0x366acc51
+gpueb_a 0x534d5d2e
+vbmeta_a 0x3f750f9c
+scp_a 0xcd44656a
+boot_a 0x6cd12044
+preloader1 0x14eb81e2
+lk_a 0x2de8f1c1
+ccu_a 0x60e3b6e3
+vcp_a 0x44018305
+apusys_a 0x59bf89ec
+dpm_a 0x91304802
+sspm_a 0x62b5c1fe
+tee_a 0xdb93f75b
+vbmeta_system_a 0x20ee8a7b
+logo_a 0xce31b389
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0xc9601130 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x4a2f0f2d 0x505f6965 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x2dd99c5f 0x71a66a3e 0x361a0de3 0xdc6e649d 0x7687b7b2 0xb04e4049 0x4b15febb 0x46a61cfe 0x3d2468b2 0x623d52d0 0x17159107 0xc18ea3e5 0xf118e5d9 0xba9d79d0 0x82e1d8cb 0xb685382e 0xd94f177f 0x6d6dba39 0x4155d658 0x7aa4533a 0x716d76d5 0xbf719cbd 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0xc35e6b7a 0xbb51aace 0x27a4c44b 0xb1d401d7 0x9259679d 0x1bfae2e7 0x6cc6cfc4
-userdata 14 0x8b8e09e1 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
+super 61 0x30f583f6 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x356114a5 0xb423f413 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x91f985c1 0x50656bcc 0x4da2f9aa 0x1b8e3a32 0xd0270f38 0x4152ef09 0x432ad41c 0x9f58fbc3 0xeb74f488 0x29b37e06 0xc32d9891 0x3004cca6 0xdcf0a5f2 0xc51361 0xa4beb9aa 0xda43aac5 0x165d25c4 0x86317e3d 0x8a626157 0xa017c67a 0x46a8324f 0xd5693194 0x67ba80f7 0x79e66377 0x9dfbf74 0x450ba4f 0x67dcc0f1 0x2887503 0xd0894536 0x62387afa 0x72f94db3 0x9f274c61 0xd696e24d
+userdata 14 0xc1759291 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 687.61 MiB | 687.61 MiB | 0 B | 122 -> 122 |
| `odm` | `main_a` | unchanged | 887.49 MiB | 887.49 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 2.99 GiB | 2.99 GiB | 0 B | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.14 MiB | 783.14 MiB | +1016.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 697.09 MiB | 697.09 MiB | 0 B | 2408 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.16 MiB | 17.16 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `12` | `13` |
| `system` | `ro.build.version.security_patch` | changed | `2025-11-01` | `2025-12-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-11-01` | `2025-12-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Nov 17 06:36:37 UTC 2025` | `Thu Dec 18 08:46:14 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1763361397` | `1766047574` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Nov 17 06:36:37 UTC 2025` | `Thu Dec 18 08:46:14 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1763361397` | `1766047574` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `product` | `ro.product.build.date` | `Mon Nov 17 14:39:31 CST 2025` | `Thu Dec 18 16:48:32 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1763361571` | `1766047712` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `system` | `ro.build.date` | `Mon Nov 17 14:39:11 CST 2025` | `Thu Dec 18 16:48:14 CST 2025` |
| `system` | `ro.build.date.utc` | `1763361551` | `1766047694` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNERUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.207.0.VNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-866055-tfl2w-wr290-509f3` | `pangu-build-component-system-394696-bjjjf-vxl0j-vmkj3` |
| `system` | `ro.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `system` | `ro.system.build.date` | `Mon Nov 17 14:39:11 CST 2025` | `Thu Dec 18 16:48:14 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1763361551` | `1766047694` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Nov 17 06:36:37 UTC 2025` | `Thu Dec 18 08:46:14 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1763361397` | `1766047574` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Nov 17 14:39:11 CST 2025` | `Thu Dec 18 16:48:14 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1763361551` | `1766047694` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Nov 17 06:36:37 UTC 2025` | `Thu Dec 18 08:46:14 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1763361397` | `1766047574` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Nov 17 06:36:37 UTC 2025` | `Thu Dec 18 08:46:14 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1763361397` | `1766047574` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.206.0.VNERUXM` | `OS2.0.207.0.VNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~12)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.certinstaller` | updated | `15` -> `15` | 0 B |
| apk | `com.android.mms.service` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +73 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 7 symbol ABI changed, 24 rebuilt)</summary>

- Symbols changed `system/system/lib/libdng_sdk.so`: -exports (192): `_Z12RefSetArea16Pttjjjiii`, `_Z12RefSetArea32Pjjjjjiii`, `_Z13RefVignette32PfPKtjjjiiij`, `_Z17RefCopyArea16_S16PKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGR10dng_streamR11dng_spoolerjjb`, `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`, `_Z19RefBaselineRGBtoRGBPKfS0_S0_PfS1_S1_jRK10dng_matrix`, `_Z20RefBaselineHueSatMapPKfS0_S0_PfS1_S1_jRK15dng_hue_sat_mapPK12dng_1d_tableS7_` (+184 more in diff JSON); +imports (27): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt9exception4whatEv`, `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__112__next_primeEj`, `_ZNSt3__119__shared_weak_count14__release_weakEv`, `_ZNSt3__119__shared_weak_countD2Ev` (+19 more in diff JSON); +exports (954): `_Z10RefSetAreaIL8SIMDType0EjEvPT0_S1_jjjiii`, `_Z10RefSetAreaIL8SIMDType0EtEvPT0_S1_jjjiii`, `_Z12Interleave2DR8dng_hostRK9dng_imageRS1_iib`, `_Z13RefVignette32PfPKtjjjiiijt`, `_Z13SafeInt32MultiiPi`, `_Z16dng_show_messagePKc`, `_Z17RefCopyArea16_S16IL8SIMDType0EEvPKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGIL8SIMDType0EEvR10dng_streamR11dng_spoolerjjby` (+946 more in diff JSON); -imports (9): `__dynamic_cast`, `__vsprintf_chk`, `posix_memalign`, `pthread_getspecific`, `pthread_key_create`, `pthread_key_delete`, `pthread_setspecific`, `strcmp` (+1 more in diff JSON)
- Symbols changed `system/system/lib64/libdng_sdk.so`: -exports (190): `_Z12RefSetArea16Pttjjjiii`, `_Z12RefSetArea32Pjjjjjiii`, `_Z13RefVignette32PfPKtjjjiiij`, `_Z17RefCopyArea16_S16PKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGR10dng_streamR11dng_spoolerjjb`, `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`, `_Z19RefBaselineRGBtoRGBPKfS0_S0_PfS1_S1_jRK10dng_matrix`, `_Z20RefBaselineHueSatMapPKfS0_S0_PfS1_S1_jRK15dng_hue_sat_mapPK12dng_1d_tableS7_` (+182 more in diff JSON); +imports (28): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt9exception4whatEv`, `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__112__next_primeEm`, `_ZNSt3__119__shared_weak_count14__release_weakEv`, `_ZNSt3__119__shared_weak_countD2Ev` (+20 more in diff JSON); +exports (905): `_Z10RefSetAreaIL8SIMDType0EjEvPT0_S1_jjjiii`, `_Z10RefSetAreaIL8SIMDType0EtEvPT0_S1_jjjiii`, `_Z12Interleave2DR8dng_hostRK9dng_imageRS1_iib`, `_Z13RefVignette32PfPKtjjjiiijt`, `_Z13SafeInt32MultiiPi`, `_Z16dng_show_messagePKc`, `_Z17RefCopyArea16_S16IL8SIMDType0EEvPKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGIL8SIMDType0EEvR10dng_streamR11dng_spoolerjjbm` (+897 more in diff JSON); -imports (9): `__dynamic_cast`, `__vsprintf_chk`, `posix_memalign`, `pthread_getspecific`, `pthread_key_create`, `pthread_key_delete`, `pthread_setspecific`, `strcmp` (+1 more in diff JSON)
- Symbols changed `system/system/lib/libhwui.so`: +imports (4): `_ZN10dng_stringD1Ev`, `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_snifferP22dng_area_task_progress`, `_ZN8dng_host30Make_dng_rgb_to_rgb_table_dataERK13dng_rgb_table`, `_ZNK8dng_host21MakeJXLEncodeSettingsENS_13use_case_enumERK9dng_imagePK12dng_negative`; -imports (1): `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_sniffer`
- Symbols changed `system/system/lib64/libhwui.so`: +imports (4): `_ZN10dng_stringD1Ev`, `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_snifferP22dng_area_task_progress`, `_ZN8dng_host30Make_dng_rgb_to_rgb_table_dataERK13dng_rgb_table`, `_ZNK8dng_host21MakeJXLEncodeSettingsENS_13use_case_enumERK9dng_imagePK12dng_negative`; -imports (1): `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_sniffer`
- Symbols changed `system_ext/lib64/libhyos_system_bridge.dylib.so`: +imports (4): `_ZN10dng_stringD1Ev`, `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_snifferP22dng_area_task_progress`, `_ZN8dng_host30Make_dng_rgb_to_rgb_table_dataERK13dng_rgb_table`, `_ZNK8dng_host21MakeJXLEncodeSettingsENS_13use_case_enumERK9dng_imagePK12dng_negative`; -imports (1): `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_sniffer`
- Symbols changed `system_ext/lib/libcameradngimpl.so`: +imports (1): `gDNGSuite`; -imports (1): `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`
- Symbols changed `system_ext/lib64/libcameradngimpl.so`: +imports (1): `gDNGSuite`; -imports (1): `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 121 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 71 | 1600 | 66 |
| `system` | 0 | 0 | 550 | 3462 | 526 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 252 | 2156 | 234 |
| `vendor` | 0 | 0 | 25 | 6016 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
