# Firmware Diff: `OS3.0.4.0.WNEEUXM` -> `OS3.0.6.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| Build Date | 2025-11-26 | 2026-01-04 |
| HyperOS | 3.0 | 3.0 |
| Android | 16.0 | 16.0 |
| Security Patch | 2025-11-01 | 2025-12-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 7 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~144 |
| APEX modules added / removed / updated | +0 / -0 / ~28 |
| Partition filesystem entries | +37 / -12 / ~1602 (14957 unchanged, 1094 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~3 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~6 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 6 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/mediatek-drm.ko`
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
@@ -8,11 +8,11 @@
 ro.product.bootimage.model=missi
 ro.product.bootimage.name=missi
-ro.bootimage.build.date=Wed Nov 26 10:51:41 CST 2025
-ro.bootimage.build.date.utc=1764125501
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Sun Jan  4 17:18:12 CST 2026
+ro.bootimage.build.date.utc=1767518292
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.4.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.6.0.WNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `ed80e7bfd8ae` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `19d52486d662` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `552c1e742704` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e9ee1fe778f6` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `f6e4559ce62b` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `90e9fc4c0d99` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `4bdce5724830` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `b7a593837211` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `f3f5b78b6ff1` | - |
| `images/crclist.txt` | changed | 577 B | 578 B | +1 B | `6dfdffcab1b1` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `0290be804226` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `ff6a1bc7c181` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `233e5e2cc121` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `e4f410044984` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `adc04ca03b18` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `24f2f52c3734` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c9fbc585fb2c` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `75cd0b41ad8a` | `9a88f8972_202511260253` -> `84c6ff760_202601040917` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `14fa399d7564` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `73d7e8bb241b` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `f047faf2caee` | - |
| `images/modem.img` | changed | 87.32 MiB | 87.30 MiB | -19.6 KiB | `02dcbb3e5f61` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P33`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P33_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35_2026` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `45b4ca02eebc` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `6490ddb8d2e4` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `dc0bac9eaab2` | `20251126-025322` -> `20260104-091757` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `a411d82915f7` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `949ac115ed2d` | - |
| `images/sparsecrclist.txt` | changed | 846 B | 855 B | +9 B | `6ce77e0f57e7` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ba00c43fbd18` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `21ba81eb8d15` | - |
| `images/super.img` | changed | 8.17 GiB | 8.25 GiB | +87.71 MiB | `8e9a9b8919fd` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2ba56aaa19e8` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `ab6913e1ca95` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `02f205d336ae` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0ffcd0afd228` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `bea2dbb945b6` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `59868abab74b` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `f539a845e18f` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `8addb5dce9e6` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x7f10a0e2
-init_boot_a 0xd3caa380
-mcupm_a 0xc451d80a
-mcf_ota_a 0xe482f2
-gz_a 0xf65c1f44
-spmfw_a 0x3cb2b31e
-mvpu_algo_a 0x567a8146
-pi_img_a 0xe1f2714b
-connsys_bt_a 0x84d3ace0
-connsys_gnss_a 0xa4f6193b
-vbmeta_vendor_a 0x9dc00c15
-connsys_wifi_a 0x854ea813
-preloader2 0x4c87e3f8
-dtbo_a 0x2916da6a
-gpueb_a 0xa7922262
-vbmeta_a 0x8f5bb5c4
-scp_a 0x52820b24
-boot_a 0x168cd9
-preloader1 0x4c87e3f8
-lk_a 0x266947f6
-ccu_a 0xb54dc1a8
-vcp_a 0x8b223e50
-apusys_a 0xd31486dd
-dpm_a 0x8e0221da
-sspm_a 0x5c1f4f35
-tee_a 0xe4332e74
-vbmeta_system_a 0x5d01ff46
-logo_a 0xbc3e171a
+vendor_boot_a 0xd65ec7a7
+init_boot_a 0xe5735484
+mcupm_a 0xab7ef10b
+mcf_ota_a 0xac41ff0
+gz_a 0x2b2c872c
+spmfw_a 0xc8eac37f
+mvpu_algo_a 0x73576bed
+pi_img_a 0x13fc3c52
+connsys_bt_a 0xf4cc695f
+connsys_gnss_a 0x66a8d7f
+vbmeta_vendor_a 0x9b09e090
+connsys_wifi_a 0x6d729c93
+preloader2 0xd7e754d4
+dtbo_a 0xfc3edbb4
+gpueb_a 0x1ffaf28b
+vbmeta_a 0x1962984
+scp_a 0xc420c707
+boot_a 0xd09061cd
+preloader1 0xd7e754d4
+lk_a 0x21d466b5
+ccu_a 0xee27c0d5
+vcp_a 0x29f45db0
+apusys_a 0x676386ce
+dpm_a 0xe8a8ef8f
+sspm_a 0x73ece984
+tee_a 0x81d966e2
+vbmeta_system_a 0xa6247f9a
+logo_a 0x82efff7d
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x298604d7 0x929b20d8 0x3b24c70a 0x2db55483 0xefa94e06 0xa981c9e6 0x74447e4e 0x7b91bf1d 0xcca16688 0x45d0c10e 0x38646e26 0xa372878 0x860cb1e2 0x1470949 0x8160c9ea 0xec1934bd 0x102f8b50 0x944ec20e 0x45209e62 0xe48e9753 0xdba9d56d 0xbe79715 0x396be27b 0x8dc3966c 0x13dfc75f 0x4584c272 0x230b6f33 0x8d1ac8d6 0xbbfcf794 0x1674ceb8 0x70e2e806 0xf2cc497b 0x9d5142cb 0x6dad518f 0x13b75932 0x6ed0eaf0 0x399f5b22 0x99b6d3c1 0xe3dbda99 0x245a1af3 0xe16f9d9f 0xd8c2b970 0x1d5d8890 0x9fd6c174 0x3d0e8590 0xbca44863 0xd4e6fa08 0x7dccbfd7 0xda0b1fb7 0x309f4f56 0xcef9f114 0x6ce776fd 0x73cbefed 0x58ea8561 0xb1c96b39 0x20ea395d 0x7b6934b5 0x2c8cc4b8 0x8d3b0030 0x818f9bff 0x22297aa7 0x22b9e10f 0x47eca447 0x2cfc7d93 0xb5debc99 0xfab3d001
-userdata 8 0xf8ff8195 0xc0845a57 0x4d1ea5b0 0x873751eb 0x6ec55dee 0xceb28691 0x3d10fcf2 0x39a73d46
+super 67 0x8854233a 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0x19415cce 0xaf5cdefa 0xb2ab5d16 0xe583d862 0x29564f5f 0xcf27e938 0xa46a71dd 0x5aa9c807 0x65a388d5 0x7c48b395 0x296e9dde 0x74bfa3d8 0x1b3d1528 0x69fb5969 0x3b746c31 0x2d29eaad 0x97f25f0a 0x3675af5 0x99eca30c 0x10eeb873 0xf1251c82 0xa92cc4 0xc0c736f6 0x23c802e 0x9cc54dc8 0x3d14fceb 0x80cf626f 0x1d83b7ef 0x253b1067 0xf6a7eeca 0xbebc6af7 0x1dc06e55 0x58f7f499 0x26b07923 0x9c15204f 0x7a23d1a7 0x5da4e1ef 0x340ef18d 0xccc5531f 0x15b1c7c8 0x928a3f8b 0x2f56156e 0xd082695c 0x23ef4b64 0x2f811cf5 0xbe1a0457 0x804094e2 0xc619f207 0x8ef54848 0xd44d6d89 0x3cb286d4 0x8163a27e 0xc27bde49 0x58589b71 0xeaa408b7 0xb848b523 0x9d607f64 0x4c0b6b3f 0x9f21384 0x29f1b60c 0xf32c442c
+userdata 8 0xad8fb887 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 823.70 MiB | 847.80 MiB | +24.10 MiB | 346 -> 350 |
| `odm` | `main_a` | unchanged | 895.46 MiB | 895.46 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.22 GiB | 3.27 GiB | +57.48 MiB | 1848 -> 1846 |
| `system` | `main_a` | resized | 827.69 MiB | 832.29 MiB | +4.59 MiB | 4135 -> 4137 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 879.08 MiB | 880.84 MiB | +1.76 MiB | 2677 -> 2698 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -8.0 KiB | 6055 -> 6055 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `16` | `17` |
| `mi_ext` | `support.parental.control` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202508` | `16_202510_FRC` |
| `system` | `ro.build.version.security_patch` | changed | `2025-11-01` | `2025-12-01` |
| `system_ext` | `ro.multiwin.fulldecor_support` | added | - | `true` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-11-01` | `2025-12-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Nov 26 02:46:27 UTC 2025` | `Sun Jan  4 09:12:53 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1764125187` | `1767517973` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Nov 26 02:46:27 UTC 2025` | `Sun Jan  4 09:12:53 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1764125187` | `1767517973` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Wed Nov 26 10:51:59 CST 2025` | `Sun Jan  4 17:18:28 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1764125519` | `1767518308` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `system` | `ro.build.date` | `Wed Nov 26 10:51:41 CST 2025` | `Sun Jan  4 17:18:12 CST 2026` |
| `system` | `ro.build.date.utc` | `1764125501` | `1767518292` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.4.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.6.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-879074-hz84n-3bmns-f6rt2` | `pangu-build-component-system-925723-3d0t1-5fwc5-ghv6v` |
| `system` | `ro.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Wed Nov 26 10:51:41 CST 2025` | `Sun Jan  4 17:18:12 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1764125501` | `1767518292` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Nov 26 02:46:27 UTC 2025` | `Sun Jan  4 09:12:53 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1764125187` | `1767517973` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Nov 26 10:51:41 CST 2025` | `Sun Jan  4 17:18:12 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1764125501` | `1767518292` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Nov 26 02:46:27 UTC 2025` | `Sun Jan  4 09:12:53 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1764125187` | `1767517973` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Nov 26 02:46:27 UTC 2025` | `Sun Jan  4 09:12:53 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1764125187` | `1767517973` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.4.0.WNEEUXM` | `OS3.0.6.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- System features: +1 / -0 (+`com.google.android.mainline.patchlevel.2`)
- Init `.rc` & `fstab`: +1 / -0 / ~3 files
- SELinux policy: types +1/-0, attributes +0/-0, allow rules 24444 -> 24445 (+1), contexts +3/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~3)</summary>

- Added: `mi_ext/etc/init/init.miui.customized.vdf.rc`

**`mi_ext/etc/init/init.miui.mi_ext.rc`**

```diff
--- a/mi_ext/etc/init/init.miui.mi_ext.rc
+++ b/mi_ext/etc/init/init.miui.mi_ext.rc
@@ -2,4 +2,2 @@
     mount overlay overlay product/usr lowerdir=/mnt/vendor/mi_ext/product/usr:/product/usr
     mount overlay overlay product/etc/precust_theme lowerdir=/mnt/vendor/mi_ext/product/etc/precust_theme:product/etc/precust_theme
-    mount overlay overlay system_ext/app lowerdir=/mnt/vendor/mi_ext/system_ext/app:system_ext/app
-    mount overlay overlay system_ext/priv-app lowerdir=/mnt/vendor/mi_ext/system_ext/priv-app:system_ext/priv-app
```

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -11,4 +11,7 @@
     writepid /proc/mi_mem_engine/sf_pid
     # END Performance_UnfairMem
+    # MIUI ADD: Performance_TurboSched
+    writepid /sys/module/metis/parameters/common_persist_vip_task
+    # END Performance_TurboSched
 
 # FIXME:Need to confirm
```

**`system_ext/etc/init/init.miui.cameraopt.rc`**

```diff
--- a/system_ext/etc/init/init.miui.cameraopt.rc
+++ b/system_ext/etc/init/init.miui.cameraopt.rc
@@ -19,4 +19,7 @@
     copy /dev/cpuset/cpus /dev/cpuset/camera-daemon/limit-level5/cpus
     copy /dev/cpuset/mems /dev/cpuset/camera-daemon/limit-level5/mems
+    mkdir /dev/cpuset/camera-daemon/limit-level6
+    copy /dev/cpuset/cpus /dev/cpuset/camera-daemon/limit-level6/cpus
+    copy /dev/cpuset/mems /dev/cpuset/camera-daemon/limit-level6/mems
 
 
@@ -45,4 +48,8 @@
     chown system system /dev/cpuset/camera-daemon/limit-level5/cpus
     chown system system /dev/cpuset/camera-daemon/limit-level5/cgroup.procs
+    chown system system /dev/cpuset/camera-daemon/limit-level6
+    chown system system /dev/cpuset/camera-daemon/limit-level6/tasks
+    chown system system /dev/cpuset/camera-daemon/limit-level6/cpus
+    chown system system /dev/cpuset/camera-daemon/limit-level6/cgroup.procs
 
 
@@ -59,4 +66,6 @@
     chmod 0664 /dev/cpuset/camera-daemon/limit-level5/tasks
     chmod 0664 /dev/cpuset/camera-daemon/limit-level5/cpus
+    chmod 0664 /dev/cpuset/camera-daemon/limit-level6/tasks
+    chmod 0664 /dev/cpuset/camera-daemon/limit-level6/cpus
     chmod 0664 /dev/cpuset/camera-daemon/limit-level0/cgroup.procs
     chmod 0664 /dev/cpuset/camera-daemon/limit-level1/cgroup.procs
@@ -65,4 +74,5 @@
     chmod 0664 /dev/cpuset/camera-daemon/limit-level4/cgroup.procs
     chmod 0664 /dev/cpuset/camera-daemon/limit-level5/cgroup.procs
+    chmod 0664 /dev/cpuset/camera-daemon/limit-level6/cgroup.procs
 
     mkdir /dev/cpuctl/camera-daemon/limit-level0
@@ -125,5 +135,6 @@
     write /dev/cpuset/camera-daemon/limit-level3/cpus 0-4
     write /dev/cpuset/camera-daemon/limit-level4/cpus 4-7
-    write /dev/cpuset/camera-daemon/limit-level5/cpus 0-7
+    write /dev/cpuset/camera-daemon/limit-level5/cpus 0-5
+    write /dev/cpuset/camera-daemon/limit-level6/cpus 0-7
     write /dev/cpuctl/camera-daemon/cpu.shares 4096
     write /dev/cpuctl/camera-daemon/limit-level0/cpu.shares 8192
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~172)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +48.0 KiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | 0 B |
| apex | `com.android.virt` | updated | `3` -> `3` | +4.0 KiB |
| apex | `com.google.android.adbd` | updated | `360527560` -> `360528200` | 0 B |
| apex | `com.google.android.adservices` | updated | `360738140` -> `360918020` | +44.0 KiB |
| apex | `com.google.android.appsearch` | updated | `360743400` -> `360845360` | +32.0 KiB |
| apex | `com.google.android.art` | updated | `360729140` -> `360910040` | 0 B |
| apex | `com.google.android.cellbroadcast` | updated | `360735060` -> `360913060` | +60.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `360527560` -> `360528200` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `360527560` -> `360913040` | +120.0 KiB |
| apex | `com.google.android.extservices` | updated | `360737103` -> `360906083` | +20.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `360745040` -> `360915160` | +148.0 KiB |
| apex | `com.google.android.ipsec` | updated | `360527560` -> `360840100` | 0 B |
| apex | `com.google.android.media` | updated | `360737060` -> `360913040` | +132.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `360737020` -> `360913040` | +596.0 KiB |
| apex | `com.google.android.mediaprovider` | updated | `360738280` -> `360911460` | +416.0 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `360527560` -> `360528200` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `360738140` -> `360918020` | -12.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `360737020` -> `360915040` | +8.0 KiB |
| apex | `com.google.android.permission` | updated | `360743220` -> `360906160` | +52.0 KiB |
| apex | `com.google.android.resolv` | updated | `360735100` -> `360911240` | -16.0 KiB |
| apex | `com.google.android.rkpd` | updated | `360671160` -> `360832280` | +8.0 KiB |
| apex | `com.google.android.scheduling` | updated | `360527560` -> `360528200` | 0 B |
| apex | `com.google.android.sdkext` | updated | `360655020` -> `360840080` | 0 B |
| apex | `com.google.android.tethering` | updated | `360743340` -> `360911680` | +728.0 KiB |
| apex | `com.google.android.tzdata6` | updated | `360527580` -> `360527580` | 0 B |
| apex | `com.google.android.uwb` | updated | `360527560` -> `360911260` | +360.0 KiB |
| apex | `com.google.android.wifi` | updated | `360735060` -> `360911300` | +108.0 KiB |
| apk | `com.altice.android.myapps` | updated | `2.2.0` -> `2.2.3` | +492 B |
| apk | `com.google.android.apps.bard` | updated | `1.0.776555963` -> `1.0.795460806` | +56 B |
| apk | `com.google.android.apps.setupwizard.searchselector` | updated | `1.35.731525310` -> `1.35.808922502` | +558.3 KiB |
| apk | `com.google.android.as` | updated | `V.5.playstore.oemfull.651703547` -> `B.9.playstore.oemfull.791909054` | +16.07 MiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.763775935` -> `1.0.release.811839831` | +7.50 MiB |
| apk | `com.google.android.calendar` | updated | `2025.30.0-787777615-release` -> `2025.38.0-809757839-release` | +119.3 KiB |
| apk | `com.google.android.contacts` | updated | `4.59.2.778505369` -> `4.64.27.807337001` | +350.0 KiB |
| apk | `com.google.android.dialer` | updated | `185.0.789100055` -> `192.0.806919635` | +9.90 MiB |
| apk | `com.mi.appfinder` | updated | `1.5.7` -> `1.5.8` | +33.2 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.5-gn` -> `14.39.0.6-gn` | -12.0 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.43` -> `13.33.45` | +20.0 KiB |
| apk | `com.miui.cotaservice` | updated | `3.0.0` -> `3.0.0` | 0 B |
| apk | `com.miui.euicc` | updated | `4.0.2.1` -> `4.0.5.1` | +12.0 KiB |
| apk | `com.miui.huanji` | updated | `4.5.4.3` -> `4.5.4.6` | +502.8 KiB |
| apk | `com.miui.yellowpage` | updated | `23.0.250905` -> `23.0.251030` | +56.3 KiB |
| apk | `com.xiaomi.calendar` | updated | `17.0.6` -> `G-17.0.10` | -131.6 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.18` -> `3.6.7.22` | +116.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.72` -> `2.4.77` | +4.0 KiB |
| apk | `com.android.camera` | updated | `6.2.000570.0` -> `6.2.000800.1` | -16.7 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | +81 B |
| apk | `com.android.chrome` | updated | `139.0.7258.143` -> `140.0.7339.207` | +567.5 KiB |
| apk | `com.android.deskclock` | updated | `17.25.0` -> `17.30.0` | +120.3 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | +11.0 KiB |
| apk | `com.android.providers.downloads.ui` | updated | `25.05.27.107` -> `25.10.21.101` | +62.2 KiB |
| apk | `com.android.soundrecorder` | updated | `7.3.13` -> `7.7.5.3` | +5.87 MiB |
| apk | `com.android.thememanager` | updated | `3.0.2.23-global` -> `3.0.2.25-global` | +14 B |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.updater` | updated | `9.1.4` -> `9.1.7` | +20.0 KiB |
| apk | `com.android.vending` | updated | `47.3.29-31 [0] [PR] 789407802` -> `48.1.28-31 [0] [PR] 811267161` | +1.49 MiB |
| apk | `com.android.wifi.resources.xiaomi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.bsp.catchlog` | updated | `1.3.6` -> `1.3.7` | -4.0 KiB |
| apk | `com.google.android.accessibility.switchaccess` | updated | `1.16.0.747675253` -> `1.16.1.798952610` | +254.8 KiB |
| apk | `com.google.android.apps.docs` | updated | `2.25.306.6.all.alldpi` -> `2.25.380.0.all.alldpi` | -794.7 KiB |
| apk | `com.google.android.apps.photos` | updated | `7.43.0.800596475` -> `7.47.0.810631069` | +335.9 KiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.782938230` -> `1.0.802985534` | +911.2 KiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2025.07.10.782837211.2-release_gms` -> `2025.08.06.791860033.0-release_gms` | +184.1 KiB |
| apk | `com.google.android.apps.tachyon` | updated | `316.0.782672769.duo.android_20250713.13_p0` -> `326.0.810633361.duo.android_20250922.02_p1` | +9.37 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.29.776390220 (743987)` -> `1.32.800272665 (762847)` | -152.3 KiB |
| apk | `com.google.android.apps.youtube.music` | updated | `8.30.51` -> `8.38.52` | +566.3 KiB |
| apk | `com.google.android.gm` | updated | `2025.07.28.789007522.Release` -> `2025.09.22.811856720.Release` | +917.4 KiB |
| apk | `com.google.android.gms` | updated | `25.30.31 (260400-786424874)` -> `25.38.30 (260400-807569344)` | +3.65 MiB |
| apk | `com.google.android.gms.supervision` | updated | `1.0.752902645.stub` -> `1.0.800961816.phone` | +27.96 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `16.33.65.ve.arm64` -> `16.41.36.ve.arm64` | +6.91 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `15.5.8.766552071-release-arm64-v8a` -> `16.0.5.804347959-release-arm64-v8a` | +358.8 KiB |
| apk | `com.google.android.marvin.talkback` | updated | `16.0.0.777931756` -> `16.1.0.808839780` | +1.03 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-07-01S+` -> `2025-09-01S+` | 0 B |
| apk | `com.google.android.trichromelibrary` | updated | `139.0.7258.143` -> `140.0.7339.207` | +3.31 MiB |
| apk | `com.google.android.videos` | updated | `4.39.3356.780959673.5-release` -> `4.39.3507.800854208.8-release` | +184.5 KiB |
| apk | `com.google.android.webview` | updated | `139.0.7258.143` -> `140.0.7339.207` | +674.6 KiB |
| apk | `com.google.android.wifi.resources.xiaomi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.youtube` | updated | `20.31.39` -> `20.38.37` | +1.64 MiB |
| apk | `com.google.mainline.adservices` | updated | `2025-07-01T+` -> `2025-09-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2025-07-01S+` -> `2025-09-01S+` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250019` -> `V1-250022` | +36.0 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.58` -> `3.1.0.61` | +28.7 KiB |
| apk | `com.milink.service` | updated | `17.1.1.1.2510132013-global` -> `17.1.1.2.2511131848-global` | +19.8 KiB |
| apk | `com.miui.aod` | updated | `DEV-2309.0.0.1-10241652` -> `DEV-2314.0.0.1-11251855` | +306.1 KiB |
| apk | `com.miui.backup` | updated | `7.0.0.6-OS3` -> `7.0.0.8-OS3` | 0 B |
| apk | `com.miui.bugreport` | updated | `17.0.1.6` -> `17.0.2.3` | +46.7 KiB |
| apk | `com.miui.calculator` | updated | `16.1.1` -> `16.1.2` | +16.0 KiB |
| apk | `com.miui.cit` | updated | `1.4.8` -> `1.5.4` | +2.0 KiB |
| apk | `com.miui.cleaner` | updated | `1015.1.251016.release` -> `1017.1.251107.release` | +222.2 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.6.76` -> `1.12.0.6.83` | -2.60 MiB |
| apk | `com.miui.gallery` | updated | `4.3.0.33-global` -> `4.3.0.45-global` | +1.70 MiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.02.1725-11042024` -> `RELEASE-6.01.02.1877-12031011` | +37.9 KiB |
| apk | `com.miui.mediaeditor` | updated | `2.0.0.10-global` -> `2.1.0.6-global` | +26.46 MiB |
| apk | `com.miui.mediaviewer` | updated | `v2103251004(MediaViewer-Global-ROM)` -> `v2103251106(MediaViewer-Global-ROM)` | -4.8 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20251028` -> `15-3.2-3-20251117` | -1.5 KiB |
| apk | `com.miui.miwallpaper` | updated | `5.2.5-ALPHA-11041310` -> `5.3.4-ALPHA-12021949` | +133.2 KiB |
| apk | `com.miui.msa.global` | updated | `2025.09.19.00-release` -> `2025.11.12.00-release` | -4.39 MiB |
| apk | `com.miui.notes` | updated | `2.3.0.7` -> `2.3.2.7` | -6.72 MiB |
| apk | `com.miui.permissioncontroller.overlay` | updated | `16` -> `16` | 0 B |
| apk | `com.miui.phrase` | updated | `4.6.7` -> `4.7.0` | +8.0 KiB |
| apk | `com.miui.player` | updated | `9.24.06.102014i` -> `9.28.02.111719i` | -8.76 MiB |
| apk | `com.miui.qr` | updated | `2025_10_20_14_56` -> `2025_11_04_10_42` | -1 B |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.0.0` -> `4.15.2.3.0` | +24.1 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.3.41-09201807` -> `RELEASE-1.5.3.49-11252158` | +307.7 KiB |
| apk | `com.miui.securitycenter` | updated | `11.8.8-251024.1.1` -> `12.0.6-251121.1.1` | -683.0 KiB |
| apk | `com.miui.securitycore` | updated | `3.1.6-3-251014` -> `3.1.9-3-251112` | +1.14 MiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `16.0.1.1.0` -> `16.0.1.2.0` | +78.4 KiB |
| apk | `com.miui.videoplayer` | updated | `2025060104(MiVideo-GROM)` -> `2025060105(MiVideo-GROM)` | +4.0 KiB |
| apk | `com.miui.weather2` | updated | `G-17.0.3.3` -> `G-17.0.3.13` | +414.3 KiB |
| apk | `com.xiaomi.account` | updated | `R-25.09.06.00` -> `R-25.10.23.00` | +2.65 MiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.8.0.60` -> `5.8.1.60` | +16.0 KiB |
| apk | `com.xiaomi.aicr` | updated | `3.0.2-2025101516` -> `3.0.8` | +380.7 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `5.0.375.10` -> `5.0.456.10` | +391.7 KiB |
| apk | `com.xiaomi.mirror` | updated | `17.00.60-25.09.08.global` -> `17.00.71-25.11.18.global` | -764.0 KiB |
| apk | `com.xiaomi.misettings` | updated | `15.03.1011.10-phone` -> `15.03.1103.10-phone` | +93.8 KiB |
| apk | `miui.systemui.plugin` | updated | `17.0.2.81.2` -> `17.0.3.2.7` | -2.76 MiB |
| apk | `android` | updated | `16` -> `16` | 0 B |
| apk | `com.android.bips` | updated | `16` -> `16` | 0 B |
| apk | `com.android.certinstaller` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.mms.service` | updated | `16` -> `16` | 0 B |
| apk | `com.android.phone` | updated | `16` -> `16` | +20.0 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `16` -> `16` | +52.0 KiB |
| apk | `com.android.providers.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.se` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.stk` | updated | `16` -> `16` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `360738140` -> `360915040` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `16` -> `16` | +8.0 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `360716080` -> `360842240` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `16` -> `16` | +276.8 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `360738140` -> `360915120` | -8 B |
| ... | `... and 22 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+10 / -0 / 4 DT_NEEDED changed, 95 symbol ABI changed, 109 rebuilt)</summary>

- Added `system_ext/lib/vendor.pixelworks.hardware.display@1.0.so` (arm)
- Added `system_ext/lib/vendor.pixelworks.hardware.display@1.1.so` (arm)
- Added `system_ext/lib/vendor.pixelworks.hardware.display@1.2.so` (arm)
- Added `system_ext/lib/vendor.pixelworks.hardware.feature@1.0.so` (arm)
- Added `system_ext/lib/vendor.pixelworks.hardware.feature@1.1.so` (arm)
- Added `system_ext/lib64/vendor.pixelworks.hardware.display@1.0.so` (aarch64)
- Added `system_ext/lib64/vendor.pixelworks.hardware.display@1.1.so` (aarch64)
- Added `system_ext/lib64/vendor.pixelworks.hardware.display@1.2.so` (aarch64)
- Added `system_ext/lib64/vendor.pixelworks.hardware.feature@1.0.so` (aarch64)
- Added `system_ext/lib64/vendor.pixelworks.hardware.feature@1.1.so` (aarch64)
- Dependencies changed `system/system/bin/surfaceflinger`: +vendor.pixelworks.hardware.display@1.0.so,vendor.pixelworks.hardware.display@1.1.so,vendor.pixelworks.hardware.display@1.2.so,vendor.pixelworks.hardware.feature@1.0.so,vendor.pixelworks.hardware.feature@1.1.so
- Dependencies changed `system_ext/lib/libsurfaceflinger.so`: +vendor.pixelworks.hardware.display@1.0.so,vendor.pixelworks.hardware.display@1.1.so,vendor.pixelworks.hardware.display@1.2.so,vendor.pixelworks.hardware.feature@1.0.so,vendor.pixelworks.hardware.feature@1.1.so
- Dependencies changed `system_ext/lib64/libsurfaceflinger.so`: +vendor.pixelworks.hardware.display@1.0.so,vendor.pixelworks.hardware.display@1.1.so,vendor.pixelworks.hardware.display@1.2.so,vendor.pixelworks.hardware.feature@1.0.so,vendor.pixelworks.hardware.feature@1.1.so
- Dependencies changed `system_ext/lib64/libvoicechange.so`: +libstdc++.so; -libc++.so
- Symbols changed `system/system/lib/libdng_sdk.so`: -exports (193): `_Z12RefSetArea16Pttjjjiii`, `_Z12RefSetArea32Pjjjjjiii`, `_Z13RefVignette32PfPKtjjjiiij`, `_Z17RefCopyArea16_S16PKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGR10dng_streamR11dng_spoolerjjb`, `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`, `_Z19RefBaselineRGBtoRGBPKfS0_S0_PfS1_S1_jRK10dng_matrix`, `_Z20RefBaselineHueSatMapPKfS0_S0_PfS1_S1_jRK15dng_hue_sat_mapPK12dng_1d_tableS7_` (+185 more in diff JSON); +imports (27): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__112__next_primeEj`, `_ZNSt3__117bad_function_callD1Ev`, `_ZNSt3__119__shared_weak_count14__release_weakEv`, `_ZNSt3__119__shared_weak_countD2Ev` (+19 more in diff JSON); +exports (951): `_Z10RefSetAreaIL8SIMDType0EjEvPT0_S1_jjjiii`, `_Z10RefSetAreaIL8SIMDType0EtEvPT0_S1_jjjiii`, `_Z12Interleave2DR8dng_hostRK9dng_imageRS1_iib`, `_Z13RefVignette32PfPKtjjjiiijt`, `_Z13SafeInt32MultiiPi`, `_Z16dng_show_messagePKc`, `_Z17RefCopyArea16_S16IL8SIMDType0EEvPKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGIL8SIMDType0EEvR10dng_streamR11dng_spoolerjjby` (+943 more in diff JSON); -imports (9): `__dynamic_cast`, `__vsprintf_chk`, `posix_memalign`, `pthread_getspecific`, `pthread_key_create`, `pthread_key_delete`, `pthread_setspecific`, `strcmp` (+1 more in diff JSON)
- Symbols changed `system/system/lib64/libdng_sdk.so`: -exports (190): `_Z12RefSetArea16Pttjjjiii`, `_Z12RefSetArea32Pjjjjjiii`, `_Z13RefVignette32PfPKtjjjiiij`, `_Z17RefCopyArea16_S16PKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGR10dng_streamR11dng_spoolerjjb`, `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`, `_Z19RefBaselineRGBtoRGBPKfS0_S0_PfS1_S1_jRK10dng_matrix`, `_Z20RefBaselineHueSatMapPKfS0_S0_PfS1_S1_jRK15dng_hue_sat_mapPK12dng_1d_tableS7_` (+182 more in diff JSON); +imports (28): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__112__next_primeEm`, `_ZNSt3__117bad_function_callD1Ev`, `_ZNSt3__119__shared_weak_count14__release_weakEv`, `_ZNSt3__119__shared_weak_countD2Ev` (+20 more in diff JSON); +exports (902): `_Z10RefSetAreaIL8SIMDType0EjEvPT0_S1_jjjiii`, `_Z10RefSetAreaIL8SIMDType0EtEvPT0_S1_jjjiii`, `_Z12Interleave2DR8dng_hostRK9dng_imageRS1_iib`, `_Z13RefVignette32PfPKtjjjiiijt`, `_Z13SafeInt32MultiiPi`, `_Z16dng_show_messagePKc`, `_Z17RefCopyArea16_S16IL8SIMDType0EEvPKtPsjjjiiiiii`, `_Z18DecodeLosslessJPEGIL8SIMDType0EEvR10dng_streamR11dng_spoolerjjbm` (+894 more in diff JSON); -imports (9): `__dynamic_cast`, `__vsprintf_chk`, `posix_memalign`, `pthread_getspecific`, `pthread_key_create`, `pthread_key_delete`, `pthread_setspecific`, `strcmp` (+1 more in diff JSON)
- Symbols changed `system_ext/lib64/libvoicechange.so`: -exports (20): `_ZN20ComprehensiveVocoder11fadeProcessEPfi`, `_ZN20ComprehensiveVocoder14setModeFadeOutEj`, `_ZN20ComprehensiveVocoder18setPitchShiftRatioEf`, `_ZN20ComprehensiveVocoder18setTimeStrechRatioEf`, `_ZN20ComprehensiveVocoder5setFsEj`, `_ZN20ComprehensiveVocoder7processEPci`, `_ZN20ComprehensiveVocoder7processEPfi`, `_ZN20ComprehensiveVocoder7processEPsi` (+12 more in diff JSON); +imports (30): `__android_log_print`, `__assert2`, `__cxa_atexit`, `__isfinitef`, `__isinff`, `__isnanf`, `__sF`, `__stack_chk_guard` (+22 more in diff JSON); +exports (460): `AddParameters`, `CheapTrick`, `CodeAperiodicity`, `CodeSpectralEnvelope`, `D4C`, `DCCorrection`, `DecodeAperiodicity`, `DecodeSpectralEnvelope` (+452 more in diff JSON); -imports (6): `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZdaPv`, `_ZdlPv`, `_Znam`, `_Znwm`, `stderr`
- Symbols changed `system/system/bin/surfaceflinger`: +imports (44): `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback11linkToDeathERKN7android2spINS5_8hardware20hidl_death_recipientEEEm`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback12getDebugInfoENSt3__18functionIFvRKN7android4hidl4base4V1_09DebugInfoEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback12getHashChainENSt3__18functionIFvRKN7android8hardware8hidl_vecINS8_10hidl_arrayIhLm32EJEEEEEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback13unlinkToDeathERKN7android2spINS5_8hardware20hidl_death_recipientEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback14interfaceChainENSt3__18functionIFvRKN7android8hardware8hidl_vecINS8_11hidl_stringEEEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback19interfaceDescriptorENSt3__18functionIFvRKN7android8hardware11hidl_stringEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback21notifySyspropsChangedEv`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback21setHALInstrumentationEv` (+36 more in diff JSON); +exports (52): `_ZN4pxlw15IrisHalAidlImpl10isDeclaredEv`, `_ZN4pxlw15IrisHalAidlImpl12getHashChainEv`, `_ZN4pxlw15IrisHalAidlImpl14panelReadWriteEbiibRKNSt3__16vectorIhNS1_9allocatorIhEEEEiRS5_`, `_ZN4pxlw15IrisHalAidlImpl16irisConfigureGetEiNSt3__16vectorIiNS1_9allocatorIiEEEERS5_`, `_ZN4pxlw15IrisHalAidlImpl16irisConfigureSetEiNSt3__16vectorIiNS1_9allocatorIiEEEE`, `_ZN4pxlw15IrisHalAidlImpl18irisConfigureBatchEiNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEERS7_`, `_ZN4pxlw15IrisHalAidlImpl5readyEv`, `_ZN4pxlw15IrisHalAidlImplC1Ev` (+44 more in diff JSON)
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (8): `_ZN12SkNWayCanvas18onDrawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`, `_ZN7android14SurfaceFlinger17setBacklightCountE`, `_ZN8SkCanvas16drawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`, `_ZN8SkCanvas18onDrawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`, `_ZTv0_n104_N7android7LayerFED0Ev`, `_ZTv0_n104_N7android7LayerFED1Ev`, `_ZTv0_n80_NK7android7LayerFE11getMetadataEv`, `_ZTv0_n84_NK7android7LayerFE19getRelativeMetadataEv`; +imports (24): `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback11linkToDeathERKN7android2spINS5_8hardware20hidl_death_recipientEEEy`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback12getDebugInfoENSt3__18functionIFvRKN7android4hidl4base4V1_09DebugInfoEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback12getHashChainENSt3__18functionIFvRKN7android8hardware8hidl_vecINS8_10hidl_arrayIhLj32EJEEEEEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback13unlinkToDeathERKN7android2spINS5_8hardware20hidl_death_recipientEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback14interfaceChainENSt3__18functionIFvRKN7android8hardware8hidl_vecINS8_11hidl_stringEEEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback19interfaceDescriptorENSt3__18functionIFvRKN7android8hardware11hidl_stringEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback21notifySyspropsChangedEv`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback21setHALInstrumentationEv` (+16 more in diff JSON); +exports (119): `_ZN12SkNWayCanvas18onDrawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV4RK4SkV2RK6SkRectRK7SkPaint`, `_ZN4pxlw14IrisFeatureHal10getFeatureEv`, `_ZN4pxlw14IrisFeatureHal11getChipTypeEv`, `_ZN4pxlw14IrisFeatureHal11getFeaturesEv`, `_ZN4pxlw14IrisFeatureHal13createHalImplEv`, `_ZN4pxlw14IrisFeatureHal17getChipCapabilityEv`, `_ZN4pxlw14IrisFeatureHal21getSoftIrisCapabilityEv`, `_ZN4pxlw14IrisFeatureHalC1Ev` (+111 more in diff JSON)
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (8): `_ZN12SkNWayCanvas18onDrawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`, `_ZN7android14SurfaceFlinger17setBacklightCountE`, `_ZN8SkCanvas16drawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`, `_ZN8SkCanvas18onDrawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`, `_ZTv0_n160_NK7android7LayerFE11getMetadataEv`, `_ZTv0_n168_NK7android7LayerFE19getRelativeMetadataEv`, `_ZTv0_n208_N7android7LayerFED0Ev`, `_ZTv0_n208_N7android7LayerFED1Ev`; +imports (24): `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback11linkToDeathERKN7android2spINS5_8hardware20hidl_death_recipientEEEm`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback12getDebugInfoENSt3__18functionIFvRKN7android4hidl4base4V1_09DebugInfoEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback12getHashChainENSt3__18functionIFvRKN7android8hardware8hidl_vecINS8_10hidl_arrayIhLm32EJEEEEEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback13unlinkToDeathERKN7android2spINS5_8hardware20hidl_death_recipientEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback14interfaceChainENSt3__18functionIFvRKN7android8hardware8hidl_vecINS8_11hidl_stringEEEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback19interfaceDescriptorENSt3__18functionIFvRKN7android8hardware11hidl_stringEEEE`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback21notifySyspropsChangedEv`, `_ZN6vendor10pixelworks8hardware7display4V1_013IIrisCallback21setHALInstrumentationEv` (+16 more in diff JSON); +exports (119): `_ZN12SkNWayCanvas18onDrawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV4RK4SkV2RK6SkRectRK7SkPaint`, `_ZN4pxlw14IrisFeatureHal10getFeatureEv`, `_ZN4pxlw14IrisFeatureHal11getChipTypeEv`, `_ZN4pxlw14IrisFeatureHal11getFeaturesEv`, `_ZN4pxlw14IrisFeatureHal13createHalImplEv`, `_ZN4pxlw14IrisFeatureHal17getChipCapabilityEv`, `_ZN4pxlw14IrisFeatureHal21getSoftIrisCapabilityEv`, `_ZN4pxlw14IrisFeatureHalC1Ev` (+111 more in diff JSON)
- Symbols changed `system_ext/lib64/libmediaimpl.so`: -exports (2): `_ZN7android26send_video_voip_resolutionEPKcii`, `_ZN7android9mediastub9MediaImpl17VideoCallOneTrackEiiRKNS_8String16E`; +imports (15): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE6sentryC1ERS3_b`, `_ZNSt3__114basic_iostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__14stoiERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `_ZNSt3__18ios_base4initEPv` (+7 more in diff JSON); +exports (2): `_ZN7android26send_video_voip_resolutionEPKciii`, `_ZN7android9mediastub9MediaImpl17VideoCallOneTrackEiiRKNS_8String16Ei`
- Symbols changed `system_ext/lib/libmediaimpl.so`: -exports (2): `_ZN7android26send_video_voip_resolutionEPKcii`, `_ZN7android9mediastub9MediaImpl17VideoCallOneTrackEiiRKNS_8String16E`; +imports (14): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEjc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE6sentryC1ERS3_b`, `_ZNSt3__114basic_iostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__14stoiERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPji`, `_ZNSt3__18ios_base4initEPv` (+6 more in diff JSON); +exports (2): `_ZN7android26send_video_voip_resolutionEPKciii`, `_ZN7android9mediastub9MediaImpl17VideoCallOneTrackEiiRKNS_8String16Ei`
- Symbols changed `system/system/lib/libaudiopolicymanagerdefault.so`: +imports (7): `_ZN7android14AudioParameter15keySamplingRateE`, `_ZNSt3__118condition_variableD1Ev`, `_ZNSt3__119__shared_mutex_base11lock_sharedEv`, `_ZNSt3__119__shared_mutex_base13unlock_sharedEv`, `_ZNSt3__119__shared_mutex_base4lockEv`, `_ZNSt3__119__shared_mutex_base6unlockEv`, `_ZNSt3__119__shared_mutex_baseC1Ev`; +exports (23): `_ZN7android18AudioPolicyManager25initHifiSampleRateManagerEv`, `_ZN7android18AudioPolicyManager25sendkeySamplingRateToAHalEij`, `_ZN7android21HifiSampleRateManager14ProfileManager10initializeEjNSt3__13setIjNS2_4lessIjEENS2_9allocatorIjEEEENS0_8StrategyE`, `_ZN7android21HifiSampleRateManager14ProfileManager22updateApplicationCountEjb`, `_ZN7android21HifiSampleRateManager14ProfileManager23updateFirstLockStrategyEjb`, `_ZN7android21HifiSampleRateManager14ProfileManager23updateLatestMaxStrategyEjb`, `_ZN7android21HifiSampleRateManager17createHifiProfileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEERKNS1_3setIjNS1_4lessIjEENS5_IjEEEEjNS0_8StrategyE`, `_ZN7android21HifiSampleRateManager17deleteHifiProfileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE` (+15 more in diff JSON); -imports (2): `_ZN7android22AudioPolicyManagerStub12adjustForASRER18audio_attributes_tR17audio_config_baseRNS_8String16ERNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android22AudioPolicyManagerStub26setParametersOutputForSingEPK18audio_attributes_tP19audio_stream_type_tPNS_26AudioPolicyClientInterfaceERKNS_2spINS_23SwAudioOutputDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicymanagerdefault.so`: +imports (7): `_ZN7android14AudioParameter15keySamplingRateE`, `_ZNSt3__118condition_variableD1Ev`, `_ZNSt3__119__shared_mutex_base11lock_sharedEv`, `_ZNSt3__119__shared_mutex_base13unlock_sharedEv`, `_ZNSt3__119__shared_mutex_base4lockEv`, `_ZNSt3__119__shared_mutex_base6unlockEv`, `_ZNSt3__119__shared_mutex_baseC1Ev`; +exports (23): `_ZN7android18AudioPolicyManager25initHifiSampleRateManagerEv`, `_ZN7android18AudioPolicyManager25sendkeySamplingRateToAHalEij`, `_ZN7android21HifiSampleRateManager14ProfileManager10initializeEjNSt3__13setIjNS2_4lessIjEENS2_9allocatorIjEEEENS0_8StrategyE`, `_ZN7android21HifiSampleRateManager14ProfileManager22updateApplicationCountEjb`, `_ZN7android21HifiSampleRateManager14ProfileManager23updateFirstLockStrategyEjb`, `_ZN7android21HifiSampleRateManager14ProfileManager23updateLatestMaxStrategyEjb`, `_ZN7android21HifiSampleRateManager17createHifiProfileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEERKNS1_3setIjNS1_4lessIjEENS5_IjEEEEjNS0_8StrategyE`, `_ZN7android21HifiSampleRateManager17deleteHifiProfileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE` (+15 more in diff JSON); -imports (2): `_ZN7android22AudioPolicyManagerStub12adjustForASRER18audio_attributes_tR17audio_config_baseRNS_8String16ERNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android22AudioPolicyManagerStub26setParametersOutputForSingEPK18audio_attributes_tP19audio_stream_type_tPNS_26AudioPolicyClientInterfaceERKNS_2spINS_23SwAudioOutputDescriptorEEE`
- Symbols changed `system_ext/lib64/libacse.so`: -exports (5): `_ZN13AcseProcessor17getEditParametersEPiS0_S0_`, `_ZN13AcseProcessor17setEditParametersEiii`, `_ZN13AcseProcessor7metaLogEPhmPKcz`, `_ZN13AcseProcessorC1Eiiib`, `_ZN13AcseProcessorC2Eiiib`; +imports (2): `fprintf`, `stdout`; +exports (15): `_ZN13AcseProcessor14saveTimedValueERNSt3__16vectorI10TimedValueNS0_9allocatorIS2_EEEEliPKc`, `_ZN13AcseProcessorC1Eiiiib`, `_ZN13AcseProcessorC2Eiiiib`, `_ZN8AcseDump12dumpMetadataEPhmPKcz`, `_ZN8AcseDump12openDumpFileEPKcS1_`, `_ZN8AcseDump13initDumpFilesEibbPKcbi`, `_ZN8AcseDump15dumpInAudioDataEPKvmm`, `_ZN8AcseDump16dumpOutAudioDataEPKvmm` (+7 more in diff JSON)
- Symbols changed `system_ext/lib/libcameraimpl.so`: +imports (7): `_ZNSt3__16chrono12steady_clock3nowEv`, `getpriority`, `gettid`, `perror`, `pthread_cond_clockwait`, `sched_setscheduler`, `setpriority`; +exports (11): `_ZN10CameraImpl20waitRFLowerPowerDoneEi`, `_ZN10CameraImpl22isForceDecreaseRFPowerEv`, `_ZN13CameraRFITask13getTaskResultEi`, `_ZN13CameraRFITask15addDeferredTaskEiiNSt3__18functionIFvvEEE`, `_ZN13CameraRFITask17deferredTasksLoopEv`, `_ZN13CameraRFITaskC1Ev`, `_ZN13CameraRFITaskC2Ev`, `_ZN13CameraRFITaskD0Ev` (+3 more in diff JSON)
- Symbols changed `system_ext/lib64/libcameraimpl.so`: +imports (7): `_ZNSt3__16chrono12steady_clock3nowEv`, `getpriority`, `gettid`, `perror`, `pthread_cond_clockwait`, `sched_setscheduler`, `setpriority`; +exports (11): `_ZN10CameraImpl20waitRFLowerPowerDoneEi`, `_ZN10CameraImpl22isForceDecreaseRFPowerEv`, `_ZN13CameraRFITask13getTaskResultEi`, `_ZN13CameraRFITask15addDeferredTaskEiiNSt3__18functionIFvvEEE`, `_ZN13CameraRFITask17deferredTasksLoopEv`, `_ZN13CameraRFITaskC1Ev`, `_ZN13CameraRFITaskC2Ev`, `_ZN13CameraRFITaskD0Ev` (+3 more in diff JSON)
- Symbols changed `system/system/lib/libaudioflinger_fastpath.so`: +imports (6): `_ZNK7android6Thread6getTidEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcj`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEjPKcj`, `_ZNSt3__19to_stringEi`, `_ZNSt3__1plIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_12basic_stringIT_T0_T1_EEPKS6_RKS9_`, `__vsnprintf_chk`; +exports (7): `_ZN7android9PerfSense11checkJitterExxx`, `_ZN7android9PerfSense13checkHalBlockEx`, `_ZN7android9PerfSense16analyzeWorkCycleExxxPKNS_19FastThreadDumpStateE`, `_ZN7android9PerfSense26checkNormalThreadSelfBlockEx`, `_ZN7android9PerfSense7analyzeExxx`, `_ZN7android9PerfSenseC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijj`, `_ZN7android9PerfSenseC2ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijj`
- Symbols changed `system/system/lib64/libaudioflinger_fastpath.so`: +imports (6): `_ZNK7android6Thread6getTidEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__19to_stringEi`, `_ZNSt3__1plIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_12basic_stringIT_T0_T1_EEPKS6_RKS9_`, `vsnprintf`; +exports (7): `_ZN7android9PerfSense11checkJitterElll`, `_ZN7android9PerfSense13checkHalBlockEl`, `_ZN7android9PerfSense16analyzeWorkCycleElllPKNS_19FastThreadDumpStateE`, `_ZN7android9PerfSense26checkNormalThreadSelfBlockEl`, `_ZN7android9PerfSense7analyzeElll`, `_ZN7android9PerfSenseC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijm`, `_ZN7android9PerfSenseC2ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijm`
- Symbols changed `system/system/lib/libhwui.so`: -exports (1): `_ZN8SkCanvas16drawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`; +imports (5): `_ZN10dng_stringD1Ev`, `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_snifferP22dng_area_task_progress`, `_ZN7android14SurfaceTexture14getFrameNumberEv`, `_ZN8dng_host30Make_dng_rgb_to_rgb_table_dataERK13dng_rgb_table`, `_ZNK8dng_host21MakeJXLEncodeSettingsENS_13use_case_enumERK9dng_imagePK12dng_negative`; +exports (1): `_ZN8SkCanvas16drawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV4RK4SkV2RK6SkRectRK7SkPaint`; -imports (1): `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_sniffer`
- Symbols changed `system/system/lib64/libhwui.so`: -exports (1): `_ZN8SkCanvas16drawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV2S5_RK6SkRectRK7SkPaint`; +imports (5): `_ZN10dng_stringD1Ev`, `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_snifferP22dng_area_task_progress`, `_ZN7android14SurfaceTexture14getFrameNumberEv`, `_ZN8dng_host30Make_dng_rgb_to_rgb_table_dataERK13dng_rgb_table`, `_ZNK8dng_host21MakeJXLEncodeSettingsENS_13use_case_enumERK9dng_imagePK12dng_negative`; +exports (1): `_ZN8SkCanvas16drawRectMiShadowERK18GrSurfaceProxyViewS2_RK4SkV4RK4SkV2RK6SkRectRK7SkPaint`; -imports (1): `_ZN13dng_area_task15ProcessOnThreadEjRK8dng_rectRK9dng_pointP17dng_abort_sniffer`
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (6): `getPidQos`, `getTidQos`, `getprogname`, `resetTaskRtg`, `setTaskRtg`, `setTidQos`
- Symbols changed `system/system/lib/libsfplugin_ccodec.so`: +imports (6): `_ZN7android8String16C1EPKDs`, `_ZN7android8String16C1EPKc`, `_ZN7android8String16C1Ev`, `_ZN7android8String16D1Ev`, `_ZN7android8String16aSEOS0_`, `_ZNK7android8String168containsEPKDs`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (6): `getPidQos`, `getTidQos`, `getprogname`, `resetTaskRtg`, `setTaskRtg`, `setTidQos`
- Symbols changed `system/system/lib64/libsfplugin_ccodec.so`: +imports (6): `_ZN7android8String16C1EPKDs`, `_ZN7android8String16C1EPKc`, `_ZN7android8String16C1Ev`, `_ZN7android8String16D1Ev`, `_ZN7android8String16aSEOS0_`, `_ZNK7android8String168containsEPKDs`
- Symbols changed `system_ext/lib/libmivk.so`: -exports (2): `_ZN6vulkan4mivk3app6module21MiVkYuanshenMRPModule21PreVkCmdEndRenderPassEP17VkCommandBuffer_T`, `_ZN6vulkan4mivk3app6module21MiVkYuanshenMRPModule21PreVkCreateRenderPassEP10VkDevice_TPK22VkRenderPassCreateInfoPK21VkAllocationCallbacksPy`; +imports (1): `vkCmdClearAttachments`; +exports (224): `_ZN6vulkan4mivk3app13MiVkSGameData16ParsePayloadDataERKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor10OnBeginEndEv`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor19VkCreateImageHookedEP10VkDevice_TPK17VkImageCreateInfoPK21VkAllocationCallbacksPy`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor20VkDestroyImageHookedEP10VkDevice_TyPK21VkAllocationCallbacks`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor21VkCmdSetScissorHookedEP17VkCommandBuffer_TjjPK8VkRect2D`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor22VkCmdDrawIndexedHookedEP17VkCommandBuffer_Tjjjij`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor22VkCmdSetViewportHookedEP17VkCommandBuffer_TjjPK10VkViewport`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor23VkCreateImageViewHookedEP10VkDevice_TPK21VkImageViewCreateInfoPK21VkAllocationCallbacksPy` (+216 more in diff JSON)
- Symbols changed `system_ext/lib64/libmivk.so`: -exports (2): `_ZN6vulkan4mivk3app6module21MiVkYuanshenMRPModule21PreVkCmdEndRenderPassEP17VkCommandBuffer_T`, `_ZN6vulkan4mivk3app6module21MiVkYuanshenMRPModule21PreVkCreateRenderPassEP10VkDevice_TPK22VkRenderPassCreateInfoPK21VkAllocationCallbacksPP14VkRenderPass_T`; +imports (1): `vkCmdClearAttachments`; +exports (209): `_ZN6vulkan4mivk3app13MiVkSGameData16ParsePayloadDataERKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor10OnBeginEndEv`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor19VkCreateImageHookedEP10VkDevice_TPK17VkImageCreateInfoPK21VkAllocationCallbacksPP9VkImage_T`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor20VkDestroyImageHookedEP10VkDevice_TP9VkImage_TPK21VkAllocationCallbacks`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor21VkCmdSetScissorHookedEP17VkCommandBuffer_TjjPK8VkRect2D`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor22VkCmdDrawIndexedHookedEP17VkCommandBuffer_Tjjjij`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor22VkCmdSetViewportHookedEP17VkCommandBuffer_TjjPK10VkViewport`, `_ZN6vulkan4mivk3app18MiVkSGameProcessor23VkCreateImageViewHookedEP10VkDevice_TPK21VkImageViewCreateInfoPK21VkAllocationCallbacksPP13VkImageView_T` (+201 more in diff JSON)
- Symbols changed `vendor/lib/libswspatializer_ext.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib/soundfx/libswdap.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib/soundfx/libswgamedap.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib/soundfx/libswspatializer.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib/soundfx/libswvqe.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib64/libswspatializer_ext.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib64/soundfx/libswdap.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib64/soundfx/libswgamedap.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib64/soundfx/libswspatializer.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `vendor/lib64/soundfx/libswvqe.so`: +imports (3): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`; +exports (6): `_ZN5dolby24SpatializerEffectContext13setAudioFlagsEPvj`, `_ZN5dolby24SpatializerEffectContext17updateInputFormatEv`, `_ZN5dolby24SpatializerEffectContext20setUnMutedInChannelsEj`, `_ZN5dolby24SpatializerEffectContext24updateContentProcEnabledEb`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJRS1_EEEvDpOT_`, `_ZNSt3__16vectorI20audio_channel_mask_tNS_9allocatorIS1_EEE24__emplace_back_slow_pathIJS1_EEEvDpOT_`; -imports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`
- Symbols changed `system/system/lib/libcutils.so`: +imports (3): `pthread_mutexattr_destroy`, `pthread_mutexattr_init`, `pthread_mutexattr_setprotocol`; +exports (2): `pimutex_restore`, `pimutex_set`
- Symbols changed `system/system/lib64/libcutils.so`: +imports (3): `pthread_mutexattr_destroy`, `pthread_mutexattr_init`, `pthread_mutexattr_setprotocol`; +exports (2): `pimutex_restore`, `pimutex_set`
- Symbols changed `system/system/lib64/libsnapshot.so`: +imports (3): `pthread_mutexattr_destroy`, `pthread_mutexattr_init`, `pthread_mutexattr_setprotocol`; +exports (2): `pimutex_restore`, `pimutex_set`
- Symbols changed `system/system/lib/libstagefright_bufferqueue_helper.so`: +imports (3): `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`
- Symbols changed `system/system/lib64/libstagefright_bufferqueue_helper.so`: +imports (3): `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`
- Symbols changed `system/system/lib/libminikin.so`: -exports (2): `_ZN7minikin16MiuiLayoutHelper8getVaryXEj`, `_ZN7minikin6Layout12appendLayoutERKNS_11LayoutPieceEjfRKNS_12MinikinPaintE`; +exports (2): `_ZN7minikin16MiuiLayoutHelper8getVaryXEjb`, `_ZN7minikin6Layout12appendLayoutERKNS_11LayoutPieceEjfbRKNS_12MinikinPaintE`
- Symbols changed `system/system/lib64/libminikin.so`: -exports (2): `_ZN7minikin16MiuiLayoutHelper8getVaryXEj`, `_ZN7minikin6Layout12appendLayoutERKNS_11LayoutPieceEmfRKNS_12MinikinPaintE`; +exports (2): `_ZN7minikin16MiuiLayoutHelper8getVaryXEjb`, `_ZN7minikin6Layout12appendLayoutERKNS_11LayoutPieceEmfbRKNS_12MinikinPaintE`
- Symbols changed `vendor/lib/libspatializerparamstorage.so`: -exports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`; +imports (1): `_ZN5dolby13DapParamStore25isContentProcDisableParamEi`; +exports (2): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`
- Symbols changed `vendor/lib64/libspatializerparamstorage.so`: -exports (1): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdENSt3__110shared_ptrINS_10IEffectDlbEEEb`; +imports (1): `_ZN5dolby13DapParamStore25isContentProcDisableParamEi`; +exports (2): `_ZN5dolby21SpatializerParamCache10setProfileENS_23DlbSpatializerProfileIdE`, `_ZN5dolby21SpatializerParamCache24updateContentProcEnabledENSt3__110shared_ptrINS_10IEffectDlbEEEbb`
- Symbols changed `system_ext/lib64/libcameraopt.so`: +imports (2): `pidfd_open`, `pidfd_send_signal`; -imports (1): `kill`
- Symbols changed `system_ext/lib64/libaudioflingerimpl.so`: +imports (2): `_ZN7android9PerfSense7analyzeElll`, `_ZN7android9PerfSenseC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijm`
- Symbols changed `system/system/lib/libaudioflinger.so`: -exports (1): `_ZThn279772_N7android17DuplicatingThread17removeOutputTrackEPNS_17IAfPlaybackThreadE`; +exports (8): `_ZN7android9PerfSense11checkJitterExxx`, `_ZN7android9PerfSense13checkHalBlockEx`, `_ZN7android9PerfSense16analyzeWorkCycleExxxPKNS_19FastThreadDumpStateE`, `_ZN7android9PerfSense26checkNormalThreadSelfBlockEx`, `_ZN7android9PerfSense7analyzeExxx`, `_ZN7android9PerfSenseC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijj`, `_ZN7android9PerfSenseC2ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijj`, `_ZThn279780_N7android17DuplicatingThread17removeOutputTrackEPNS_17IAfPlaybackThreadE`
- Symbols changed `system/system/lib/libstagefright.so`: +imports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16Ei`; -imports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16E`
- Symbols changed `system/system/lib64/libbootanimation.so`: +imports (1): `memchr`; +exports (1): `_ZN7android8mStopAllE`
- Symbols changed `system/system/lib64/libstagefright.so`: +imports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16Ei`; -imports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16E`
- Symbols changed `system_ext/lib/libcameradngimpl.so`: +imports (1): `gDNGSuite`; -imports (1): `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`
- Symbols changed `system_ext/lib/libcameraopt_jni.so`: +imports (1): `ioctl`; +exports (1): `_Z40camopt_utils_process_getUseDspSessionCntP7_JNIEnvP8_jobjectiP8_jstring`
- Symbols changed `system_ext/lib/libmediastub.so`: -exports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16E`; +exports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16Ei`
- Symbols changed `system_ext/lib/libmisensorserviceimpl.so`: -exports (1): `_ZN7android26LightFovOptimizationSensor6kalmanEfffb`; +exports (1): `_ZN7android26LightFovOptimizationSensor6kalmanEfffbbb`
- Symbols changed `system_ext/lib/libmisurfaceflinger.so`: +imports (1): `_ZN7android24MiPerfSurfaceFlingerStub25dynamicallyAdjustPerfTypeEi`; +exports (1): `_ZN7android20MiSurfaceFlingerImpl35isMiuiCaptionForceClientCompositionEv`
- Symbols changed `system_ext/lib64/libcameradngimpl.so`: +imports (1): `gDNGSuite`; -imports (1): `_Z18EncodeLosslessJPEGPKtjjjjiiR10dng_stream`
- Symbols changed `system_ext/lib64/libcameraopt_jni.so`: +imports (1): `ioctl`; +exports (1): `_Z40camopt_utils_process_getUseDspSessionCntP7_JNIEnvP8_jobjectiP8_jstring`
- Symbols changed `system_ext/lib64/libmediastub.so`: -exports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16E`; +exports (1): `_ZN9MediaStub17VideoCallOneTrackEiiRKN7android8String16Ei`
- Symbols changed `system_ext/lib64/libmisensorserviceimpl.so`: -exports (1): `_ZN7android26LightFovOptimizationSensor6kalmanEfffb`; +exports (1): `_ZN7android26LightFovOptimizationSensor6kalmanEfffbbb`
- Symbols changed `system_ext/lib64/libmisurfaceflinger.so`: +imports (1): `_ZN7android24MiPerfSurfaceFlingerStub25dynamicallyAdjustPerfTypeEi`; +exports (1): `_ZN7android20MiSurfaceFlingerImpl35isMiuiCaptionForceClientCompositionEv`
- Symbols changed `system/system/bin/vold`: +imports (1): `_ZNSt3__116generic_categoryEv`
- Symbols changed `system_ext/lib/libaudiopolicymanagerimpl.so`: -exports (1): `_ZN7android22AudioPolicyManagerImpl26setParametersOutputForSingEPK18audio_attributes_tP19audio_stream_type_tPNS_26AudioPolicyClientInterfaceERKNS_2spINS_23SwAudioOutputDescriptorEEE`
- ... and 35 more symbol-changed binaries in diff JSON

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 0 | 29 | 317 | 0 |
| `odm` | 0 | 0 | 23 | 1158 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 3 | 5 | 186 | 1657 | 96 |
| `system` | 9 | 7 | 827 | 3301 | 656 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 21 | 0 | 480 | 2197 | 342 |
| `vendor` | 0 | 0 | 49 | 6006 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |

> Note: 2 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `packages:updated_md_table, native_binaries:symbols_changed_md_list`.
