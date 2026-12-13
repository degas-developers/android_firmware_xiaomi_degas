# Firmware Diff: `OS2.0.203.0.VNEIDXM` -> `OS2.0.204.0.VNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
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
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~19 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +6 / -0 / ~837 (14932 unchanged, 755 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Sep 18 13:47:59 UTC 2025
-ro.bootimage.build.date.utc=1758203279
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys
+ro.bootimage.build.date=Tue Oct 14 19:20:57 UTC 2025
+ro.bootimage.build.date.utc=1760469657
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.203.0.VNEIDXM
+ro.bootimage.build.version.incremental=OS2.0.204.0.VNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `1f7a5eee405b` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b4d1356a1999` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `57a38991bf27` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `fed346d6aa96` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `f89fdb90375a` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `5cad2f4fb8da` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `95d71a38c8d9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8d3275251e2b` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `9c3ee0b84467` | - |
| `images/crclist.txt` | changed | 578 B | 578 B | 0 B | `6726e9886a89` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `ca2000b4283b` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `7f2a7fa867da` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `801a44e18beb` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `418d96b5b7c4` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `a1d35143746f` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `ba4a352c6586` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `451cd85f1039` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `492625e900d7` | `54beb40f6_202509181352` -> `54beb40f6_202510141925` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `874f7823a466` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `7f4da24b3dca` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `bee013511db2` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | +976 B | `eca7cce9c7ab` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `4ca4076a277d` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `f680e1748cb3` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `94f076e88ef5` | `20250918-135252` -> `20251014-192516` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `9036f1aac94a` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `de7ed504aeb1` | - |
| `images/sparsecrclist.txt` | changed | 799 B | 799 B | 0 B | `e376ec9ecd35` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `bbbe5e65767c` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `31baf057e9d7` | - |
| `images/super.img` | changed | 7.72 GiB | 7.72 GiB | +1.08 MiB | `8a6b0d820ed5` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `d20a43ba0b2e` | - |
| `images/userdata.img` | changed | 916.51 MiB | 916.51 MiB | 0 B | `0da78406db6d` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `940f2b4f2310` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `d49fdd33e4ca` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `a3c38bb793c1` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `f8d66d2dbdc0` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `88c53d3f6a42` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `88babf0e2b67` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x81dd2f89
-init_boot_a 0x843df6c5
-mcupm_a 0x19c8bf53
-mcf_ota_a 0xc958243a
-gz_a 0xe6ccfe6c
-spmfw_a 0x5c9139b8
-mvpu_algo_a 0xaae21637
-pi_img_a 0x55a5c6d8
-connsys_bt_a 0xe2982f1c
-connsys_gnss_a 0xed30a247
-vbmeta_vendor_a 0x62d39d4a
-connsys_wifi_a 0x603a41ff
-preloader2 0x4849687
-dtbo_a 0xa54ea173
-gpueb_a 0xf70dd8d4
-vbmeta_a 0xf523139e
-scp_a 0xdc50216e
-boot_a 0xb1ee2d35
-preloader1 0x4849687
-lk_a 0x82c50120
-ccu_a 0xabca6f61
-vcp_a 0x508dd0d4
-apusys_a 0x5a09b56
-dpm_a 0x2f04a0c0
-sspm_a 0xc54b7408
-tee_a 0x4f465f3d
-vbmeta_system_a 0x55c47416
-logo_a 0xca5fca13
+vendor_boot_a 0xf114503b
+init_boot_a 0xd866dad6
+mcupm_a 0xda62a192
+mcf_ota_a 0xb406eeb9
+gz_a 0xb7326f1
+spmfw_a 0xe5e9fa5a
+mvpu_algo_a 0xcc000740
+pi_img_a 0x2215fd95
+connsys_bt_a 0xac9a7a2a
+connsys_gnss_a 0xa3fe3f28
+vbmeta_vendor_a 0x595cbec8
+connsys_wifi_a 0x32dcb35a
+preloader2 0xe3881da9
+dtbo_a 0xf35990a9
+gpueb_a 0xd2cf8c5c
+vbmeta_a 0xfd8a5d0b
+scp_a 0x139cf4c
+boot_a 0xdeebb684
+preloader1 0xe3881da9
+lk_a 0x6e11b988
+ccu_a 0xa0babd91
+vcp_a 0xc8c89ed4
+apusys_a 0x5aec2326
+dpm_a 0x55caddb5
+sspm_a 0x7be6bfec
+tee_a 0xcf94b372
+vbmeta_system_a 0xa6c69016
+logo_a 0xcc66114
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x379af29d 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x4690f784 0xb01900da 0x866d1a4e 0xe3bfb0f7 0x620a3b61 0xdddcdc17 0x51786870 0xc06c45ed 0xf3c26445 0x35280c01 0xfa8ec01c 0x1a930abd 0x7c05ca3b 0xd2bd42e5 0x4ec36c48 0xa0853cdb 0x5cd70a90 0x3969645d 0xafa9c77e 0x53c13764 0x3cb67787 0xef0a0005 0xf46796bb 0xcb25ea4d 0xd067d868 0xde430c83 0xfaa17380 0x42eaa43b 0x4d2dd38c 0x75440863 0xa4ec5c68 0x174a3efa 0x4cd2265 0xb4dfdc1b 0x395569b4 0xa898e8a9 0xda26c17d 0x4720318e 0x4db786ce 0x95379511 0xf7c864 0xb5a9dc7b 0x3a77e93 0xc879bbe0 0xf654178d 0xa9cd4fc0 0x1347ead1 0x7a2902ce 0x3c063b7 0xcf50a6f7 0x4fe1bec4 0x12878545 0x2f34af60 0x2665473b 0xbfffd961 0xeadc5a9c
-userdata 8 0xfd68b63f 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
+super 62 0x7abcd8c 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x5504c936 0x5e2e2b21 0x866d1a4e 0x32da749e 0x5acf4e01 0xaad70a21 0x614956df 0xfac68d8f 0xdd01bc9d 0x46cc7399 0xd9b2e33 0x45c62f5b 0x87e2bb8c 0x8fbe2ced 0x4faeadf8 0xd118fe42 0x87f30b97 0x1644e56 0xcb108f5f 0x48f92d5f 0xd91fdf41 0x463f7116 0xe488683 0xe6aa1d06 0xa49fc629 0xff7626d5 0x3ae5b024 0xc2b1b6af 0x97330300 0x19af01c9 0x55596119 0x90c4e42f 0x86464024 0x416960b3 0xdc63d870 0xdd2ec65b 0xdd3fe9f0 0x7c993d68 0xd94f177f 0x6d6dba39 0x14131db4 0xe0f08719 0x831e897c 0x2ce52e4c 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0x154b6b9b 0x9db51d27 0xfcafaceb 0x632dd24 0x24b8a88f 0x40a779ef 0xd907e744 0x6bd4817c
+userdata 8 0x7231b0ef 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 846.43 MiB | 845.22 MiB | -1.21 MiB | 142 -> 142 |
| `odm` | `main_a` | unchanged | 887.48 MiB | 887.48 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 2.99 GiB | +1.05 MiB | 1671 -> 1671 |
| `system` | `main_a` | unchanged | 782.15 MiB | 782.15 MiB | 0 B | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 695.84 MiB | 697.09 MiB | +1.25 MiB | 2402 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -8.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.202.0.VNEIDXM` | `OS2.0.203.0.VNEIDXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `product` | `debug.extractor.ignore_version` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-09-01` | `2025-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-09-01` | `2025-10-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Sep 18 13:47:59 UTC 2025` | `Tue Oct 14 19:20:57 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1758203279` | `1760469657` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Sep 18 13:47:59 UTC 2025` | `Tue Oct 14 19:20:57 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1758203279` | `1760469657` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `product` | `ro.product.build.date` | `Thu Sep 18 21:50:39 CST 2025` | `Wed Oct 15 03:26:24 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1758203439` | `1760469984` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `system` | `ro.build.date` | `Thu Sep 18 21:50:23 CST 2025` | `Wed Oct 15 03:26:09 CST 2025` |
| `system` | `ro.build.date.utc` | `1758203423` | `1760469969` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.203.0.VNEIDXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.204.0.VNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-788596-wjgj7-qdqpd-fg06z` | `pangu-build-component-system-308499-pdq1k-pws81-32fkk` |
| `system` | `ro.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `system` | `ro.system.build.date` | `Thu Sep 18 21:50:23 CST 2025` | `Wed Oct 15 03:26:09 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1758203423` | `1760469969` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Sep 18 13:47:59 UTC 2025` | `Tue Oct 14 19:20:57 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1758203279` | `1760469657` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Sep 18 21:50:23 CST 2025` | `Wed Oct 15 03:26:09 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1758203423` | `1760469969` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Sep 18 13:47:59 UTC 2025` | `Tue Oct 14 19:20:57 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1758203279` | `1760469657` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Sep 18 13:47:59 UTC 2025` | `Tue Oct 14 19:20:57 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1758203279` | `1760469657` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.203.0.VNEIDXM` | `OS2.0.204.0.VNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNEIDXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~20)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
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
| `mi_ext` | 0 | 0 | 6 | 136 | 0 |
| `odm` | 0 | 0 | 20 | 1155 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 84 | 1587 | 71 |
| `system` | 0 | 0 | 459 | 3553 | 452 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 6 | 0 | 239 | 2163 | 232 |
| `vendor` | 0 | 0 | 24 | 6017 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
