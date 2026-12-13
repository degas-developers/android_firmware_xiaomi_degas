# Firmware Diff: `OS2.0.204.0.VNERUXM` -> `OS2.0.205.0.VNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| Build Date | 2025-09-18 | 2025-10-15 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-09-01 | 2025-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 6 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~22 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +6 / -0 / ~840 (14908 unchanged, 755 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Sep 18 13:52:42 UTC 2025
-ro.bootimage.build.date.utc=1758203562
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys
+ro.bootimage.build.date=Tue Oct 14 19:04:58 UTC 2025
+ro.bootimage.build.date.utc=1760468698
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.204.0.VNERUXM
+ro.bootimage.build.version.incremental=OS2.0.205.0.VNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `f4fd30be1968` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b4d1356a1999` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `57a38991bf27` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `294827c7035b` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `d8d531a6a46d` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `5cad2f4fb8da` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `95d71a38c8d9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8d3275251e2b` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `26803933144e` | - |
| `images/crclist.txt` | changed | 579 B | 579 B | 0 B | `ab0e9616ecde` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `ca8a65194a05` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `7f2a7fa867da` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `087af140c723` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `418d96b5b7c4` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `a1d35143746f` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `ba4a352c6586` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `777073de3b54` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `c86de836d3b2` | `54beb40f6_202509181357` -> `54beb40f6_202510141910` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `874f7823a466` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `a4d54adb5ee0` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `bee013511db2` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | +4.9 KiB | `e96c9e4ef1bc` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `3eab8a88c478` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `f680e1748cb3` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `e97d166bb102` | `20250918-135742` -> `20251014-191051` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `913db6ae9f91` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `2a363a97f4b8` | - |
| `images/sparsecrclist.txt` | changed | 859 B | 854 B | -5 B | `5d802f12513d` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `bbbe5e65767c` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `31baf057e9d7` | - |
| `images/super.img` | changed | 7.57 GiB | 7.57 GiB | +1.10 MiB | `f55b1fa7a021` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `8ffe04350d6f` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `47595bc8c318` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `91a0180150ba` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0771e07020a8` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `dbd264837ed3` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `f8d66d2dbdc0` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `a8b75c658125` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `e15d4ee76371` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x5fa534b5
-init_boot_a 0x562b7f11
-mcupm_a 0x19c8bf53
-mcf_ota_a 0x229109d9
-gz_a 0xe6ccfe6c
-spmfw_a 0x5c9139b8
-mvpu_algo_a 0xdf87d69d
-pi_img_a 0x55a5c6d8
-connsys_bt_a 0xe2982f1c
-connsys_gnss_a 0xed30a247
-vbmeta_vendor_a 0x96ce71d5
-connsys_wifi_a 0x603a41ff
-preloader2 0xe8aba172
-dtbo_a 0x839d6dca
-gpueb_a 0xf70dd8d4
-vbmeta_a 0x9bff230
-scp_a 0xed10fc83
-boot_a 0x7c85029e
-preloader1 0xe8aba172
-lk_a 0x1142c209
-ccu_a 0x4cedfaab
-vcp_a 0x508dd0d4
-apusys_a 0x5a09b56
-dpm_a 0x2f04a0c0
-sspm_a 0xc54b7408
-tee_a 0xec4babf7
-vbmeta_system_a 0x653c5c50
-logo_a 0xca5fca13
+vendor_boot_a 0xe38a9c9c
+init_boot_a 0x79d25a88
+mcupm_a 0xda62a192
+mcf_ota_a 0x603a6d23
+gz_a 0xb7326f1
+spmfw_a 0xe5e9fa5a
+mvpu_algo_a 0x44a44ee4
+pi_img_a 0x2215fd95
+connsys_bt_a 0xac9a7a2a
+connsys_gnss_a 0xa3fe3f28
+vbmeta_vendor_a 0xa2a3365c
+connsys_wifi_a 0x32dcb35a
+preloader2 0xfbe98542
+dtbo_a 0x54cdeeaf
+gpueb_a 0xd2cf8c5c
+vbmeta_a 0x4845a8f0
+scp_a 0x96cf692e
+boot_a 0xb8a4a197
+preloader1 0xfbe98542
+lk_a 0xe3c77d25
+ccu_a 0x1bd40d4c
+vcp_a 0xc8c89ed4
+apusys_a 0x5aec2326
+dpm_a 0x55caddb5
+sspm_a 0x7be6bfec
+tee_a 0xdc7f0eae
+vbmeta_system_a 0x3d465430
+logo_a 0xcc66114
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0xfc442579 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x8465ce64 0xb117e9ab 0x866d1a4e 0xe3bfb0f7 0x620a3b61 0xdddcdc17 0x51786870 0xc06c45ed 0xf3c26445 0x35280c01 0xfa8ec01c 0x1a930abd 0x7c05ca3b 0xd2bd42e5 0x4ec36c48 0xa0853cdb 0x5cd70a90 0x3969645d 0xafa9c77e 0x53c13764 0x3cb67787 0xef0a0005 0xf46796bb 0xcb25ea4d 0xd17c6b2d 0xde430c83 0xfaa17380 0x42eaa43b 0x618bf26d 0x75440863 0xf5eda088 0xcb72927c 0xe4741722 0xb4dfdc1b 0x395569b4 0xa898e8a9 0x8aabf90f 0xd62b19a6 0x380593cc 0xe040bd5b 0x8608df75 0x2051d8a1 0xd83f4035 0x4a26ab0c 0x91d06038 0xf2336520 0x4f05fafb 0xefe94700 0xe024bd51 0xd5b1909e 0x23c1d5ea 0xfc28651 0x76762bf1 0xb6b825d2 0xb4f0dfd
-userdata 14 0x3b09fad6 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
+super 61 0x93fbb32d 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0xbb701f75 0xca1e6cb8 0x866d1a4e 0x32da749e 0x5acf4e01 0xaad70a21 0x614956df 0xfac68d8f 0xdd01bc9d 0x46cc7399 0xd9b2e33 0x45c62f5b 0x87e2bb8c 0x8fbe2ced 0x4faeadf8 0xd118fe42 0x87f30b97 0x1644e56 0xcb108f5f 0x48f92d5f 0xd91fdf41 0x463f7116 0xe488683 0xe6aa1d06 0x97bd2e94 0xff7626d5 0x3ae5b024 0xc2b1b6af 0xf00a5fa9 0x19af01c9 0x41a1bf43 0x754c61f5 0xd7b3f7e6 0x416960b3 0xdc63d870 0xdd2ec65b 0x17a36b8a 0x3eedfd8 0x9ac1c6d5 0xb05072c5 0x7e6726e4 0xccfcd41d 0x92ac4ca8 0x875c66db 0xf59d650 0x74779dc2 0x9f7e4d87 0x67244d41 0xc8192ee3 0xaa84f2b3 0x431ffa8a 0xc090ff 0x92c62872 0xca471e0a 0xce399725
+userdata 14 0xa9a9abac 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 689.64 MiB | 688.43 MiB | -1.20 MiB | 121 -> 121 |
| `odm` | `main_a` | resized | 887.48 MiB | 887.49 MiB | +4.0 KiB | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 2.99 GiB | +1.05 MiB | 1671 -> 1671 |
| `system` | `main_a` | unchanged | 782.15 MiB | 782.15 MiB | 0 B | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 695.84 MiB | 697.09 MiB | +1.25 MiB | 2402 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +8.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.16 MiB | 17.16 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.203.0.VNERUXM` | `OS2.0.204.0.VNERUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `10` | `11` |
| `product` | `debug.extractor.ignore_version` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-09-01` | `2025-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-09-01` | `2025-10-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Sep 18 13:52:42 UTC 2025` | `Tue Oct 14 19:04:58 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1758203562` | `1760468698` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Sep 18 13:52:42 UTC 2025` | `Tue Oct 14 19:04:58 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1758203562` | `1760468698` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `product` | `ro.product.build.date` | `Thu Sep 18 21:56:03 CST 2025` | `Wed Oct 15 03:07:12 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1758203763` | `1760468832` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `system` | `ro.build.date` | `Thu Sep 18 21:55:43 CST 2025` | `Wed Oct 15 03:06:56 CST 2025` |
| `system` | `ro.build.date.utc` | `1758203743` | `1760468816` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.204.0.VNERUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-788601-rc334-g07rj-fgw0s` | `pangu-build-component-system-820700-b5mk4-qx4zm-4rlml` |
| `system` | `ro.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `system` | `ro.system.build.date` | `Thu Sep 18 21:55:43 CST 2025` | `Wed Oct 15 03:06:56 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1758203743` | `1760468816` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Sep 18 13:52:42 UTC 2025` | `Tue Oct 14 19:04:58 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1758203562` | `1760468698` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Sep 18 21:55:43 CST 2025` | `Wed Oct 15 03:06:56 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1758203743` | `1760468816` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Sep 18 13:52:42 UTC 2025` | `Tue Oct 14 19:04:58 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1758203562` | `1760468698` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Sep 18 13:52:42 UTC 2025` | `Tue Oct 14 19:04:58 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1758203562` | `1760468698` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~23)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.contacts` | updated | `16.8.05.24` -> `16.8.05.25` | +4.0 KiB |
| apk | `com.android.incallui` | updated | `4.0.1.146` -> `4.0.1.147` | +4.0 KiB |
| apk | `com.android.soundrecorder` | updated | `6.1.2.4` -> `6.1.2.6` | +40.0 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.1-gn` -> `14.39.0.3-gn` | +8.0 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.39` -> `13.33.42` | +8.0 KiB |
| apk | `com.miui.euicc` | updated | `3.1.6` -> `3.2.2.1` | -671.3 KiB |
| apk | `com.miui.huanji` | updated | `4.5.2.2` -> `4.5.2.4` | +8.1 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.0` -> `16.14.1` | -527.9 KiB |
| apk | `com.android.deskclock` | updated | `16.52.0` -> `16.53.0` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240312` -> `V1-240314` | +1 B |
| apk | `com.miui.android.fashiongallery` | updated | `3.23.2` -> `3.23.4` | -578.6 KiB |
| apk | `com.miui.backup` | updated | `6.5.6.1-OS2` -> `6.5.6.2-OS2` | 0 B |
| apk | `com.miui.gallery` | updated | `4.2.2.8-global` -> `4.2.3.1-global` | +1.58 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11691-09151857` -> `RELEASE-5.39.40.11735-10030227` | +12.2 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.7.0-ALPHA-08061305` -> `4.7.1-ALPHA-09241622` | -686 B |
| apk | `com.miui.notification` | updated | `1.1.6.99` -> `1.1.8.18` | +16.1 KiB |
| apk | `com.miui.player` | updated | `9.24.01.082915i` -> `9.24.05.091817i` | +276.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.4.0.3.0` -> `15.4.0.6.0` | 0 B |
| apk | `miui.systemui.plugin` | updated | `16.0.5.13.0` -> `16.0.5.18.0` | -2.6 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.mediatek.ims` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+4 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 16 rebuilt)</summary>

- Added `system_ext/lib/extractors/libglmidiextractor.so` (arm)
- Added `system_ext/lib/extractors/libglmp4extractor.so` (arm)
- Added `system_ext/lib64/extractors/libglmidiextractor.so` (aarch64)
- Added `system_ext/lib64/extractors/libglmp4extractor.so` (aarch64)

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 9 | 112 | 0 |
| `odm` | 0 | 0 | 20 | 1155 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 84 | 1587 | 71 |
| `system` | 0 | 0 | 459 | 3553 | 452 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 6 | 0 | 239 | 2163 | 232 |
| `vendor` | 0 | 0 | 24 | 6017 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
