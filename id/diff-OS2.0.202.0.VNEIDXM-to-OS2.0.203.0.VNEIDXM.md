# Firmware Diff: `OS2.0.202.0.VNEIDXM` -> `OS2.0.203.0.VNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| Build Date | 2025-08-14 | 2025-09-18 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-08-01 | 2025-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 41 total (41 modified, 0 added, 0 removed; 19 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~82 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +8 / -8 / ~1041 (14720 unchanged, 864 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~2 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 2 changed modules (binary updated, vermagic unchanged: `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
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
-ro.bootimage.build.date=Wed Aug 13 14:50:53 UTC 2025
-ro.bootimage.build.date.utc=1755096653
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys
+ro.bootimage.build.date=Thu Sep 18 13:47:59 UTC 2025
+ro.bootimage.build.date.utc=1758203279
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.202.0.VNEIDXM
+ro.bootimage.build.version.incremental=OS2.0.203.0.VNEIDXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (41 total: 41 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `aec5852d1d01` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `ca6c11670be6` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `990b244d9cd0` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b2683f308cff` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `50af455fd10a` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `91ae2e4bf2bf` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `8a1ca175d162` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `602bd2b4a672` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `265dda94d90b` | - |
| `images/crclist.txt` | changed | 579 B | 578 B | -1 B | `2dbadf2cf8f0` | - |
| `images/download_agent/DA_BR.bin` | changed | 1.16 MiB | 1.18 MiB | +23.2 KiB | `8a3ea1c154fa` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 491 B | +95 B | `0ec4d41c6591` | - |
| `images/download_agent/flash.xsd` | changed | 715 B | 833 B | +118 B | `fed084825c58` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `0d921547abba` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `408b4fb4dfe1` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `28e14580959a` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `38a92b8ac6ad` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `b5af431bac5a` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `526cc3f1cb2b` | - |
| `images/lk.img` | changed | 3.50 MiB | 3.51 MiB | +8.0 KiB | `7d1db37fa01d` | `34eb61da4_202508131455` -> `54beb40f6_202509181352` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `a155bcafb555` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `7983bd47c4e8` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `36fa111fd455` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | +1.5 KiB | `610e81683873` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `2ab308a58421` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `c823eaa1f859` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.1 KiB | +80 B | `606585910067` | `20250813-145541` -> `20250918-135252` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `33f811276595` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `4103529b3066` | - |
| `images/sparsecrclist.txt` | changed | 798 B | 799 B | +1 B | `bd1168438ee4` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `df95fa79fb25` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `fbe58ab78add` | - |
| `images/super.img` | changed | 7.71 GiB | 7.72 GiB | +9.70 MiB | `83cbe035de9d` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `0ed176039a83` | - |
| `images/userdata.img` | changed | 916.51 MiB | 916.51 MiB | 0 B | `82045c674461` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `1538f93e6f36` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `5650ec6cef59` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `2906c2fee9a4` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `9833b86a40d5` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `faeccebd7780` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `ef9d88e00f24` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xd2f87d9f
-init_boot_a 0x27891917
-mcupm_a 0x2f28b29c
-mcf_ota_a 0xa10b51f9
-gz_a 0x7bc47989
-spmfw_a 0x525a5961
-mvpu_algo_a 0x5b52f27b
-pi_img_a 0x2949fd0c
-connsys_bt_a 0x18944700
-connsys_gnss_a 0x448949a8
-vbmeta_vendor_a 0xa13b7f71
-connsys_wifi_a 0xb9dde16c
-preloader2 0xe14259b8
-dtbo_a 0xb609b2a7
-gpueb_a 0xc68f6227
-vbmeta_a 0x26561a08
-scp_a 0x403546a1
-boot_a 0xa6ffe999
-preloader1 0xe14259b8
-lk_a 0x406347ea
-ccu_a 0x2a577ad
-vcp_a 0xc0e0630d
-apusys_a 0xbbba7435
-dpm_a 0xeb64a407
-sspm_a 0xadcca0b7
-tee_a 0xd894b1fd
-vbmeta_system_a 0xdcaf9934
-logo_a 0xe4f74e9
+vendor_boot_a 0x81dd2f89
+init_boot_a 0x843df6c5
+mcupm_a 0x19c8bf53
+mcf_ota_a 0xc958243a
+gz_a 0xe6ccfe6c
+spmfw_a 0x5c9139b8
+mvpu_algo_a 0xaae21637
+pi_img_a 0x55a5c6d8
+connsys_bt_a 0xe2982f1c
+connsys_gnss_a 0xed30a247
+vbmeta_vendor_a 0x62d39d4a
+connsys_wifi_a 0x603a41ff
+preloader2 0x4849687
+dtbo_a 0xa54ea173
+gpueb_a 0xf70dd8d4
+vbmeta_a 0xf523139e
+scp_a 0xdc50216e
+boot_a 0xb1ee2d35
+preloader1 0x4849687
+lk_a 0x82c50120
+ccu_a 0xabca6f61
+vcp_a 0x508dd0d4
+apusys_a 0x5a09b56
+dpm_a 0x2f04a0c0
+sspm_a 0xc54b7408
+tee_a 0x4f465f3d
+vbmeta_system_a 0x55c47416
+logo_a 0xca5fca13
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x492ed0d8 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x950d1dca 0x89913a5e 0x9a0d6b7a 0x8f786a2a 0x959dd3ad 0xc629c612 0xc4315d09 0xb69054a7 0x4294ff1e 0x4112f2db 0xd7f71cfc 0x6f321fed 0xef6543c8 0x3ad8d1a4 0xab607edb 0x33796715 0xc3133415 0xa413c08 0xe7d68cca 0x63130337 0x2f8cd8d4 0x5c2cdfbc 0x2006a692 0x249d146e 0x71ec0309 0x45ba54a0 0x7d1ca1f4 0x8cb66e51 0x1f24eefd 0xb8e88475 0x119e81f3 0xebc7b79a 0x8cd42d4d 0xa6255b4 0xb0bdc00f 0x5bf231b3 0xf2433fa4 0x8fd87a68 0x465cfbc7 0xef050835 0x1675a0b3 0xbcaa01ef 0x45bccf8 0x230e827 0xe27a2c80 0xd41589d6 0x497d5295 0xa08f8413 0x2f88a637 0x44fd5fd 0xc3dfd6e0 0x56132a73 0xc89d07d6 0x54e422e1 0x1430eab6 0x101bec83
-userdata 8 0x2bd1585 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
+super 62 0x379af29d 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x4690f784 0xb01900da 0x866d1a4e 0xe3bfb0f7 0x620a3b61 0xdddcdc17 0x51786870 0xc06c45ed 0xf3c26445 0x35280c01 0xfa8ec01c 0x1a930abd 0x7c05ca3b 0xd2bd42e5 0x4ec36c48 0xa0853cdb 0x5cd70a90 0x3969645d 0xafa9c77e 0x53c13764 0x3cb67787 0xef0a0005 0xf46796bb 0xcb25ea4d 0xd067d868 0xde430c83 0xfaa17380 0x42eaa43b 0x4d2dd38c 0x75440863 0xa4ec5c68 0x174a3efa 0x4cd2265 0xb4dfdc1b 0x395569b4 0xa898e8a9 0xda26c17d 0x4720318e 0x4db786ce 0x95379511 0xf7c864 0xb5a9dc7b 0x3a77e93 0xc879bbe0 0xf654178d 0xa9cd4fc0 0x1347ead1 0x7a2902ce 0x3c063b7 0xcf50a6f7 0x4fe1bec4 0x12878545 0x2f34af60 0x2665473b 0xbfffd961 0xeadc5a9c
+userdata 8 0xfd68b63f 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 841.69 MiB | 846.43 MiB | +4.74 MiB | 142 -> 142 |
| `odm` | `main_a` | unchanged | 887.48 MiB | 887.48 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.98 GiB | 2.99 GiB | +4.98 MiB | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.16 MiB | 782.15 MiB | -12.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 695.83 MiB | 695.84 MiB | +8.0 KiB | 2402 -> 2402 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +8.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.16 MiB | 17.15 MiB | -4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.201.0.VNEIDXM` | `OS2.0.202.0.VNEIDXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `system` | `ro.build.version.security_patch` | changed | `2025-08-01` | `2025-09-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-08-01` | `2025-09-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Aug 13 14:50:53 UTC 2025` | `Thu Sep 18 13:47:59 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1755096653` | `1758203279` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Aug 13 14:50:53 UTC 2025` | `Thu Sep 18 13:47:59 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1755096653` | `1758203279` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `product` | `ro.product.build.date` | `Wed Aug 13 22:52:49 CST 2025` | `Thu Sep 18 21:50:39 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1755096769` | `1758203439` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `system` | `ro.build.date` | `Wed Aug 13 22:52:36 CST 2025` | `Thu Sep 18 21:50:23 CST 2025` |
| `system` | `ro.build.date.utc` | `1755096756` | `1758203423` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.202.0.VNEIDXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.203.0.VNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-732467-p93rq-769zn-tbgf9` | `pangu-build-component-system-788596-wjgj7-qdqpd-fg06z` |
| `system` | `ro.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `system` | `ro.system.build.date` | `Wed Aug 13 22:52:36 CST 2025` | `Thu Sep 18 21:50:23 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1755096756` | `1758203423` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Aug 13 14:50:53 UTC 2025` | `Thu Sep 18 13:47:59 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1755096653` | `1758203279` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Aug 13 22:52:36 CST 2025` | `Thu Sep 18 21:50:23 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1755096756` | `1758203423` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Aug 13 14:50:53 UTC 2025` | `Thu Sep 18 13:47:59 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1755096653` | `1758203279` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Aug 13 14:50:53 UTC 2025` | `Thu Sep 18 13:47:59 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1755096653` | `1758203279` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.202.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~84)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | +4.0 KiB |
| apk | `com.android.mms` | updated | `15.0.0.52` -> `15.0.0.52` | +16.0 KiB |
| apk | `com.android.soundrecorder` | updated | `6.2.22` -> `6.2.22` | +64.0 KiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.667532867` -> `1.0.776555963` | +3.17 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20241120_00_RC07.phone_dynamic` -> `messages.android_20250603_02_RC10.phone_dynamic` | +6.14 MiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.696479765` -> `1.0.release.763775935` | +294.3 KiB |
| apk | `com.google.android.contacts` | updated | `4.40.48.672619802` -> `4.58.27.775291202` | +2.04 MiB |
| apk | `com.google.android.dialer` | updated | `160.0.721057090` -> `180.0.771769344` | +2.52 MiB |
| apk | `com.mi.appfinder` | updated | `1.1.0` -> `1.1.1` | +60.0 KiB |
| apk | `com.mi.global.bbs` | updated | `5.4.19` -> `5.4.23` | +384.3 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.30.4-gn` -> `14.39.0.1-gn` | -5.53 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.38` -> `13.33.39` | +44.0 KiB |
| apk | `com.miui.huanji` | updated | `4.5.1.6` -> `4.5.2.2` | +180.1 KiB |
| apk | `com.miui.thirdappassistant` | updated | `5.5-global` -> `5.5-global` | +64.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2025060103(MiVideo-GROM)` -> `2025060103(MiVideo-GROM)` | +544.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.0` -> `16.14.0` | +24.0 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.14` -> `3.6.7.18` | +116.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.48` -> `2.4.60` | -197.6 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.45.50` -> `3.45.50` | +160.0 KiB |
| apk | `com.xiaomi.mipicks` | updated | `38.6.2.0` -> `39.6.6.1` | +232.7 KiB |
| apk | `com.xiaomi.mircs` | updated | `15.0.0.2` -> `15.0.0.2` | +64.0 KiB |
| apk | `com.xiaomi.payment` | updated | `1.13.0-global` -> `1.14.0-global` | -20.3 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.15` -> `13.2204.15` | +64.0 KiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.826` -> `9.10.830` | +240.0 KiB |
| apk | `com.android.angle` | updated | `100` -> `100` | +104.0 KiB |
| apk | `com.android.camera` | updated | `6.1.000490.0` -> `6.1.000590.1` | +599.3 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | +471.9 KiB |
| apk | `com.android.thememanager` | updated | `2.7.8.28-global` -> `2.7.8.31-global` | -4.16 MiB |
| apk | `com.android.updater` | updated | `8.9.4` -> `8.9.5` | +32.0 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240309` -> `V1-240312` | -203.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.54` -> `3.1.0.56` | +112.1 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.23.0` -> `1.0.23.0` | +24.0 KiB |
| apk | `com.milink.service` | updated | `16.1.6.8.2507071643` -> `16.1.6.9.2508221852` | +141.4 KiB |
| apk | `com.miui.accessibility` | updated | `V0.6.3.GL` -> `V0.6.6.GL` | +1 B |
| apk | `com.miui.android.fashiongallery` | updated | `3.22.1` -> `3.23.2` | +1.15 MiB |
| apk | `com.miui.aod` | updated | `RELEASE-2245.0.0.0-08062104` -> `RELEASE-2247.0.0.0-09031049` | -841.0 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.5.3` -> `16.0.5.3` | +24.0 KiB |
| apk | `com.miui.calculator` | updated | `15.4.3` -> `15.4.3` | +16.0 KiB |
| apk | `com.miui.cit` | updated | `1.3.1` -> `1.3.1` | +8.0 KiB |
| apk | `com.miui.cleaner` | updated | `818.1.250704.release` -> `818.1.250704.release` | +296.0 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.27.7` -> `1.12.1.6.28.2` | 0 B |
| apk | `com.miui.core` | updated | `1.20.2.5-7` -> `1.20.2.5-7` | +24.0 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.15.3.0-global` -> `2.0.27.1.0-global` | -738.9 KiB |
| apk | `com.miui.gallery` | updated | `4.2.2.8-global` -> `4.2.2.8-global` | +184.0 KiB |
| apk | `com.miui.global.packageinstaller` | updated | `3.4.2` -> `3.5.6` | +5.97 MiB |
| apk | `com.miui.guardprovider` | updated | `2.1.1-20250604.1` -> `2.1.1-20250604.1` | +24.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11580-08071937` -> `RELEASE-5.39.40.11691-09151857` | +88.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.10.0.8.1-global` -> `1.10.0.8.1-global` | +360.0 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2102250802(MediaViewer-Global-ROM)` -> `v2102250902(MediaViewer-Global-ROM)` | +134.3 KiB |
| apk | `com.miui.miservice` | updated | `15.0.0.7.gb` -> `15.0.0.7.gb` | +24.0 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `3.7.12.global` -> `3.7.12.global` | +40.0 KiB |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250604` -> `15-3.0-2-20250821` | +30.9 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.7.0-ALPHA-08061305` -> `4.7.0-ALPHA-08061305` | +104.0 KiB |
| apk | `com.miui.msa.global` | updated | `2024.01.02.00-release` -> `2024.01.02.00-release` | +40.0 KiB |
| apk | `com.miui.notes` | updated | `1.3.1.3` -> `1.3.1.3` | +120.0 KiB |
| apk | `com.miui.phrase` | updated | `4.0.8` -> `4.0.9` | 0 B |
| apk | `com.miui.player` | updated | `9.20.02.073011i` -> `9.24.01.082915i` | +3.85 MiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.35-08101614` -> `RELEASE-1.5.2.39-09151700` | +31.9 KiB |
| apk | `com.miui.securitycenter` | updated | `11.0.2-250806.1.1` -> `11.1.0-250911.1.1` | +522.4 KiB |
| apk | `com.miui.securitycore` | updated | `2.3.9-2-250729` -> `2.4.1-2-250826` | +37.9 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.9` -> `G-16.0.6.0` | +20.0 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.6.1.60` -> `5.6.1.60` | +96.0 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025072810` -> `2.3.2-2025072810` | +280.0 KiB |
| apk | `com.xiaomi.cameratools` | updated | `25.02.18.14.0` -> `25.02.18.14.0` | +280.0 KiB |
| apk | `com.xiaomi.discover` | updated | `25.03.28.832` -> `25.03.28.832` | +64.0 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.2.146.10` -> `4.2.146.10` | +24.0 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.37` -> `global-16.00.37` | +40.0 KiB |
| apk | `com.xiaomi.misettings` | updated | `15.00.0612.00-phone` -> `15.00.0821.02-phone` | +100.2 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.08.01-R` -> `25.08.01-R` | +16.0 KiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241025` -> `1.2.241025` | +32.0 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.4.96.0` -> `16.0.5.13.0` | +37.1 KiB |
| apk | `com.android.managedprovisioning` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.printspooler` | updated | `15` -> `15` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 10 symbol ABI changed, 30 rebuilt)</summary>

- Symbols changed `system/system/lib/libmediautils.so`: -exports (1): `_ZN7android2spINS_14IAppOpsServiceEED2Ev`; +imports (3): `_ZN7android10permission17PermissionChecker44checkPermissionForDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android13AppOpsManager14startOpNoThrowEiiRKNS_8String16EbRKNSt3__18optionalIS1_EES3_`, `_ZN7android13AppOpsManager8finishOpEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`; +exports (1): `_ZN7android18isRecordOpRequiredE14audio_source_t`; -imports (1): `_ZN7android13AppOpsManager18permissionToOpCodeERKNS_8String16E`
- Symbols changed `system/system/lib64/libmediautils.so`: +imports (3): `_ZN7android10permission17PermissionChecker44checkPermissionForDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android13AppOpsManager14startOpNoThrowEiiRKNS_8String16EbRKNSt3__18optionalIS1_EES3_`, `_ZN7android13AppOpsManager8finishOpEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`; +exports (1): `_ZN7android18isRecordOpRequiredE14audio_source_t`; -imports (1): `_ZN7android13AppOpsManager18permissionToOpCodeERKNS_8String16E`
- Symbols changed `vendor/lib/nfc_nci.nqx.default.hw.so`: +imports (2): `getpid`, `kill`
- Symbols changed `vendor/lib64/nfc_nci.nqx.default.hw.so`: +imports (2): `getpid`, `kill`
- Symbols changed `system/system/bin/audioserver`: +imports (1): `_ZN7android18isRecordOpRequiredE14audio_source_t`
- Symbols changed `vendor/lib64/libmicamera_hal_core.so`: +imports (1): `strcmp`
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: +exports (2): `_ZTVN7android17compositionengine4impl7planner16OutputLayerStateIbLNS2_15LayerStateFieldE4194304EEE`, `_ZTVNSt3__110__function6__funcIN7android17compositionengine4impl7planner10LayerState16mIsBlursDisabledMUlT_E_ENS_9allocatorIS9_EEFbPKNS3_11OutputLayerEEEE`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: +exports (2): `_ZTVN7android17compositionengine4impl7planner16OutputLayerStateIbLNS2_15LayerStateFieldE4194304EEE`, `_ZTVNSt3__110__function6__funcIN7android17compositionengine4impl7planner10LayerState16mIsBlursDisabledMUlT_E_ENS_9allocatorIS9_EEFbPKNS3_11OutputLayerEEEE`
- Symbols changed `system/system/lib/android_location_flags_c_lib.so`: +exports (1): `android_location_flags_update_is_in_emergency_before_on_register`
- Symbols changed `system/system/lib64/android_location_flags_c_lib.so`: +exports (1): `android_location_flags_update_is_in_emergency_before_on_register`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 2 | 25 | 115 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 6 | 131 | 1534 | 83 |
| `system` | 0 | 0 | 572 | 3440 | 540 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 261 | 2141 | 241 |
| `vendor` | 0 | 0 | 28 | 6013 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
