# Firmware Diff: `OS2.0.204.0.VNEEUXM` -> `OS2.0.205.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| Build Date | 2025-07-15 | 2025-08-13 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-07-01 | 2025-08-01 |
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
| APKs added / removed / updated | +1 / -2 / ~67 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +2 / -8 / ~456 (15463 unchanged, 304 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Mon Jul 14 16:30:08 UTC 2025
-ro.bootimage.build.date.utc=1752510608
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Wed Aug 13 13:32:38 UTC 2025
+ro.bootimage.build.date.utc=1755091958
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.204.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.205.0.VNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `fcb14e665f8d` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `31f5dee116ec` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `8e73d94c56fb` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `dd426a519400` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `844bfda1bb34` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `c9aeac00d7b1` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `052d1bf61907` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `31acdedc5164` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `a551da9b16db` | - |
| `images/crclist.txt` | changed | 581 B | 579 B | -2 B | `3901d9194abb` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `20e769f8a36f` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `c0681b0f7478` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `3c34f841115f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `836a491ab604` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `ea9c6d0d0b93` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `e534b7564fe0` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `58ad7d83978f` | - |
| `images/lk.img` | changed | 3.50 MiB | 3.50 MiB | 0 B | `47d8c78fe727` | `34eb61da4_202507141635` -> `34eb61da4_202508131338` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `fae927312bb0` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `023a8589fba9` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `d0bee9c1af10` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.29 MiB | -9.5 KiB | `cec73a088ad7` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `dda6166316dd` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7b1c53f68130` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `d27300b40d98` | `20250714-163529` -> `20250813-133828` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `270be4ae7fef` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `bc684ca5a6be` | - |
| `images/sparsecrclist.txt` | changed | 823 B | 816 B | -7 B | `a6e2df0caa75` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `1fbe67586158` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `a76a6fb6b752` | - |
| `images/super.img` | changed | 7.79 GiB | 7.79 GiB | -1.89 MiB | `6bcf956b3117` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `b215bc9cdca3` | - |
| `images/userdata.img` | changed | 1.05 GiB | 1.05 GiB | 0 B | `cf2418063e62` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `4e8393370917` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `dd58bce8252f` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `34e78fb2715e` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `c5843c730108` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `d8ac30175538` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `deddcebfad68` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xbcc6a791
-init_boot_a 0xf351a2a9
-mcupm_a 0x59e9c67d
-mcf_ota_a 0x3566bc62
-gz_a 0x2a9c25bf
-spmfw_a 0xf98764a2
-mvpu_algo_a 0xab25a104
-pi_img_a 0x966cb902
-connsys_bt_a 0x21c570af
-connsys_gnss_a 0xaa8c71c9
-vbmeta_vendor_a 0x91312e1c
-connsys_wifi_a 0xcd836e4e
-preloader2 0xf82aed37
-dtbo_a 0x3af3bcd5
-gpueb_a 0x6867b299
-vbmeta_a 0xcd662b9d
-scp_a 0x8b64263f
-boot_a 0x6c3cfc43
-preloader1 0xf82aed37
-lk_a 0x9be6e3a2
-ccu_a 0x15eaae3f
-vcp_a 0x3154884c
-apusys_a 0x3819dd0a
-dpm_a 0xa9017e6f
-sspm_a 0x154b181e
-tee_a 0x2c6e68bc
-vbmeta_system_a 0x820f2a6c
-logo_a 0x8e225c19
+vendor_boot_a 0x62dc0ca8
+init_boot_a 0x96d148f
+mcupm_a 0x268d828
+mcf_ota_a 0x10a87df3
+gz_a 0x3c9d39a8
+spmfw_a 0xf75e25b5
+mvpu_algo_a 0x8c561709
+pi_img_a 0x2949fd0c
+connsys_bt_a 0x4dadd96d
+connsys_gnss_a 0x86ac4aff
+vbmeta_vendor_a 0xbe699cb0
+connsys_wifi_a 0xc1e514a8
+preloader2 0x85ba25b3
+dtbo_a 0xaac14027
+gpueb_a 0x4d432210
+vbmeta_a 0xee2074df
+scp_a 0xa9ab0b1b
+boot_a 0xf15ea263
+preloader1 0x85ba25b3
+lk_a 0xd0ccf5aa
+ccu_a 0x3ee4aad4
+vcp_a 0x524dd509
+apusys_a 0xd80df2e9
+dpm_a 0xa19e9539
+sspm_a 0x7f95c3e6
+tee_a 0x23ed9bd1
+vbmeta_system_a 0x5b47ec8d
+logo_a 0x6e3c42a5
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0x84f4503c 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xd6c28a83 0x933c0b6b 0x24671caf 0xa30b763a 0xfebddef6 0x32630082 0x54aaace8 0x21a132a8 0x707912f0 0x9fe43e1d 0x87622fc4 0x1e5fed63 0xf8b8d852 0x3c4f0af2 0x7853b9b6 0xd6e2bff7 0xddfe6161 0x3d7d4f67 0x23d7d107 0x81ae4a55 0x1b4bb097 0x1875eaed 0xfe15472 0xe7622900 0x94d9fd83 0xc754189 0xeec08cf2 0x1824856f 0x714ef273 0x5bd8a9ea 0x51d83ab0 0xa4d355c9 0xd3ae7389 0xcd976a54 0xe8c1a2fa 0x185ab7ff 0x61d0341e 0x8a08d36 0xe4baa79a 0x437269ef 0x4f6e2f95 0x525a54ec 0x6da97986 0x8778952d 0xdb6bc3a8 0x50c4d004 0xe15fdf14 0x1706e508 0x74835330 0xb2a06f8d 0x645557d5 0x7b94e212 0x4d07510e 0xd69ef779 0xe6bbfc23 0xe54f3077 0x5aacc6fc
-userdata 9 0xf246029 0xdb32f943 0xd1d35763 0x285028f2 0x33f56848 0xe9f38046 0x480924c4 0x940063a8 0x64834947
+super 63 0xb5b19720 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xbad840b3 0xd5584607 0x9a0d6b7a 0x29da9e6 0x615a63cc 0xccbc44b2 0xfbb85ae4 0xa2bd8db7 0xc3264e1e 0x46f4fb6f 0xa173a374 0x68088af0 0xd81c823d 0xf08527d 0xf3a9b6b 0x2aad483d 0x601177eb 0xb24b5049 0x7d550247 0x5f7b0c67 0x552f61ec 0xab56afdd 0x3ae788b8 0xd7fef5d1 0x5053c8a4 0x667c2f6a 0x3f8d1575 0xfdf6a 0x9a888d28 0xf16497f9 0x654f1b1c 0xa2e6f0ee 0xab32943b 0xb7f09129 0xc777a73 0x4841aae0 0x6cc7721 0x50de8109 0x2ab048b 0x7d7a3432 0x5ade28ed 0xd6c5c4e1 0x4f955a37 0xdcd8fba5 0x963c6e5 0xafd44014 0x930a0646 0x9215075a 0x3aa46f44 0x8b1a64a5 0xf6aaf510 0x67d1bb75 0x6d344688 0xd5956593 0x78fe1664 0xffc8091c 0xea1dd693
+userdata 9 0x6848940 0xdb32f943 0xd1d35763 0x285028f2 0x33f56848 0xe9f38046 0x480924c4 0x940063a8 0x64834947
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 830.16 MiB | 819.23 MiB | -10.93 MiB | 273 -> 273 |
| `odm` | `main_a` | unchanged | 887.48 MiB | 887.48 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.07 GiB | 3.08 GiB | +9.05 MiB | 1685 -> 1679 |
| `system` | `main_a` | resized | 782.15 MiB | 782.16 MiB | +16.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 701.70 MiB | 701.70 MiB | 0 B | 2415 -> 2415 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.203.0.VNEEUXM` | `OS2.0.204.0.VNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `12` | `13` |
| `system` | `ro.build.version.security_patch` | changed | `2025-07-01` | `2025-08-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-07-01` | `2025-08-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Jul 14 16:30:08 UTC 2025` | `Wed Aug 13 13:32:38 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1752510608` | `1755091958` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Jul 14 16:30:08 UTC 2025` | `Wed Aug 13 13:32:38 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1752510608` | `1755091958` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Tue Jul 15 00:32:29 CST 2025` | `Wed Aug 13 21:36:55 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1752510749` | `1755092215` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `system` | `ro.build.date` | `Tue Jul 15 00:32:13 CST 2025` | `Wed Aug 13 21:36:41 CST 2025` |
| `system` | `ro.build.date.utc` | `1752510733` | `1755092201` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.204.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-686813-fmzqx-11f7q-hwwqp` | `pangu-build-component-system-732378-b9ztg-013pw-53tdx` |
| `system` | `ro.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Tue Jul 15 00:32:13 CST 2025` | `Wed Aug 13 21:36:41 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1752510733` | `1755092201` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Jul 14 16:30:08 UTC 2025` | `Wed Aug 13 13:32:38 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1752510608` | `1755091958` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Jul 15 00:32:13 CST 2025` | `Wed Aug 13 21:36:41 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1752510733` | `1755092201` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Jul 14 16:30:08 UTC 2025` | `Wed Aug 13 13:32:38 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1752510608` | `1755091958` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Jul 14 16:30:08 UTC 2025` | `Wed Aug 13 13:32:38 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1752510608` | `1755091958` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -2 / ~69)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miui.compass` | added (moved from `product`) | `16.1.8.0` | +4.15 MiB |
| apk | `com.aura.oobe.deutsche` | removed | `7.1.32.0` | -20.10 MiB |
| apk | `com.miui.compass` | removed (moved to `mi_ext`) | `16.1.7.0` | -3.93 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | +20.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `android.miui.overlay` | updated | `1.0.0` -> `1.0.0` | +52 B |
| apk | `com.google.android.dialer` | updated | `157.0.718039222` -> `160.0.721057090` | +380.9 KiB |
| apk | `com.mi.appfinder` | updated | `1.0.1-Lollipop` -> `1.1.0` | +63.1 KiB |
| apk | `com.mi.global.bbs` | updated | `5.4.16` -> `5.4.19` | +264.6 KiB |
| apk | `com.mi.global.shop` | updated | `4.18.1` -> `4.24.1` | -1.15 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.18` -> `13.33.38` | -557.1 KiB |
| apk | `com.miui.euicc` | updated | `3.1.5` -> `3.1.6` | +8.0 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202505080` -> `16.202507020` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.11.0` -> `16.14.0` | +437.5 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.12` -> `3.6.7.14` | +595.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.29` -> `2.4.48` | -3.04 MiB |
| apk | `com.xiaomi.mipicks` | updated | `36.8.5.2` -> `38.6.2.0` | +2.80 MiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.822` -> `9.10.826` | +84.0 KiB |
| apk | `de.telekom.tsc` | updated | `A16.00.00` -> `A17.00.02` | +555.2 KiB |
| apk | `com.android.camera` | updated | `6.1.000290.0` -> `6.1.000490.0` | +916.5 KiB |
| apk | `com.android.deskclock` | updated | `16.37.0` -> `16.52.0` | +12.4 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | -192 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.109` -> `25.01.20.110` | +4.0 KiB |
| apk | `com.android.soundrecorder` | updated | `6.2.12` -> `6.2.22` | +196.3 KiB |
| apk | `com.android.thememanager` | updated | `2.7.6.7-global` -> `2.7.8.28-global` | -2.45 MiB |
| apk | `com.android.updater` | updated | `8.9.2` -> `8.9.4` | -32.6 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240054` -> `V1-240309` | -64.7 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.43` -> `3.1.0.54` | -11.9 KiB |
| apk | `com.milink.service` | updated | `16.1.6.4.2504222021` -> `16.1.6.8.2507071643` | +529.9 KiB |
| apk | `com.miui.accessibility` | updated | `V0.5.3.GL` -> `V0.6.3.GL` | +68.4 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.15.2` -> `3.22.1` | +1.74 MiB |
| apk | `com.miui.aod` | updated | `RELEASE-2236.1.0.0-06132339` -> `RELEASE-2245.0.0.0-08062104` | +1.59 MiB |
| apk | `com.miui.backup` | updated | `6.5.5.3-OS2` -> `6.5.6.1-OS2` | +56.2 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.2.20` -> `16.0.5.3` | +355.9 KiB |
| apk | `com.miui.calculator` | updated | `15.3.12` -> `15.4.3` | +56.2 KiB |
| apk | `com.miui.cit` | updated | `1.1.8` -> `1.3.1` | +31.4 KiB |
| apk | `com.miui.cleaner` | updated | `814.1.250427.release` -> `818.1.250704.release` | +12.0 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.26.5` -> `1.12.1.6.27.7` | +32.0 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.5.05` -> `1.12.0.5.51` | +1003.0 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-6` -> `1.20.2.5-7` | -1.2 KiB |
| apk | `com.miui.gallery` | updated | `3.8.0.14-global` -> `4.2.2.8-global` | -5.79 MiB |
| apk | `com.miui.guardprovider` | updated | `2.0.1-20240828.1` -> `2.1.1-20250604.1` | +201.4 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11269-06090915` -> `RELEASE-5.39.40.11580-08071937` | +296.1 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.10.0.5-global` -> `1.10.0.8.1-global` | +187.8 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2025053006(MediaViewer-Global-ROM)` -> `v2102250802(MediaViewer-Global-ROM)` | -530 B |
| apk | `com.miui.mishare.connectivity` | updated | `3.7.10.global` -> `3.7.12.global` | +28.1 KiB |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250512` -> `15-3.0-2-20250604` | -4.80 MiB |
| apk | `com.miui.miwallpaper` | updated | `4.5.8-ALPHA-05221608` -> `4.7.0-ALPHA-08061305` | +28.6 KiB |
| apk | `com.miui.notes` | updated | `1.2.9.3` -> `1.3.1.3` | +336.7 KiB |
| apk | `com.miui.phrase` | updated | `4.0.7` -> `4.0.8` | +4.0 KiB |
| apk | `com.miui.player` | updated | `9.15.03.033110i` -> `9.20.02.073011i` | +2.69 MiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.3.1.0` -> `2.14.4.2.0` | +188.4 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.27-05221454` -> `RELEASE-1.5.2.35-08101614` | +40.1 KiB |
| apk | `com.miui.securitycenter` | updated | `10.9.0-250522.1.1` -> `11.0.2-250806.1.1` | +1.70 MiB |
| apk | `com.miui.securitycore` | updated | `2.3.1-2-250507` -> `2.3.9-2-250729` | +1.19 MiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +16.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.4.0.0.0` -> `15.4.0.3.0` | +4.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2025033101(MiVideo-GROM)` -> `2025060103(MiVideo-GROM)` | +5.55 MiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.7` -> `G-16.0.5.9` | +184.4 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.07` -> `R-24.11.05.13` | +32.0 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.5.2.60` -> `5.6.1.60` | -9.11 MiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025050909` -> `2.3.2-2025072810` | -311.0 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.2.144.10` -> `4.2.146.10` | +5.9 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.35` -> `global-16.00.37` | 0 B |
| apk | `com.xiaomi.misettings` | updated | `15.00.0521.00-phone` -> `15.00.0612.00-phone` | -24.4 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.13` -> `13.2204.15` | +16.0 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.05.14-R` -> `25.08.01-R` | +7.6 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.4.1.0` -> `16.0.4.96.0` | +93.5 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 25 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 2 | 21 | 250 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 6 | 103 | 1576 | 50 |
| `system` | 0 | 0 | 225 | 3787 | 209 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 53 | 2362 | 45 |
| `vendor` | 0 | 0 | 27 | 6014 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
