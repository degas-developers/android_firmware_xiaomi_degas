# Firmware Diff: `OS2.0.203.0.VNEEUXM` -> `OS2.0.204.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| Build Date | 2025-06-17 | 2025-07-15 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-06-01 | 2025-07-01 |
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
| APKs added / removed / updated | +0 / -0 / ~13 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~893 (15034 unchanged, 803 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Tue Jun 17 12:57:23 UTC 2025
-ro.bootimage.build.date.utc=1750165043
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Mon Jul 14 16:30:08 UTC 2025
+ro.bootimage.build.date.utc=1752510608
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.203.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.204.0.VNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `a71fa3fab93b` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `e6998da4b907` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `75193d99ec7d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `c5fd171c0d74` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `12d48eb5eb0a` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `db6911904e66` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `adcbe147dc72` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `bfd4c8e4fd72` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `584c905aed9e` | - |
| `images/crclist.txt` | changed | 580 B | 581 B | +1 B | `e881067deb6e` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `5b86ef43af2e` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `54fcfa9572ae` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `33bf88fb6db5` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `61952b96ee55` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `fff338fc2adc` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `a39489b894ed` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f97f4d895f51` | - |
| `images/lk.img` | changed | 3.50 MiB | 3.50 MiB | 0 B | `d3f90e356d1c` | `34eb61da4_202506171302` -> `34eb61da4_202507141635` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `b5b179c80c21` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `c8d9e0fe4877` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `4ea638a958ce` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.30 MiB | +3.4 KiB | `3dbe9a887125` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `17f7f4d42225` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `3d06bbc6ce18` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `ca2ed9e298ef` | `20250617-130227` -> `20250714-163529` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -3 B | `58cd54244e9d` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `188d5ce1638b` | - |
| `images/sparsecrclist.txt` | changed | 839 B | 823 B | -16 B | `5780dd803e4a` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `6965c99beeb3` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `b5d8f6628d40` | - |
| `images/super.img` | changed | 7.79 GiB | 7.79 GiB | +5.01 MiB | `b896641f23e6` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `bc104425efa5` | - |
| `images/userdata.img` | changed | 1.18 GiB | 1.05 GiB | -126.37 MiB | `89900d6376f0` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `a40b9b9d047d` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `7f4cd01e7efe` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c5bef305dbc2` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `dcd3002d266d` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `24a33758cac7` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `4b2685366926` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xb438a962
-init_boot_a 0xd7f79efe
-mcupm_a 0x3ad62c76
-mcf_ota_a 0xb74bc695
-gz_a 0xf3b97288
-spmfw_a 0x8a6830b6
-mvpu_algo_a 0x247e075f
-pi_img_a 0x4272fd1
-connsys_bt_a 0xf94958e7
-connsys_gnss_a 0x5bc2e7c7
-vbmeta_vendor_a 0xa721b63b
-connsys_wifi_a 0x941b5851
-preloader2 0x1c120d94
-dtbo_a 0x1aea94aa
-gpueb_a 0xcbf4f4f9
-vbmeta_a 0xb95a53ba
-scp_a 0x4e6d4a22
-boot_a 0xb008cd3f
-preloader1 0x1c120d94
-lk_a 0x9a74bacb
-ccu_a 0x36079179
-vcp_a 0x9eccad7d
-apusys_a 0x305fdfe0
-dpm_a 0x3d3f2c7d
-sspm_a 0xfba12053
-tee_a 0x45a8e0c2
-vbmeta_system_a 0x36c76544
-logo_a 0x372581d9
+vendor_boot_a 0xbcc6a791
+init_boot_a 0xf351a2a9
+mcupm_a 0x59e9c67d
+mcf_ota_a 0x3566bc62
+gz_a 0x2a9c25bf
+spmfw_a 0xf98764a2
+mvpu_algo_a 0xab25a104
+pi_img_a 0x966cb902
+connsys_bt_a 0x21c570af
+connsys_gnss_a 0xaa8c71c9
+vbmeta_vendor_a 0x91312e1c
+connsys_wifi_a 0xcd836e4e
+preloader2 0xf82aed37
+dtbo_a 0x3af3bcd5
+gpueb_a 0x6867b299
+vbmeta_a 0xcd662b9d
+scp_a 0x8b64263f
+boot_a 0x6c3cfc43
+preloader1 0xf82aed37
+lk_a 0x9be6e3a2
+ccu_a 0x15eaae3f
+vcp_a 0x3154884c
+apusys_a 0x3819dd0a
+dpm_a 0xa9017e6f
+sspm_a 0x154b181e
+tee_a 0x2c6e68bc
+vbmeta_system_a 0x820f2a6c
+logo_a 0x8e225c19
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0x7c48f03e 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x14052516 0x1c417e49 0x24671caf 0xa30b763a 0xfebddef6 0x32630082 0x54aaace8 0x21a132a8 0x707912f0 0x9fe43e1d 0x87622fc4 0x1e5fed63 0xf8b8d852 0x3c4f0af2 0x7853b9b6 0xd6e2bff7 0xddfe6161 0x3d7d4f67 0x23d7d107 0x81ae4a55 0x1b4bb097 0x1875eaed 0x87280429 0xc6f7e7fd 0x18671a83 0x86f2201e 0xa1627c8f 0x2272ea2d 0x73b5ac35 0x40b3df12 0x53cfea56 0x806b9698 0xacbdc4ee 0xaf18631f 0xef33cd28 0xd406b729 0x8cf1fc99 0x22bcd63d 0x3d104cde 0xde9dd756 0xf5e6f93b 0xa824acea 0x571f4cd4 0x14637955 0x37a8a4df 0x50c4d004 0xe15fdf14 0x1706e508 0x74835330 0x6b1c31ab 0x801f842e 0x7b94e212 0x4d07510e 0x88664498 0x6df31b86 0x5f52e1d3 0x4364a204
-userdata 10 0xdf7db059 0x283be443 0x645e2c68 0x45121b7c 0x1ec03683 0x63f7426a 0xc248794c 0x847d8b8a 0xfe1a78e3 0xb6310c4f
+super 63 0x84f4503c 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xd6c28a83 0x933c0b6b 0x24671caf 0xa30b763a 0xfebddef6 0x32630082 0x54aaace8 0x21a132a8 0x707912f0 0x9fe43e1d 0x87622fc4 0x1e5fed63 0xf8b8d852 0x3c4f0af2 0x7853b9b6 0xd6e2bff7 0xddfe6161 0x3d7d4f67 0x23d7d107 0x81ae4a55 0x1b4bb097 0x1875eaed 0xfe15472 0xe7622900 0x94d9fd83 0xc754189 0xeec08cf2 0x1824856f 0x714ef273 0x5bd8a9ea 0x51d83ab0 0xa4d355c9 0xd3ae7389 0xcd976a54 0xe8c1a2fa 0x185ab7ff 0x61d0341e 0x8a08d36 0xe4baa79a 0x437269ef 0x4f6e2f95 0x525a54ec 0x6da97986 0x8778952d 0xdb6bc3a8 0x50c4d004 0xe15fdf14 0x1706e508 0x74835330 0xb2a06f8d 0x645557d5 0x7b94e212 0x4d07510e 0xd69ef779 0xe6bbfc23 0xe54f3077 0x5aacc6fc
+userdata 9 0xf246029 0xdb32f943 0xd1d35763 0x285028f2 0x33f56848 0xe9f38046 0x480924c4 0x940063a8 0x64834947
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 825.12 MiB | 830.16 MiB | +5.03 MiB | 273 -> 273 |
| `odm` | `main_a` | resized | 887.52 MiB | 887.48 MiB | -40.0 KiB | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.07 GiB | 3.07 GiB | 0 B | 1685 -> 1685 |
| `system` | `main_a` | unchanged | 782.15 MiB | 782.15 MiB | 0 B | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 701.69 MiB | 701.70 MiB | +4.0 KiB | 2415 -> 2415 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.15 MiB | +4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.202.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `11` | `12` |
| `system` | `ro.build.version.security_patch` | changed | `2025-06-01` | `2025-07-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-06-01` | `2025-07-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Jun 17 12:57:23 UTC 2025` | `Mon Jul 14 16:30:08 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1750165043` | `1752510608` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Jun 17 12:57:23 UTC 2025` | `Mon Jul 14 16:30:08 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1750165043` | `1752510608` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Tue Jun 17 21:01:17 CST 2025` | `Tue Jul 15 00:32:29 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1750165277` | `1752510749` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `system` | `ro.build.date` | `Tue Jun 17 21:01:00 CST 2025` | `Tue Jul 15 00:32:13 CST 2025` |
| `system` | `ro.build.date.utc` | `1750165260` | `1752510733` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.203.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.204.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-648327-x80lg-tfq3z-j27d0` | `pangu-build-component-system-686813-fmzqx-11f7q-hwwqp` |
| `system` | `ro.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Tue Jun 17 21:01:00 CST 2025` | `Tue Jul 15 00:32:13 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1750165260` | `1752510733` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Jun 17 12:57:23 UTC 2025` | `Mon Jul 14 16:30:08 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1750165043` | `1752510608` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Jun 17 21:01:00 CST 2025` | `Tue Jul 15 00:32:13 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1750165260` | `1752510733` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Jun 17 12:57:23 UTC 2025` | `Mon Jul 14 16:30:08 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1750165043` | `1752510608` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Jun 17 12:57:23 UTC 2025` | `Mon Jul 14 16:30:08 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1750165043` | `1752510608` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~14)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.altice.android.myapps` | updated | `1.8.2` -> `1.9.2` | +3.99 MiB |
| apk | `com.amazon.appmanager` | updated | `1.0.33.2` -> `1.1.34.1` | +6.2 KiB |
| apk | `com.dti.telefonica` | updated | `21.1.0-190` -> `22.1.47-509` | +1.62 MiB |
| apk | `com.orange.aura.oobe` | updated | `7.1.34.0` -> `8.2.13.2` | -1.44 MiB |
| apk | `com.orange.update` | updated | `6.2.2.1` -> `6.3.2` | -1.06 MiB |
| apk | `com.sfr.android.sfrjeux` | updated | `9.0.3` -> `9.2.2` | +6.81 MiB |
| apk | `tv.chili.companion.android` | updated | `1.4` -> `1.5` | -2.3 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.ons` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.blockednumber` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 24 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 9 | 264 | 0 |
| `odm` | 0 | 0 | 20 | 1155 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 74 | 1611 | 68 |
| `system` | 0 | 0 | 512 | 3500 | 502 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 239 | 2176 | 233 |
| `vendor` | 0 | 0 | 31 | 6010 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
