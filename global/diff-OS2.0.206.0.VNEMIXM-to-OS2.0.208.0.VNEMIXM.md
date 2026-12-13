# Firmware Diff: `OS2.0.206.0.VNEMIXM` -> `OS2.0.208.0.VNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| Build Date | 2025-11-13 | 2025-12-17 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-11-01 | 2025-12-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 3 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~926 (14868 unchanged, 826 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Nov 13 03:16:49 UTC 2025
-ro.bootimage.build.date.utc=1763003809
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys
+ro.bootimage.build.date=Wed Dec 17 09:11:42 UTC 2025
+ro.bootimage.build.date.utc=1765962702
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.206.0.VNEMIXM
+ro.bootimage.build.version.incremental=OS2.0.208.0.VNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `4e36d0eb9061` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `6747ef3a3498` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `b2bc5ed399c8` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `76880787408f` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `8c4732b3ccaf` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `0f55b186d382` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `3cefe61cf2f0` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8c7b4055c7a9` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `683d9f0e7b08` | - |
| `images/crclist.txt` | changed | 580 B | 580 B | 0 B | `c6898069d5c8` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `1deef431124c` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `fe39e07d4cdf` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `7be09a36b43c` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `3aaf388c5053` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `f8cf456a0569` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `9ae6c4865a71` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `a71340f543c5` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `2eea7f9e3bbe` | `54beb40f6_202511130325` -> `54beb40f6_202512170917` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `6ea859dd0072` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `71c98b236c27` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `c9ef297cf2dc` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | -864 B | `45319aa4ef71` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `57ef83267199` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `32592ac5f18f` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `89449f1c2309` | `20251113-032519` -> `20251217-091747` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `fafe4e5b9d66` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `ef98cbac6738` | - |
| `images/sparsecrclist.txt` | changed | 859 B | 857 B | -2 B | `44322f8acd48` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `6f4a9e2f2267` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `1538e5992eb6` | - |
| `images/super.img` | changed | 7.69 GiB | 7.69 GiB | +1020.0 KiB | `9311676db621` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `9f0c99669357` | - |
| `images/userdata.img` | changed | 1.60 GiB | 1.60 GiB | 0 B | `6f117eec7cb1` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `86091e8d820f` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0d781e2dd1fa` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f53fb932a258` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `46e87fd65f64` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `f8375b80eac0` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `69d481f83abd` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xdd2edbc7
-init_boot_a 0xfc158f5c
-mcupm_a 0x9c36e3d0
-mcf_ota_a 0xf8536322
-gz_a 0x21df801d
-spmfw_a 0x5a0c71e1
-mvpu_algo_a 0x42c1a844
-pi_img_a 0xc456822b
-connsys_bt_a 0x6ee80312
-connsys_gnss_a 0xb2d5b7ad
-vbmeta_vendor_a 0x2c3cf441
-connsys_wifi_a 0x126b3013
-preloader2 0x95fd9c76
-dtbo_a 0xa21d0f9b
-gpueb_a 0x16c1b842
-vbmeta_a 0x6ae42ace
-scp_a 0x63f7fb0b
-boot_a 0x2d127be1
-preloader1 0x95fd9c76
-lk_a 0x801072fc
-ccu_a 0x2532208f
-vcp_a 0x9bd12735
-apusys_a 0xd3e28a71
-dpm_a 0xc46c2ce9
-sspm_a 0xb55862a8
-tee_a 0x3cf9f2e7
-vbmeta_system_a 0xf60a79bf
-logo_a 0x3cda697
+vendor_boot_a 0xb9f38154
+init_boot_a 0xf9cc21ad
+mcupm_a 0x93f590eb
+mcf_ota_a 0x80be2669
+gz_a 0x9d5d0c89
+spmfw_a 0xbaa60ba9
+mvpu_algo_a 0x1232eb01
+pi_img_a 0xb0463137
+connsys_bt_a 0x1454df56
+connsys_gnss_a 0x9151b7bf
+vbmeta_vendor_a 0x3cf0b07a
+connsys_wifi_a 0x6ef9d559
+preloader2 0xdf23778a
+dtbo_a 0x59917bb2
+gpueb_a 0xc7a17142
+vbmeta_a 0x82e0b9f8
+scp_a 0xd9b95bbf
+boot_a 0x6ba7a5dd
+preloader1 0xdf23778a
+lk_a 0x182c1114
+ccu_a 0xe8de11bd
+vcp_a 0x44018305
+apusys_a 0xb79b62da
+dpm_a 0x14a5fe6
+sspm_a 0x42c2acea
+tee_a 0xfa40067b
+vbmeta_system_a 0x275e6cea
+logo_a 0x8abcfd78
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x917e696b 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0xc71d39b9 0xd1382a10 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0x903ed544 0x21a7b774 0x2d3f6fa2 0xcdbfc433 0x828f2190 0xbce60cee 0x880a08b2 0x22973aaa 0x516eb4f9 0x6acbb587 0x66a3534d 0xe6e6d74d 0x2554958 0x34df2793 0xb778bb0 0x3b7d207c 0x4b32a30b 0x271df04e 0x9d9d12b2 0xcf0456cb 0xe894e7a8 0xf12019e5 0xd3f0f06e 0xc18ea3e5 0xf118e5d9 0xba9d79d0 0xee76b34b 0xf3b74480 0xd94f177f 0x6d6dba39 0x4155d658 0x7aa4533a 0x67b81eee 0x47b72115 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0x2793e0b3 0x6a9a54e3 0x2c8fb982 0x5bd7865a 0x5d5ed1e2 0x6f6d32d0 0x30268d75 0x15b725f4
-userdata 13 0xf43c36b5 0x3f85a3c6 0x487c2c8b 0xf6ddd1dd 0xdcef4d63 0x8a8286af 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x391d7443 0x78bc7219
+super 62 0xb40a8501 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x77566bbc 0x3e4baee1 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0x903ed544 0x21a7b774 0x2d3f6fa2 0xcdbfc433 0x828f2190 0xbce60cee 0x880a08b2 0x22973aaa 0x516eb4f9 0x6acbb587 0x66a3534d 0xe6e6d74d 0x8b4d8a88 0x85bace02 0x372c4e7e 0x5deec9da 0x46b0e0fd 0x387556bb 0xbcb1b08e 0x505ee6f0 0xdaf9b2f3 0x8351c377 0x104f85a4 0x3004cca6 0xdcf0a5f2 0xc51361 0x5693eace 0x64826dbf 0x9ac1c6d5 0xb05072c5 0x3692fc7e 0xd160c321 0x1e3c3610 0x6a998710 0xf59d650 0x74779dc2 0x9f7e4d87 0x67244d41 0xf9b9ab75 0x184cf62c 0x6768bb7 0x1b9c9b3a 0xd7b29053 0xc6ce4848 0x7e04f3d4 0x83568ae6
+userdata 13 0xa271ecf0 0x3f85a3c6 0x487c2c8b 0xf6ddd1dd 0xdcef4d63 0x8a8286af 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x391d7443 0x78bc7219
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 811.72 MiB | 811.72 MiB | 0 B | 161 -> 161 |
| `odm` | `main_a` | resized | 887.49 MiB | 887.48 MiB | -4.0 KiB | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 2.99 GiB | 2.99 GiB | 0 B | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.14 MiB | 783.14 MiB | +1016.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 697.09 MiB | 697.09 MiB | 0 B | 2408 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +8.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.16 MiB | 17.16 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `14` | `15` |
| `system` | `ro.build.version.security_patch` | changed | `2025-11-01` | `2025-12-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-11-01` | `2025-12-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Nov 13 03:16:49 UTC 2025` | `Wed Dec 17 09:11:42 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1763003809` | `1765962702` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Nov 13 03:16:49 UTC 2025` | `Wed Dec 17 09:11:42 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1763003809` | `1765962702` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `product` | `ro.product.build.date` | `Thu Nov 13 11:18:57 CST 2025` | `Wed Dec 17 17:12:43 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1763003937` | `1765962763` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `system` | `ro.build.date` | `Thu Nov 13 11:18:41 CST 2025` | `Wed Dec 17 17:12:28 CST 2025` |
| `system` | `ro.build.date.utc` | `1763003921` | `1765962748` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNEMIXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.208.0.VNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-861187-tvn5c-blmv8-h6432` | `pangu-build-component-system-394507-76632-j5fmn-svrzj` |
| `system` | `ro.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `system` | `ro.system.build.date` | `Thu Nov 13 11:18:41 CST 2025` | `Wed Dec 17 17:12:28 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1763003921` | `1765962748` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Nov 13 03:16:49 UTC 2025` | `Wed Dec 17 09:11:42 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1763003809` | `1765962702` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Nov 13 11:18:41 CST 2025` | `Wed Dec 17 17:12:28 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1763003921` | `1765962748` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Nov 13 03:16:49 UTC 2025` | `Wed Dec 17 09:11:42 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1763003809` | `1765962702` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Nov 13 03:16:49 UTC 2025` | `Wed Dec 17 09:11:42 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1763003809` | `1765962702` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.206.0.VNEMIXM` | `OS2.0.208.0.VNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.208.0.VNEMIXM:user/release-keys` |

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
| `mi_ext` | 0 | 0 | 1 | 160 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 71 | 1600 | 66 |
| `system` | 0 | 0 | 550 | 3462 | 526 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 252 | 2156 | 234 |
| `vendor` | 0 | 0 | 25 | 6016 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
