# Firmware Diff: `OS2.0.3.0.VNETRXM` -> `OS2.0.101.0.VNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| Build Date | 2025-01-23 | 2025-03-26 |
| HyperOS | 2.0 | 2.1 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-01-01 | 2025-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +2 / -2 / ~68 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +105 / -17 / ~1160 (14455 unchanged, 885 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~4 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~6 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 6 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/mtk_charger_framework.ko`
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
-ro.bootimage.build.date=Thu Jan 23 14:13:10 UTC 2025
-ro.bootimage.build.date.utc=1737641590
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys
+ro.bootimage.build.date=Wed Mar 26 09:34:31 UTC 2025
+ro.bootimage.build.date.utc=1742981671
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.3.0.VNETRXM
+ro.bootimage.build.version.incremental=OS2.0.101.0.VNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `356f07c3f625` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `78c67371fb38` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `9743b42557b5` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1a6cdf3740a6` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `d56a1390e979` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `cbb89892ab1c` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `f13fdc55aca3` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `6bc256676e31` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `fef7ce1270c5` | - |
| `images/crclist.txt` | changed | 578 B | 581 B | +3 B | `2c92afc534d7` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `1dceb9d6791e` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `453c960f26cc` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `6a4c3db79fa4` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `618e8c93250e` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `f7186835856a` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `fe069df0abf7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `8f0c34a19dce` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `ae6318279554` | `b2e4d41_202501231418` -> `b2e4d4181_202503260939` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `02d744d62afc` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `2c96d1f82b8e` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `37575a23b73f` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | +736 B | `e7bac03d0702` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `352de079738b` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a843048126d4` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `2e22c840740c` | `20250123-141804` -> `20250326-093922` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `7ceea1f95a36` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `1a5f7bf0452e` | - |
| `images/sparsecrclist.txt` | changed | 814 B | 800 B | -14 B | `29dc5cb6fb80` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `543e15e9d27c` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `279d80ea650c` | - |
| `images/super.img` | changed | 7.61 GiB | 7.61 GiB | -5.98 MiB | `acfa037445c3` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `1cf38be791b3` | - |
| `images/userdata.img` | changed | 1.00 GiB | 1022.82 MiB | -2.01 MiB | `2252c1fa8123` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `4cd9d523c6db` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `37aa568a8bed` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `fa4da2177384` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `f5ae95c4ff8c` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `9bc252e05b0f` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `df3631b8bc0e` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x281ba3b9
-init_boot_a 0xa3bf9e95
-mcupm_a 0xae92c755
-mcf_ota_a 0x3a06878
-gz_a 0xcd5ddad6
-spmfw_a 0xa0cce29c
-mvpu_algo_a 0x2f574eac
-pi_img_a 0xad81378a
-connsys_bt_a 0xed55a0e4
-connsys_gnss_a 0x95e81c52
-vbmeta_vendor_a 0x9b5973db
-connsys_wifi_a 0xfe5ec6f1
-preloader2 0xe8a316b
-dtbo_a 0x32f530a0
-gpueb_a 0xbf113a9a
-vbmeta_a 0x8904e166
-scp_a 0x14644d0b
-boot_a 0xd3f31f7c
-preloader1 0xe8a316b
-lk_a 0x2c656096
-ccu_a 0x6b29c575
-vcp_a 0xa87345bf
-apusys_a 0xdd5d172e
-dpm_a 0x61b78ddb
-sspm_a 0x932d740e
-tee_a 0xfd347f98
-vbmeta_system_a 0xc0f44832
-logo_a 0x971a8496
+vendor_boot_a 0x609078ec
+init_boot_a 0xf1dec065
+mcupm_a 0xfe789b0d
+mcf_ota_a 0x4176af89
+gz_a 0x1b5441e6
+spmfw_a 0x3c8578f6
+mvpu_algo_a 0xd914cc2d
+pi_img_a 0x4dc5bcbc
+connsys_bt_a 0xf11d1284
+connsys_gnss_a 0x104ed5c7
+vbmeta_vendor_a 0x94aa8acc
+connsys_wifi_a 0xb9a73e09
+preloader2 0xbc982c73
+dtbo_a 0xc17f91a1
+gpueb_a 0x32589a00
+vbmeta_a 0x99553402
+scp_a 0x8a2f8ea3
+boot_a 0x2e22d0e1
+preloader1 0xbc982c73
+lk_a 0x5095753e
+ccu_a 0x802a51fa
+vcp_a 0x8a2aa200
+apusys_a 0xb3687ebc
+dpm_a 0x10c57552
+sspm_a 0x2eea83f4
+tee_a 0xb0064474
+vbmeta_system_a 0x7a55270d
+logo_a 0xf8a19863
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x533b2e3a 0x5dfa17c1 0x9991ba9b 0x14852a71 0x3a5c2a39 0x259d0ae8 0xa6278d74 0x2327ed25 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8deff440 0x4f587313 0xe51c1a65 0x1bbc5e6b 0x3398ce27 0x9296389f 0x174d774d 0x268ff889 0xd2bd01d1 0x61e058bb 0xd6ccd8d5 0x935d202c 0x9a919f25 0x897e775e 0x7e02dd98 0xf1bb2f8b 0x7474109 0x29b810a4 0xa50c29a5 0xa6d89bdb 0xee24c26b 0x94e2ebd5 0xfe00df79 0xad84799e 0xd7aca7f9 0x1ac1521d 0x2eb63ff4 0x1fc357f8 0xa73b7442 0x2ae18653 0x5f28b8a3 0x3f3d785b 0xea8ca879 0xcce06df1 0x33bb6648 0xf66e2548 0x705198b3 0xa03b8211
-userdata 9 0xd26ebaa9 0x9b874fcd 0x1038558 0x68a3fb4f 0x23f798c9 0xd33cb666 0xf3a6cbcf 0x3a13193b 0xb40873eb
+super 62 0xd0b3587f 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0xaff411c1 0x14d228cd 0xc97cee40 0x744cb895 0xfd023f83 0x92ae7b0a 0x95741560 0x90ee5433 0xd422d88 0x2a0a4e4e 0x45d5756b 0x212f557b 0x94ed9783 0x10f117b4 0x720ab5f7 0x775bb3e 0xfe540b0c 0x67738188 0x2fa3018d 0x56566233 0x51f4f8fd 0x922fa045 0x91369b7 0xf2758506 0x7fbd964f 0x9a699750 0x2a2ba63c 0x64b85eef 0x2af30d50 0xfd9ce8cc 0x159350cf 0x512ec560 0x461c73a5 0xd76973a3 0xdd90c08 0x2f459c5 0x25fb33af 0xae3f15ef 0x68e703a1 0x2f653045 0x154bd67b 0x9d1995b5 0x502a3614 0xa69c3e9d 0xb20ae510 0x83e92290 0xd17cff1e 0x610604f4 0x6487ac4d 0x9d6a2fa1 0x1aafba97 0x84012d7a 0x9024bbb6 0x1a2fd126 0x8f8f53ff 0xdcee9282 0xfd0f1e1d
+userdata 8 0xdcde386a 0x50a91cf3 0x137e4477 0x3af83238 0x64b489e5 0xcede1b87 0x41043dcb 0x16c7e234
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 754.39 MiB | 818.26 MiB | +63.87 MiB | 127 -> 131 |
| `odm` | `main_a` | resized | 890.95 MiB | 885.24 MiB | -5.71 MiB | 1070 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.97 GiB | 2.91 GiB | -62.89 MiB | 1679 -> 1668 |
| `system` | `main_a` | resized | 782.78 MiB | 782.84 MiB | +60.0 KiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.88 MiB | 692.87 MiB | -4.0 KiB | 2377 -> 2377 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -1.53 MiB | 6042 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `product` | `persist.sys.hyper_transition_v` | added | - | `2` |
| `system` | `persist.hyper.barfollow_anim` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-01-01` | `2025-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-01-01` | `2025-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Jan 23 14:13:10 UTC 2025` | `Wed Mar 26 09:34:31 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1737641590` | `1742981671` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Jan 23 14:13:10 UTC 2025` | `Wed Mar 26 09:34:31 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1737641590` | `1742981671` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `product` | `ro.product.build.date` | `Thu Jan 23 22:10:58 CST 2025` | `Wed Mar 26 17:36:29 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1737641458` | `1742981789` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `system` | `ro.build.date` | `Thu Jan 23 22:10:43 CST 2025` | `Wed Mar 26 17:36:10 CST 2025` |
| `system` | `ro.build.date.utc` | `1737641443` | `1742981770` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.3.0.VNETRXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.101.0.VNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-421338-ndb6r-njbjf-m113k` | `pangu-build-component-system-547293-8b5hv-gvphl-hmc10` |
| `system` | `ro.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `system` | `ro.system.build.date` | `Thu Jan 23 22:10:43 CST 2025` | `Wed Mar 26 17:36:10 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1737641443` | `1742981770` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Jan 23 14:13:10 UTC 2025` | `Wed Mar 26 09:34:31 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1737641590` | `1742981671` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Jan 23 22:10:43 CST 2025` | `Wed Mar 26 17:36:10 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1737641443` | `1742981770` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Jan 23 14:13:10 UTC 2025` | `Wed Mar 26 09:34:31 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1737641590` | `1742981671` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Jan 23 14:13:10 UTC 2025` | `Wed Mar 26 09:34:31 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1737641590` | `1742981671` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.3.0.VNETRXM` | `OS2.0.101.0.VNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.3.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23994 -> 23995 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+2 / -2 / ~70)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.android.soundrecorder` | added (moved from `product`) | `6.1.43` | +13.77 MiB |
| apk | `com.miui.notes` | added (moved from `product`) | `1.2.6.5` | +64.99 MiB |
| apk | `com.android.soundrecorder` | removed (moved to `mi_ext`) | `6.1.2.3` | -14.88 MiB |
| apk | `com.miui.notes` | removed (moved to `mi_ext`) | `1.1.5.3` | -64.76 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20241029_00_RC01.phone_dynamic` -> `messages.android_20241120_00_RC07.phone_dynamic` | -1005.3 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.650247599` -> `1.0.release.696479765` | +534.7 KiB |
| apk | `com.google.android.dialer` | updated | `141.0.666893082` -> `157.0.718039222` | +3.71 MiB |
| apk | `com.mi.global.shop` | updated | `4.13.0` -> `4.15.2` | -2.86 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.8-gn` -> `14.17.0.10-gn` | -3 B |
| apk | `com.mi.globalminusscreen` | updated | `13.33.10` -> `13.33.14` | +201.1 KiB |
| apk | `com.miui.videoplayer` | updated | `2025022506(MiVideo-GROM)` -> `2025022507(MiVideo-GROM)` | +29.1 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202409140` -> `16.202503170` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.4.0` -> `16.6.0` | +56.3 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.0.2.0` -> `36.6.2.0` | -683.7 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.10` -> `13.2204.12` | +129.3 KiB |
| apk | `android.aosp.overlay.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.camera` | updated | `5.3.001120.2` -> `5.3.001190.1` | +16.5 KiB |
| apk | `com.android.deskclock` | updated | `16.24.0` -> `16.25.0` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | +53.8 KiB |
| apk | `com.android.providers.downloads.ui` | updated | `24.09.06.106` -> `25.01.20.104` | +80.8 KiB |
| apk | `com.android.thememanager` | updated | `2.7.3.39-global` -> `2.7.3.54-global` | +933.4 KiB |
| apk | `com.android.updater` | updated | `8.8.4` -> `8.8.8` | +137.6 KiB |
| apk | `com.facebook.appmanager` | updated | `113.0.31` -> `115.0.13` | -24.1 KiB |
| apk | `com.facebook.services` | updated | `113.0.31` -> `115.0.13` | +36.0 KiB |
| apk | `com.facebook.system` | updated | `113.0.31` -> `115.0.13` | 0 B |
| apk | `com.google.android.apps.photos` | updated | `6.96.0.664905419` -> `7.11.0.705590205` | +7.07 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240018` -> `V1-240037` | +120.4 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.26` -> `3.1.0.35` | +305.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.20.0` -> `1.0.21.0` | 0 B |
| apk | `com.microsoft.appmanager` | updated | `1.24064.31.0` -> `1.24112.176.0` | +1.72 MiB |
| apk | `com.microsoft.deviceintegrationservice` | updated | `2.24064.7.25.0` -> `2.24064.7.45.0` | +9.1 KiB |
| apk | `com.milink.service` | updated | `16.1.3.0.2501081010` -> `16.1.4.0.2502081200` | +53.8 KiB |
| apk | `com.miui.accessibility` | updated | `V0.4.0.GL` -> `V0.4.6.GL` | +328.5 KiB |
| apk | `com.miui.aod` | updated | `DEV-2220.3.0.1-01031708` -> `RELEASE-2226.0.0.0-03141620` | +953.2 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.1.2` -> `16.0.2.8` | +399.3 KiB |
| apk | `com.miui.cit` | updated | `0.8.9` -> `1.0.0` | -171.0 KiB |
| apk | `com.miui.cleaner` | updated | `808.1.241108.release` -> `811.1.250220.release` | +52.9 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.4.15` -> `1.12.0.4.59` | +1.09 MiB |
| apk | `com.miui.core` | updated | `1.20.2.5-3` -> `1.20.2.5-4` | 0 B |
| apk | `com.miui.gallery` | updated | `3.8.0.10-global` -> `3.8.0.13-global` | +2.75 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10629-01212034` -> `RELEASE-5.39.35.10824-03172144` | +680.6 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.3.6-ALPHA-01211513` -> `4.4.4-ALPHA-03171014` | +2.81 MiB |
| apk | `com.miui.notification` | updated | `1.1.6.70` -> `1.1.6.77` | +56.0 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.2.128-12042055` -> `RELEASE-1.5.2.20-02131755` | +1.64 MiB |
| apk | `com.miui.securityadd` | updated | `9.11.82-241112.1.1` -> `9.11.91-250312.1.1` | +93.0 KiB |
| apk | `com.miui.securitycenter` | updated | `10.4.1-241206.1.1` -> `10.7.0-250314.1.1` | +905.4 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.1-2-241231` -> `2.2.5-2-250225` | +180.3 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | -6 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.touchassistant` | updated | `15.2.0.4.0` -> `15.2.2.0.0` | -184.0 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.4.5` -> `G-16.0.5.0` | +16.0 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.02` -> `R-24.11.05.06` | +185.4 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.6` -> `2.1.1` | +693.6 KiB |
| apk | `com.xiaomi.discover` | updated | `24.09.04.810` -> `24.12.13.816` | -6.27 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.96.147.4872-phone` -> `14.234.37.1480-phone` | +130.5 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `24.07.03-R` -> `25.02.18-R` | +5.04 MiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.89.0` -> `16.0.3.44.0` | +220.5 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone` | updated | `15` -> `15` | +20.0 KiB |
| apk | `com.android.providers.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | -212.3 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | -20.9 KiB |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | -108.3 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +96.5 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+1 / -1 / 0 DT_NEEDED changed, 14 symbol ABI changed, 93 rebuilt)</summary>

- Added `odm/lib64/libminikin.xiaomi.so` (aarch64)
- Removed `vendor/lib64/libminikin.xiaomi.so` (aarch64)
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -exports (38): `_ZN16MiWatermarkUtils13getDinaHeightEi`, `_ZN16MiWatermarkUtils13getRossHeightEi`, `_ZN16MiWatermarkUtils14createSkBitmapEPhS0_jii`, `_ZN16MiWatermarkUtils16getLeicaLogoSizeEbi`, `_ZN20MiWatermarkAttribute18initStandardParamsERN8nlohmann16json_abi_v3_11_210basic_jsonINSt3__13mapENS3_6vectorENS3_12basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEblmdS9_NS1_14adl_serializerENS5_IhNS9_IhEEEEEENS3_10shared_ptrI10MiMetadataEENSH_I8SkBitmapEE`, `_ZN20MiWatermarkAttribute21updateWatermarkRegionEPN7mialgo213MiImageBufferEiiii`, `_ZN20MiWatermarkAttribute29updateStandardWatermarkRegionEPN7mialgo213MiImageBufferE`, `_ZN20MiWatermarkAttributeC1EiiNSt3__110shared_ptrI10MiMetadataEES3_NS1_I8SkBitmapEEb` (+30 more in diff JSON); +imports (11): `_ZN7mialgo211PluginUtils13getDinaHeightEi`, `_ZN7mialgo211PluginUtils13getFilmHeightEbi`, `_ZN7mialgo211PluginUtils13getRossHeightEi`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_out_of_rangeEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5eraseEmm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev` (+3 more in diff JSON); +exports (79): `_ZGVZN10SkiaDrawer11getInstanceEbE8instance`, `_ZN10SkiaDrawer10drawStringER8SkCanvasRNSt3__112basic_stringIDsNS2_11char_traitsIDsEENS2_9allocatorIDsEEEEiiiijfibbbbb`, `_ZN10SkiaDrawer11getFontDataEi`, `_ZN10SkiaDrawer12drawTriangleER8SkCanvasiiii`, `_ZN10SkiaDrawer13drawLeicaLogoER8SkCanvasPKcfiib`, `_ZN10SkiaDrawer13drawRectangleER8SkCanvasiiiiiii`, `_ZN10SkiaDrawer13getTimeBitmapENSt3__112basic_stringIDsNS0_11char_traitsIDsEENS0_9allocatorIDsEEEEi`, `_ZN10SkiaDrawer14drawBackgroundER8SkCanvas5sk_spI7SkImageEii` (+71 more in diff JSON); -imports (1): `property_get`
- Symbols changed `system_ext/bin/mtk_plpath_utils`: +imports (10): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__18ios_base4initEPv`, `_ZNSt3__19basic_iosIcNS_11char_traitsIcEEED2Ev`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+2 more in diff JSON)
- Symbols changed `system/system/lib/libbinder.so`: -exports (2): `_ZN7android6Parcel20closeFileDescriptorsEv`, `_ZN7android8BpBinder6createEi`; +exports (2): `_ZN7android6Parcel20closeFileDescriptorsEj`, `_ZN7android8BpBinder6createEiPNSt3__18functionIFvvEEE`
- Symbols changed `system/system/lib64/libbinder.so`: -exports (2): `_ZN7android6Parcel20closeFileDescriptorsEv`, `_ZN7android8BpBinder6createEi`; +exports (2): `_ZN7android6Parcel20closeFileDescriptorsEm`, `_ZN7android8BpBinder6createEiPNSt3__18functionIFvvEEE`
- Symbols changed `vendor/lib64/libmicamera_adapter.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_`, `atof`; +exports (1): `_ZN7adapter20AdapterDeviceSession14getMemPressureENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`
- Symbols changed `system/system/bin/dmctl`: +imports (2): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `memchr`
- Symbols changed `system_ext/lib64/libcameraopt.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `strrchr`
- Symbols changed `system/system/bin/otapreopt_chroot`: +imports (1): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`
- Symbols changed `vendor/lib64/libcom.xiaomi.pluginutils.so`: +exports (3): `_ZN7mialgo211PluginUtils13getDinaHeightEi`, `_ZN7mialgo211PluginUtils13getFilmHeightEbi`, `_ZN7mialgo211PluginUtils13getRossHeightEi`
- Symbols changed `odm/lib64/libmt_mitee.so`: -imports (1): `_ZN7android7String85setToERKS0_`
- Symbols changed `system/system/lib64/lib_cust_mount_helper.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libfs_mgr.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libfs_mgr_binder.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libsnapshot.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 0 | 15 | 112 | 0 |
| `odm` | 100 | 4 | 43 | 1023 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 1 | 12 | 155 | 1512 | 93 |
| `system` | 0 | 0 | 570 | 3441 | 531 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 299 | 2078 | 261 |
| `vendor` | 0 | 1 | 70 | 5971 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
