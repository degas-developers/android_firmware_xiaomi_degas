# Firmware Diff: `OS1.0.3.0.UNEIDXM` -> `OS1.0.4.0.UNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.3.0.UNEIDXM` | `OS1.0.4.0.UNEIDXM` |
| Build Date | 2024-08-01 | 2024-09-20 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-07-01 | 2024-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 32 functional (43 build-metadata props) |
| VINTF HAL changes | 36 |
| APKs added / removed / updated | +6 / -1 / ~114 |
| APEX modules added / removed / updated | +0 / -0 / ~29 |
| Partition filesystem entries | +43 / -6 / ~841 (13015 unchanged, 549 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~8 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~11 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 11 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/bq28z610.ko`
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/drm_dma_helper.ko`
- Changed: `vendor_boot/lib/modules/kfifo_buf.ko`
- Changed: `vendor_boot/lib/modules/pd_cp_manager.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/metis.ko`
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
-ro.bootimage.build.date=Thu Aug  1 12:45:31 UTC 2024
-ro.bootimage.build.date.utc=1722516331
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys
+ro.bootimage.build.date=Fri Sep 20 11:12:18 UTC 2024
+ro.bootimage.build.date.utc=1726830738
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.3.0.UNEIDXM
+ro.bootimage.build.version.incremental=V816.0.4.0.UNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `4e98a66ed114` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `f7530f17b510` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `87819015d092` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `07dd370109a8` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `b26f4df3f3fa` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `4730b838ff0d` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `3e5d8f7c32a3` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `baf4046f0924` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `f88dda441a30` | - |
| `images/crclist.txt` | changed | 579 B | 578 B | -1 B | `de19d3052df9` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `dfa2624a81be` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `53d72376e764` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `76f19c349a7e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `ef6f5d12dba5` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | -16 B | `4440fb2c9b38` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `17419cebbc0e` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f164f3af45be` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `06af3a7f7141` | `5db7e5853_202408011251` -> `b2c0c7d76_202409201117` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `76ecb008c016` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `22be1f209db2` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `17f195fcface` | - |
| `images/modem.img` | changed | 87.27 MiB | 87.28 MiB | +5.8 KiB | `25c6ae66fe89` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P13`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P13_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `3aa2bdd10248` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `b50ea7a60a3a` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `484c2dc839c4` | `20240801-125131` -> `20240920-111721` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `8ebf4403cf15` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `d5117c90f6fd` | - |
| `images/sparsecrclist.txt` | changed | 734 B | 760 B | +26 B | `f438e57d08ec` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `dd6e8192c01d` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | +32 B | `14d99cd6cbf7` | - |
| `images/super.img` | changed | 6.99 GiB | 7.14 GiB | +158.79 MiB | `6ad09f55261a` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `cb915e0c96cf` | - |
| `images/userdata.img` | changed | 816.18 MiB | 934.52 MiB | +118.35 MiB | `fa29decb1e89` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `fafbf3e8f16e` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `ee286f7acd9a` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `4e0cc54caa5f` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `153219184225` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `aa3151c52373` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `d19aeb12dd44` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xe8c8de9
-init_boot_a 0x455180a3
-mcupm_a 0xa0014978
-mcf_ota_a 0x7fa2c508
-gz_a 0x2c4f31e1
-spmfw_a 0x6692d6e6
-mvpu_algo_a 0x92baa2d3
-pi_img_a 0xfc6fad80
-connsys_bt_a 0xae6a8306
-connsys_gnss_a 0x35673d5
-vbmeta_vendor_a 0xc3532472
-connsys_wifi_a 0xf9cb6fce
-preloader2 0x57d5d8f6
-dtbo_a 0x5f7a7436
-gpueb_a 0xd46265e6
-vbmeta_a 0x3ef309cc
-scp_a 0x8b016a2a
-boot_a 0xe8507948
-preloader1 0x57d5d8f6
-lk_a 0x18bf8992
-ccu_a 0x9f62d883
-vcp_a 0xa160c642
-apusys_a 0xf2c264d0
-dpm_a 0xfd4cfc84
-sspm_a 0x9fdf633c
-tee_a 0x364242c1
-vbmeta_system_a 0x71a226ac
-logo_a 0x48021a7a
+vendor_boot_a 0x334081e9
+init_boot_a 0x9cf0c960
+mcupm_a 0x2aff16
+mcf_ota_a 0xa9e11436
+gz_a 0x79b99b61
+spmfw_a 0x1def2ba6
+mvpu_algo_a 0x8cc5b5aa
+pi_img_a 0xd38f932b
+connsys_bt_a 0x5b93dafb
+connsys_gnss_a 0x7fd890a6
+vbmeta_vendor_a 0x2cef5801
+connsys_wifi_a 0x95cf4728
+preloader2 0xbd384434
+dtbo_a 0x7cb14250
+gpueb_a 0x1322bb94
+vbmeta_a 0xb85d58b4
+scp_a 0x9c4c87ce
+boot_a 0x8f50a9a1
+preloader1 0xbd384434
+lk_a 0x2e4d6a4
+ccu_a 0x8e24ed3e
+vcp_a 0x9da01032
+apusys_a 0x3fce1745
+dpm_a 0xf65860e9
+sspm_a 0xeb6be85e
+tee_a 0xe1efe190
+vbmeta_system_a 0x7dc75bb7
+logo_a 0xe6940f2d
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 57 0x77da19f4 0xbf4e8f36 0xc8887045 0x6f01a860 0x98907376 0x99fa5a48 0xf6d1f418 0x2c0d7845 0x794d5cd9 0x69351aeb 0x91aa2bec 0x835feb4b 0xd79dd704 0x61e3c070 0x91532be 0xfb21aa4a 0x99a53218 0xc62cc522 0x14c170ae 0xab1476ea 0x6e8a6736 0x6da95df6 0x19e65185 0x70ff3c75 0x56115b7c 0xb95bc885 0x52e99de7 0x562bfa46 0x3b7afe3 0xeda6576e 0xa773a0b2 0xe3e35b67 0xdfe43d25 0x3c35ea51 0x491221bc 0x4ef7492 0x1b33c42a 0x8b951409 0x247392bc 0x278e18ab 0x1e562e4 0xd8396a57 0xdc3a8f65 0x6afe7a64 0x1f017309 0x374f7bc5 0xe8d7b869 0xa06bd2da 0xb59a4954 0xa4180b55 0x25e28082 0x3276b9fd 0xcb22496d 0xe4f65255 0x3c904322 0x4557d726 0xf405f989
-userdata 7 0x24c5b56b 0x5c2ca998 0xf3ed1932 0xe29955c 0xbbf3946a 0xa3121d66 0x1a60b443
+super 58 0x4449361e 0x9ef6c783 0xf7e85a52 0xf0837094 0x1fc3ba5f 0x68e756d9 0x22be5657 0x6075d9cf 0x18a10d79 0x4cf022a1 0xf457e8a1 0x87b20254 0x591d6a27 0x5ddd6635 0x293dc858 0x65f4a9b4 0x13e58219 0xa49a9f17 0xf9574055 0xd5248c6f 0x7240fd59 0xdb3cb40b 0x31ffcd32 0xf2ba8216 0x81fd9d07 0x97faa9ab 0x789121ec 0x5f9bb17a 0x41df2a5a 0xf685edf4 0x9de93959 0xdf9cdea9 0x83cc752d 0x388f998a 0xaf34f6cf 0x387078c1 0xb5995f31 0x50759c37 0xab0527c7 0x504772fe 0xe0643cab 0xcf001779 0x9c853ac 0xbaf45fea 0xbcf4ff11 0xa7ed2112 0x87c3a07d 0x51a12b64 0x22d08ce2 0x14766bbf 0x21149239 0x2b83ac38 0x1cfbdb7a 0xbf604966 0x83c2d7e1 0xf885a081 0x3305c7f6 0xd8d31847
+userdata 8 0xd7a147c7 0x8fe56cb0 0xe6b8a511 0xf1ebf152 0x49563f98 0xd179063b 0xe1b6d6d7 0xc9999a7b
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 794.06 MiB | 786.88 MiB | -7.19 MiB | 131 -> 132 |
| `odm` | `main_a` | resized | 890.47 MiB | 890.48 MiB | +12.0 KiB | 1052 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.59 GiB | 2.75 GiB | +165.84 MiB | 1627 -> 1656 |
| `system` | `main_a` | resized | 664.14 MiB | 664.60 MiB | +468.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.73 MiB | 520.95 MiB | +228.0 KiB | 1647 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +8.0 KiB | 6022 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.06 MiB | 17.02 MiB | -48.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.3.0.UNEIDXM` | `OS1.0.4.0.UNEIDXM` |
| `product` | `ro.ms.ltw.enable` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-07-01` | `2024-09-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-03-05` | `2024-08-01` |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.device_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.model_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.name_for_attestation` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.cert` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.device` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.model` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.name` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.vendor.name` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.device_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.model_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.name_for_attestation` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.cert` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.device` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.model` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.name` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.vendor.name` | removed | `XIG07` | - |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.brand_for_attestation` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.device_for_attestation` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.manufacturer_for_attestation` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.model_for_attestation` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.name_for_attestation` | added | - | `XIG07_jp_kdi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.brand` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.cert` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.device` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.manufacturer` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | added | - | `degas` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.model` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.name` | added | - | `XIG07_jp_kdi` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Aug  1 12:45:31 UTC 2024` | `Fri Sep 20 11:12:18 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1722516331` | `1726830738` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Aug  1 12:45:31 UTC 2024` | `Fri Sep 20 11:12:18 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1722516331` | `1726830738` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `product` | `ro.product.build.date` | `Thu Aug  1 12:45:13 UTC 2024` | `Fri Sep 20 11:11:40 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1722516313` | `1726830700` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `system` | `ro.build.date` | `Thu Aug  1 12:45:11 UTC 2024` | `Fri Sep 20 11:11:38 UTC 2024` |
| `system` | `ro.build.date.utc` | `1722516311` | `1726830698` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.3.0.UNEIDXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.4.0.UNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-306182-0g9wh-6r1tv-wq9x8` | `pangu-build-component-system-335406-sdhgz-lqvfz-v2ft8` |
| `system` | `ro.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `system` | `ro.system.build.date` | `Thu Aug  1 12:45:11 UTC 2024` | `Fri Sep 20 11:11:38 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1722516311` | `1726830698` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Aug  1 12:45:31 UTC 2024` | `Fri Sep 20 11:12:18 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1722516331` | `1726830738` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Aug  1 12:45:11 UTC 2024` | `Fri Sep 20 11:11:38 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1722516311` | `1726830698` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Aug  1 12:45:31 UTC 2024` | `Fri Sep 20 11:12:18 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1722516331` | `1726830738` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Aug  1 12:45:31 UTC 2024` | `Fri Sep 20 11:12:18 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1722516331` | `1726830738` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | - | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | - | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Thu Aug  1 12:45:11 UTC 2024` | `Fri Sep 20 11:11:38 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1722516311` | `1726830698` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.4.0.UNEIDXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNEIDXM` | `V816.0.4.0.UNEIDXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.messaging` (format=aidl;transport=;versions=;fqnames=IMtkRadioExMessaging/slot1,IMtkRadioExMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.modem` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExModem/slot1,IMtkRadioExModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.network` (format=aidl;transport=;versions=;fqnames=IMtkRadioExNetwork/slot1,IMtkRadioExNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.rcs` (format=aidl;transport=;versions=;fqnames=IMtkRadioExRcs/slot1,IMtkRadioExRcs/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.sim` (format=aidl;transport=;versions=;fqnames=IMtkRadioExSim/slot1,IMtkRadioExSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.voice` (format=aidl;transport=;versions=;fqnames=IMtkRadioExVoice/slot1,IMtkRadioExVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- ... and 6 more added HALs in diff JSON
- System features: +5 / -0 (+`android.software.contextualsearch`, +`com.google.android.feature.AER_OPTIMIZED`, +`com.google.android.feature.AICORE_MT`, +`com.google.android.feature.AICORE_MT_MT6897`, +`com.google.android.feature.CONTEXTUAL_SEARCH`)
- Init `.rc` & `fstab`: +1 / -0 / ~0 files
- SELinux policy: types +4/-0, attributes +1/-0, allow rules 23308 -> 23338 (+30), contexts +3/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~0)</summary>

- Added: `system_ext/etc/init/virtual_keyboard.rc`

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+6 / -1 / ~143)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.midrop` | added | `3.41.00` | +37.06 MiB |
| apk | `com.android.overlay.circletosearch` | added | `1.0` | +8.3 KiB |
| apk | `com.microsoft.appmanager` | added | `1.24044.55.0` | +85.32 MiB |
| apk | `com.microsoft.deviceintegrationservice` | added | `2.24044.7.22.0` | +2.79 MiB |
| apk | `com.xiaomi.aiasst.vision` | added (moved from `mi_ext`) | `2.0.3` | +46.17 MiB |
| apk | `com.microsoftsdk.crossdeviceservicebroker` | added | `14` | +12.4 KiB |
| apk | `com.xiaomi.aiasst.vision` | removed (moved to `product`) | `2.0.1` | -38.70 MiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.rkpd` | updated | `1` -> `1` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.android.vndk.v34` | updated | `1` -> `1` | 0 B |
| apex | `com.google.android.adbd` | updated | `341520010` -> `341520010` | 0 B |
| apex | `com.google.android.adservices` | updated | `341720000` -> `341913040` | +104.0 KiB |
| apex | `com.google.android.appsearch` | updated | `341510000` -> `341810000` | +36.0 KiB |
| apex | `com.google.android.art` | updated | `341711000` -> `341913000` | 0 B |
| apex | `com.google.android.cellbroadcast` | updated | `341710000` -> `341810000` | +56.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `341614000` -> `341911000` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342010000` -> `342112000` | +120.0 KiB |
| apex | `com.google.android.extservices` | updated | `341716003` -> `341911003` | 0 B |
| apex | `com.google.android.healthfitness` | updated | `341717050` -> `341811030` | +336.0 KiB |
| apex | `com.google.android.ipsec` | updated | `341611000` -> `341611000` | 0 B |
| apex | `com.google.android.media` | updated | `341711000` -> `341917000` | 0 B |
| apex | `com.google.android.media.swcodec` | updated | `341711000` -> `341711000` | 0 B |
| apex | `com.google.android.mediaprovider` | updated | `341713020` -> `341914020` | +32.0 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `341717000` -> `341812000` | +16.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `341710000` -> `341812000` | 0 B |
| apex | `com.google.android.permission` | updated | `341711000` -> `341810000` | +28.0 KiB |
| apex | `com.google.android.resolv` | updated | `341510000` -> `341810000` | 0 B |
| apex | `com.google.android.scheduling` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `341710000` -> `341710000` | 0 B |
| apex | `com.google.android.tethering` | updated | `341712060` -> `341810050` | +128.0 KiB |
| apex | `com.google.android.tzdata5` | updated | `341510070` -> `341510070` | 0 B |
| apex | `com.google.android.wifi` | updated | `341711020` -> `341810030` | +8.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `341738000` -> `341919000` | +52.0 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.629465116` -> `1.0.release.650247599` | -1.64 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.3-gn` -> `14.10.1.4-gn` | +24.1 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.23.2.3` -> `13.24.6` | +884.1 KiB |
| apk | `com.miui.euicc` | updated | `2.1.4` -> `2.1.7` | +276.1 KiB |
| apk | `com.miui.videoplayer` | updated | `2024060700(MiVideo-GROM)` -> `2024081300(MiVideo-GROM)` | -1.08 MiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.240416` -> `2.0.240718` | 0 B |
| apk | `com.xiaomi.joyose` | updated | `2.3.38` -> `2.3.47` | +28.3 KiB |
| apk | `com.android.camera` | updated | `5.2.002450.0` -> `5.2.002570.0` | +5.0 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.threebutton` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.nfc` | updated | `14` -> `14` | -240 B |
| apk | `com.android.providers.downloads.ui` | updated | `24.01.18.109` -> `24.01.18.110` | +20.0 KiB |
| apk | `com.facebook.appmanager` | updated | `101.0.23` -> `108.0.21` | +109.3 KiB |
| apk | `com.facebook.services` | updated | `101.1.0` -> `108.0.21` | +268.0 KiB |
| apk | `com.facebook.system` | updated | `101.0.23` -> `108.0.21` | -52.0 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.22.32.28.arm64` -> `15.26.37.28.arm64` | +65.67 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.07 MiB |
| apk | `com.google.mainline.adservices` | updated | `2024-05-01 T+` -> `2024-07-01T+` | -1.09 MiB |
| apk | `com.google.mainline.telemetry` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.09 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.09` -> `3.1.0.15` | +12.4 KiB |
| apk | `com.milink.service` | updated | `15.0.2.2.e49bad3.3008745` -> `15.1.5.4.61bb79b.3058513` | +7.27 MiB |
| apk | `com.miui.accessibility` | updated | `V0.0.3.00.GL` -> `V0.3.1.00.GL` | +108.2 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2128.3.0.0-07041821` -> `RELEASE-2130.0.0.0-08121540` | +2.52 MiB |
| apk | `com.miui.calculator` | updated | `15.0.20` -> `15.0.22` | 0 B |
| apk | `com.miui.cit` | updated | `0.5.10-SNAPSHOT` -> `0.6.8` | +7.1 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.14.5` -> `1.12.1.6.15.5` | +825.9 KiB |
| apk | `com.miui.compass` | updated | `15.0.14.0` -> `15.0.21.0` | +12.1 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.9.2.0-global` -> `2.0.15.1.0-global` | +1018.9 KiB |
| apk | `com.miui.gallery` | updated | `3.7.1.10-global` -> `3.7.2.2-global` | +11.87 MiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8292-07312036` -> `RELEASE-4.39.14.8358-09141131` | +40.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.16.2-global` -> `1.7.7.20.1-global` | +18.3 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024063004(MediaViewer-Global-ROM)` -> `v2024073005(MediaViewer-Global-ROM)` | -1.7 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.58 MiB |
| apk | `com.miui.miwallpaper` | updated | `3.4.3-ALPHA-07081541` -> `3.5.0-ALPHA-09121409` | +6.3 KiB |
| apk | `com.miui.notification` | updated | `1.1.6.24` -> `1.1.6.28` | +4.0 KiB |
| apk | `com.miui.player` | updated | `9.03.1.070116i` -> `9.05.1.072611i` | +801.5 KiB |
| apk | `com.miui.qr` | updated | `2024_03_12_08_43` -> `2024_08_08_02_39` | -101.6 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.73-240703.1.1` -> `9.11.75-240801.1.1` | +20.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.3-240712.1.1` -> `9.2.5-240830.1.1` | +32.0 KiB |
| apk | `com.miui.securitycore` | updated | `1.3.2-15-240628` -> `1.3.3-15-240730` | -207 B |
| apk | `com.miui.settings.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +336.8 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.0.1.2.0` -> `15.0.1.3.0` | +28.0 KiB |
| apk | `com.xiaomi.bluetooth.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.xiaomi.mirror` | updated | `global-15.00.23` -> `global-15.01.01` | +212.9 KiB |
| apk | `com.xiaomi.xmsf` | updated | `6.1.7-G` -> `6.1.61-G` | +2.32 MiB |
| apk | `miui.systemui.plugin` | updated | `15.0.3.62.0` -> `15.0.4.25.0` | +72.4 KiB |
| apk | `android` | updated | `14` -> `14` | +4.2 KiB |
| apk | `com.android.companiondevicemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.managedprovisioning` | updated | `14` -> `14` | 0 B |
| apk | `com.android.mtp` | updated | `14` -> `14` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | +88.0 KiB |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.downloads` | updated | `22.11.14.105` -> `22.11.14.105` | 0 B |
| apk | `com.android.providers.settings` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.telephony` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | +16.0 KiB |
| apk | `com.android.shell` | updated | `14` -> `14` | 0 B |
| apk | `com.android.soundpicker` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk1.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.wallpaper.livepicker` | updated | `14` -> `14` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `14-11275147` -> `14-11275147` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `14-11531109` -> `14-11814667` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-hdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-ldpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-mdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-tvdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxxhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `14-11660417` -> `14-12024689` | +4.0 KiB |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | +12.4 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +4.0 KiB |
| apk | `com.android.emergency` | updated | `14` -> `14` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +116.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +69.4 KiB |
| apk | `com.android.storagemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +20.2 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | +4.0 KiB |
| apk | `com.mediatek.engineermode` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.ims` | updated | `14` -> `14` | 0 B |
| apk | `com.mediatek.location.lppe.main` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.miravision.ui` | updated | `14` -> `14` | 0 B |
| apk | `com.miui.audiomonitor` | updated | `14` -> `14` | +48.0 KiB |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.freeform` | updated | `14` -> `14` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | +4.0 KiB |
| apk | `com.xiaomi.bluetooth` | updated | `14` -> `14` | +12.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+1 / -0 / 1 DT_NEEDED changed, 13 symbol ABI changed, 51 rebuilt)</summary>

- Added `system_ext/bin/virtual_keyboard` (aarch64)
- Dependencies changed `system/system/lib64/libmicontinuity_sdk.so`: +libandroid.so
- Symbols changed `system/system/lib64/libmicontinuity_sdk.so`: +imports (7): `__cmsg_nxthdr`, `freeifaddrs`, `getifaddrs`, `if_indextoname`, `if_nametoindex`, `recvmsg`, `sendmsg`; +exports (1): `Java_com_xiaomi_continuity_channel_NChannel_hasFragmentSupport`; -imports (4): `__strrchr_chk`, `ferror`, `fgets`, `setbuf`
- Symbols changed `system/system/lib64/libinputflinger.so`: -exports (3): `_ZN7android15inputdispatcher15InputDispatcher17finishDragAndDropEiff`, `_ZNK7android15inputdispatcher15InputDispatcher25findTouchedWindowAtLockedEiffbb`, `_ZNK7android15inputdispatcher15InputDispatcher29findTouchedSpyWindowsAtLockedEiffb`; +exports (3): `_ZN7android15inputdispatcher15InputDispatcher17finishDragAndDropEiffb`, `_ZNK7android15inputdispatcher15InputDispatcher25findTouchedWindowAtLockedEiffbbb`, `_ZNK7android15inputdispatcher15InputDispatcher29findTouchedSpyWindowsAtLockedEiffbb`
- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: -exports (2): `_ZN7android2spINS_14MessageHandlerEEaSEOS2_`, `_ZN7android2spINS_14MessageHandlerEEaSEPS1_`
- Symbols changed `vendor/lib64/mt6897/libcam.hal3a.v3.strobe.so`: +imports (2): `property_get`, `strstr`
- Symbols changed `system/system/lib64/libkeystore2_apc_compat.so`: +imports (1): `AIBinder_DeathRecipient_setOnUnlinked`; +exports (2): `_ZNSt3__113__tree_removeIPNS_16__tree_node_baseIPvEEEEvT_S5_`, `_ZNSt3__127__tree_balance_after_insertIPNS_16__tree_node_baseIPvEEEEvT_S5_`
- Symbols changed `system/system/lib64/libsurfaceflinger.so`: -exports (1): `_ZTCN7android7LayerFEE0_NS_17compositionengine7LayerFEE`; +exports (2): `_ZNK7android17compositionengine4impl6Output18isBlackScreenLayerEi`, `_ZTCN7android7LayerFEE232_NS_17compositionengine7LayerFEE`
- Symbols changed `system/system/lib64/libwilhelm.so`: +imports (1): `_ZN7android10AudioTrack20stopAndJoinCallbacksEv`
- Symbols changed `system/system/lib64/libaudiopolicyengineconfigurable.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicyenginedefault.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicymanagerdefault.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system_ext/lib64/libaudiopolicycustomextensions.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `vendor/lib64/libmialgoengine.so`: +exports (1): `_ZN7midebug16MiDebugInterface12sIsCinematicE`
- Symbols changed `vendor/lib64/libmicamera_hal_core.so`: +exports (1): `_ZN7midebug16MiDebugInterface12sIsCinematicE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 3 | 2 | 11 | 118 | 0 |
| `odm` | 3 | 2 | 35 | 1015 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 31 | 2 | 142 | 1483 | 95 |
| `system` | 0 | 0 | 441 | 2617 | 333 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 4 | 0 | 159 | 1488 | 121 |
| `vendor` | 2 | 0 | 44 | 5978 | 0 |
| `vendor_dlkm` | 0 | 0 | 7 | 242 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `vintf:hals_md_list`.
