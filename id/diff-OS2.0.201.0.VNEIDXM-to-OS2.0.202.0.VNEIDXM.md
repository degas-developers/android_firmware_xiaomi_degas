# Firmware Diff: `OS2.0.201.0.VNEIDXM` -> `OS2.0.202.0.VNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| Build Date | 2025-06-19 | 2025-08-14 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-06-01 | 2025-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +2 / -2 / ~60 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +4 / -8 / ~447 (15318 unchanged, 296 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Jun 19 14:01:49 UTC 2025
-ro.bootimage.build.date.utc=1750341709
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys
+ro.bootimage.build.date=Wed Aug 13 14:50:53 UTC 2025
+ro.bootimage.build.date.utc=1755096653
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.201.0.VNEIDXM
+ro.bootimage.build.version.incremental=OS2.0.202.0.VNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `f00278233240` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `209f1a34913c` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `b4b16ad72412` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b0b67da279cd` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `3da5c6e87531` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `df18a415c514` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `6d44ea6fe623` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `b44603b0a554` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `38701c0ded66` | - |
| `images/crclist.txt` | changed | 578 B | 579 B | +1 B | `13e61f56aacc` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `ec4ac44d9dec` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `148c8959369f` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `d3cf3bb68a2f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `836a491ab604` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `36b6bb2829c9` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `418da18b2e85` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `85e78a1547b4` | - |
| `images/lk.img` | changed | 3.50 MiB | 3.50 MiB | 0 B | `9fa6332f6734` | `34eb61da4_202506191408` -> `34eb61da4_202508131455` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `7d45912527b9` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `7b059363a66a` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `21494deb3680` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.29 MiB | -7.6 KiB | `84288f218e5e` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `e5e36137f957` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7b1c53f68130` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `8d84c6bd35d4` | `20250619-140800` -> `20250813-145541` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `46396c96f62c` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `1c37a827b009` | - |
| `images/sparsecrclist.txt` | changed | 800 B | 798 B | -2 B | `25f8ecb7fbf8` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `fe90e6c60a2f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `17b74936b143` | - |
| `images/super.img` | changed | 7.70 GiB | 7.71 GiB | +7.76 MiB | `733564617479` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `fdb058714670` | - |
| `images/userdata.img` | changed | 916.51 MiB | 916.51 MiB | 0 B | `800969b56dcc` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `a715b11a386e` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `015937e37688` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `79f04021b0ad` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `c305d1302b57` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e98249859dd4` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `b36598544d2d` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xb86986da
-init_boot_a 0x5d28fb87
-mcupm_a 0x19ef0c45
-mcf_ota_a 0x67a39f05
-gz_a 0x9012d8a2
-spmfw_a 0x1c936271
-mvpu_algo_a 0xa8d1dcbe
-pi_img_a 0x23d6a27f
-connsys_bt_a 0xbbe74f7f
-connsys_gnss_a 0x7ede2fdc
-vbmeta_vendor_a 0xdb67bdc6
-connsys_wifi_a 0xb09d474e
-preloader2 0xa5fc6cb
-dtbo_a 0x19950816
-gpueb_a 0x81109909
-vbmeta_a 0x8aa2c71a
-scp_a 0xf426f217
-boot_a 0xe9601111
-preloader1 0xa5fc6cb
-lk_a 0x9b978e3
-ccu_a 0xd472b7fc
-vcp_a 0x3abec054
-apusys_a 0x7d043f6b
-dpm_a 0x33167780
-sspm_a 0xacc38ea5
-tee_a 0xac0b98c4
-vbmeta_system_a 0x451c3bec
-logo_a 0xf2a0b864
+vendor_boot_a 0xd2f87d9f
+init_boot_a 0x27891917
+mcupm_a 0x2f28b29c
+mcf_ota_a 0xa10b51f9
+gz_a 0x7bc47989
+spmfw_a 0x525a5961
+mvpu_algo_a 0x5b52f27b
+pi_img_a 0x2949fd0c
+connsys_bt_a 0x18944700
+connsys_gnss_a 0x448949a8
+vbmeta_vendor_a 0xa13b7f71
+connsys_wifi_a 0xb9dde16c
+preloader2 0xe14259b8
+dtbo_a 0xb609b2a7
+gpueb_a 0xc68f6227
+vbmeta_a 0x26561a08
+scp_a 0x403546a1
+boot_a 0xa6ffe999
+preloader1 0xe14259b8
+lk_a 0x406347ea
+ccu_a 0x2a577ad
+vcp_a 0xc0e0630d
+apusys_a 0xbbba7435
+dpm_a 0xeb64a407
+sspm_a 0xadcca0b7
+tee_a 0xd894b1fd
+vbmeta_system_a 0xdcaf9934
+logo_a 0xe4f74e9
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x382f588 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xb3633167 0x67ed725f 0x24671caf 0x2ad0cc3c 0x93183286 0xc8582e38 0x9dcadad1 0x8f9c11d6 0x42a9c110 0x52ab8e15 0x4cb7b46 0x4f057812 0x8fb315c3 0x46a59865 0x9d9e978 0xaf6d3f09 0x19026e7a 0x5c485613 0x2b73cf30 0xebbefe6d 0x7c58b325 0x2137ca95 0x1f11173f 0x6c73cca4 0x599cfb7f 0x797b0963 0xc50e8a47 0xf4f78760 0xb47c0af8 0x92db069a 0x6cfc2b79 0x9b4fc929 0x873377a3 0x8093dfee 0x1fa518b0 0xb9c0a1bb 0x91fd47de 0x24fbe5e7 0xf46d8f57 0x31e91f03 0xedf84f6a 0x72b528c9 0x8deb9701 0x347669cb 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0xcf5daafa 0x365ccc5e 0xae315d4f 0x5c0c7a97 0x9286603a 0x60f92337 0x1fcd8aac 0x7edcd7d8
-userdata 8 0x9e8de5e9 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
+super 62 0x492ed0d8 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x950d1dca 0x89913a5e 0x9a0d6b7a 0x8f786a2a 0x959dd3ad 0xc629c612 0xc4315d09 0xb69054a7 0x4294ff1e 0x4112f2db 0xd7f71cfc 0x6f321fed 0xef6543c8 0x3ad8d1a4 0xab607edb 0x33796715 0xc3133415 0xa413c08 0xe7d68cca 0x63130337 0x2f8cd8d4 0x5c2cdfbc 0x2006a692 0x249d146e 0x71ec0309 0x45ba54a0 0x7d1ca1f4 0x8cb66e51 0x1f24eefd 0xb8e88475 0x119e81f3 0xebc7b79a 0x8cd42d4d 0xa6255b4 0xb0bdc00f 0x5bf231b3 0xf2433fa4 0x8fd87a68 0x465cfbc7 0xef050835 0x1675a0b3 0xbcaa01ef 0x45bccf8 0x230e827 0xe27a2c80 0xd41589d6 0x497d5295 0xa08f8413 0x2f88a637 0x44fd5fd 0xc3dfd6e0 0x56132a73 0xc89d07d6 0x54e422e1 0x1430eab6 0x101bec83
+userdata 8 0x2bd1585 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 886.33 MiB | 841.69 MiB | -44.64 MiB | 142 -> 142 |
| `odm` | `main_a` | resized | 887.52 MiB | 887.48 MiB | -40.0 KiB | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.93 GiB | 2.98 GiB | +52.58 MiB | 1675 -> 1671 |
| `system` | `main_a` | resized | 782.15 MiB | 782.16 MiB | +16.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 695.83 MiB | 695.83 MiB | 0 B | 2402 -> 2402 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +8.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS2.0.201.0.VNEIDXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `system` | `ro.build.version.security_patch` | changed | `2025-06-01` | `2025-08-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-06-01` | `2025-08-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Jun 19 14:01:49 UTC 2025` | `Wed Aug 13 14:50:53 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1750341709` | `1755096653` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Jun 19 14:01:49 UTC 2025` | `Wed Aug 13 14:50:53 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1750341709` | `1755096653` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `product` | `ro.product.build.date` | `Thu Jun 19 22:00:03 CST 2025` | `Wed Aug 13 22:52:49 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1750341603` | `1755096769` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `system` | `ro.build.date` | `Thu Jun 19 21:59:48 CST 2025` | `Wed Aug 13 22:52:36 CST 2025` |
| `system` | `ro.build.date.utc` | `1750341588` | `1755096756` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.201.0.VNEIDXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.202.0.VNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-238717-wrw6c-j9vg7-6rh0t` | `pangu-build-component-system-732467-p93rq-769zn-tbgf9` |
| `system` | `ro.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `system` | `ro.system.build.date` | `Thu Jun 19 21:59:48 CST 2025` | `Wed Aug 13 22:52:36 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1750341588` | `1755096756` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Jun 19 14:01:49 UTC 2025` | `Wed Aug 13 14:50:53 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1750341709` | `1755096653` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Jun 19 21:59:48 CST 2025` | `Wed Aug 13 22:52:36 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1750341588` | `1755096756` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Jun 19 14:01:49 UTC 2025` | `Wed Aug 13 14:50:53 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1750341709` | `1755096653` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Jun 19 14:01:49 UTC 2025` | `Wed Aug 13 14:50:53 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1750341709` | `1755096653` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+2 / -2 / ~62)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miui.compass` | added (moved from `product`) | `16.1.8.0` | +4.15 MiB |
| apk | `com.miui.notes` | added (moved from `mi_ext`) | `1.3.1.3` | +79.14 MiB |
| apk | `com.miui.notes` | removed (moved to `product`) | `1.3.0.1` | -80.88 MiB |
| apk | `com.miui.compass` | removed (moved to `mi_ext`) | `16.1.7.0` | -3.93 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | +20.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.2.15` -> `6.2.22` | +164.1 KiB |
| apk | `com.google.android.dialer` | updated | `157.0.718039222` -> `160.0.721057090` | +380.9 KiB |
| apk | `com.mi.appfinder` | updated | `1.0.1-Lollipop` -> `1.1.0` | +63.1 KiB |
| apk | `com.mi.global.shop` | updated | `4.18.1` -> `4.24.1` | -1.15 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.20` -> `13.33.38` | +32.2 KiB |
| apk | `com.miui.euicc` | updated | `3.1.5` -> `3.1.6` | +8.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2025033101(MiVideo-GROM)` -> `2025060103(MiVideo-GROM)` | +2.35 MiB |
| apk | `com.miui.yellowpage` | updated | `16.202505080` -> `16.202507020` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.12.0` -> `16.14.0` | +433.5 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.12` -> `3.6.7.14` | +595.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.36` -> `2.4.48` | -3.04 MiB |
| apk | `com.xiaomi.midrop` | updated | `3.44.22` -> `3.45.50` | -2.81 MiB |
| apk | `com.xiaomi.mipicks` | updated | `36.8.6.0` -> `38.6.2.0` | +2.80 MiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.13` -> `13.2204.15` | +20.0 KiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.822` -> `9.10.826` | +84.0 KiB |
| apk | `com.android.camera` | updated | `6.1.000360.0` -> `6.1.000490.0` | +894.3 KiB |
| apk | `com.android.deskclock` | updated | `16.41.0` -> `16.52.0` | +4.2 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | -192 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.109` -> `25.01.20.110` | +4.0 KiB |
| apk | `com.android.thememanager` | updated | `2.7.7.18-global` -> `2.7.8.28-global` | -2.13 MiB |
| apk | `com.android.updater` | updated | `8.9.3` -> `8.9.4` | +60.0 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240304` -> `V1-240309` | +104.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.51` -> `3.1.0.54` | 0 B |
| apk | `com.milink.service` | updated | `16.1.6.4.2504222021` -> `16.1.6.8.2507071643` | +529.9 KiB |
| apk | `com.miui.accessibility` | updated | `V0.5.4.GL` -> `V0.6.3.GL` | -1 B |
| apk | `com.miui.android.fashiongallery` | updated | `3.15.2` -> `3.22.1` | +1.74 MiB |
| apk | `com.miui.aod` | updated | `RELEASE-2237.1.0.0-06151632` -> `RELEASE-2245.0.0.0-08062104` | +1.59 MiB |
| apk | `com.miui.backup` | updated | `6.5.5.5-OS2` -> `6.5.6.1-OS2` | +36.2 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.2.20` -> `16.0.5.3` | +355.9 KiB |
| apk | `com.miui.calculator` | updated | `15.3.16` -> `15.4.3` | +16.2 KiB |
| apk | `com.miui.cit` | updated | `1.2.4` -> `1.3.1` | +23.0 KiB |
| apk | `com.miui.cleaner` | updated | `815.1.250530.release` -> `818.1.250704.release` | +4.0 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.27.5` -> `1.12.1.6.27.7` | +8.0 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.5.26` -> `1.12.0.5.51` | +1003.0 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-6` -> `1.20.2.5-7` | -1.2 KiB |
| apk | `com.miui.gallery` | updated | `4.2.2.4-global` -> `4.2.2.8-global` | +355.8 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11284-06131502` -> `RELEASE-5.39.40.11580-08071937` | +296.0 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2025053006(MediaViewer-Global-ROM)` -> `v2102250802(MediaViewer-Global-ROM)` | -530 B |
| apk | `com.miui.mishare.connectivity` | updated | `3.7.10.global` -> `3.7.12.global` | +28.1 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.6.2-ALPHA-06111043` -> `4.7.0-ALPHA-08061305` | +25.5 KiB |
| apk | `com.miui.phrase` | updated | `4.0.7` -> `4.0.8` | +4.0 KiB |
| apk | `com.miui.player` | updated | `9.17.04.051315i` -> `9.20.02.073011i` | +5.09 MiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.3.2.0` -> `2.14.4.2.0` | +188.4 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.27-05221454` -> `RELEASE-1.5.2.35-08101614` | +40.1 KiB |
| apk | `com.miui.securitycenter` | updated | `10.9.4-250619.1.1` -> `11.0.2-250806.1.1` | +85.0 KiB |
| apk | `com.miui.securitycore` | updated | `2.3.5-2-250610` -> `2.3.9-2-250729` | +772.6 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +16.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.4.0.1.0` -> `15.4.0.3.0` | +4.0 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.8` -> `G-16.0.5.9` | 0 B |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.08` -> `R-24.11.05.13` | 0 B |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.5.2.60` -> `5.6.1.60` | -9.11 MiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025061011` -> `2.3.2-2025072810` | -1.32 MiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.35` -> `global-16.00.37` | 0 B |
| apk | `com.xiaomi.misettings` | updated | `15.00.0528.01-phone` -> `15.00.0612.00-phone` | -24.1 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.05.14-R` -> `25.08.01-R` | +7.6 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.4.28.1` -> `16.0.4.96.0` | +78.2 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 32 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 2 | 19 | 121 | 0 |
| `odm` | 0 | 0 | 20 | 1155 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 2 | 6 | 89 | 1580 | 42 |
| `system` | 0 | 0 | 225 | 3787 | 209 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 53 | 2349 | 45 |
| `vendor` | 0 | 0 | 33 | 6008 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
