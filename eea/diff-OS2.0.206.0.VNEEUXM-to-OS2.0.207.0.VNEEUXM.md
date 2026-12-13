# Firmware Diff: `OS2.0.206.0.VNEEUXM` -> `OS2.0.207.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| Build Date | 2025-09-03 | 2025-10-10 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-08-01 | 2025-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 6 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~74 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +6 / -0 / ~1015 (14906 unchanged, 851 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Wed Sep  3 13:11:50 UTC 2025
-ro.bootimage.build.date.utc=1756905110
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Fri Oct 10 06:56:46 UTC 2025
+ro.bootimage.build.date.utc=1760079406
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.206.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.207.0.VNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `b89d28742f5b` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `70384d44ed90` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `016287a83334` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b2d41b633e9b` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `ce14c88cae0e` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `701f41a80975` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `89b907d63190` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `0dfd8f0d97c2` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `48057d6bd295` | - |
| `images/crclist.txt` | changed | 578 B | 576 B | -2 B | `fa67114b84d2` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `00a92d3a9f5c` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `134012904288` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `605d4e7e3a5e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `e8cccf6a48a4` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `da989d9fecf3` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `bf183a14eb00` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `28d2a9ee0465` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `ab3c93867bd4` | `54beb40f6_202509031316` -> `54beb40f6_202510100701` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `45eb1a3385a9` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `63b56cc54630` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `1353b37e5565` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | +1.8 KiB | `1819c22dd20a` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `6578bed92ef3` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2f28c38ee3a0` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `98932681b5ce` | `20250903-131636` -> `20251010-070133` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `11169acd5771` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `2791a2605c7d` | - |
| `images/sparsecrclist.txt` | changed | 810 B | 812 B | +2 B | `17aaf2a265e6` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `98ba35263a32` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `85b2bc67e262` | - |
| `images/super.img` | changed | 7.80 GiB | 7.80 GiB | +4.89 MiB | `22a2a686e309` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2f81fe803c11` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `0550e923711a` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `89f650508cdf` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `344be8c2219f` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e6ecdc3e5a8f` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `8d59b5438ad7` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `291f29d5cdbd` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `201837941864` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x84b49b9a
-init_boot_a 0xcfcff87e
-mcupm_a 0x9336f3c4
-mcf_ota_a 0xc890973d
-gz_a 0x46527ad7
-spmfw_a 0x96899760
-mvpu_algo_a 0x22a892d6
-pi_img_a 0x6c32f66f
-connsys_bt_a 0xc6efd4fd
-connsys_gnss_a 0x8730b1b4
-vbmeta_vendor_a 0x9e481468
-connsys_wifi_a 0xd8874b5b
-preloader2 0x7453346
-dtbo_a 0xb7fa5c87
-gpueb_a 0x35881fc0
-vbmeta_a 0x1e25c7cd
-scp_a 0xea535b71
-boot_a 0x82760114
-preloader1 0x7453346
-lk_a 0xa7eed5f
-ccu_a 0xa2ec7e80
-vcp_a 0x356bef4d
-apusys_a 0x615ee121
-dpm_a 0x40574643
-sspm_a 0x3add0123
-tee_a 0xeb4b0811
-vbmeta_system_a 0x64173f01
-logo_a 0x9d48351b
+vendor_boot_a 0xb3d6c071
+init_boot_a 0x7f4b797b
+mcupm_a 0xb2efe1a2
+mcf_ota_a 0x3bb220b8
+gz_a 0xe6d2f121
+spmfw_a 0x66bb0924
+mvpu_algo_a 0x769f2e91
+pi_img_a 0x858528e1
+connsys_bt_a 0x665be892
+connsys_gnss_a 0xd1128e97
+vbmeta_vendor_a 0x211a10b5
+connsys_wifi_a 0x348fea6c
+preloader2 0x18ea970d
+dtbo_a 0x331d62f9
+gpueb_a 0x623801
+vbmeta_a 0x3918cb6a
+scp_a 0xdb734d9b
+boot_a 0xb3fc32a5
+preloader1 0x18ea970d
+lk_a 0xcf5bf84
+ccu_a 0x7dcd026e
+vcp_a 0x6ce21401
+apusys_a 0x4842558
+dpm_a 0xf8de8329
+sspm_a 0x8264ff1e
+tee_a 0x544c8e38
+vbmeta_system_a 0x2c44a8bd
+logo_a 0xc5e2fe3
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0xdc1fae69 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xbf33a27c 0x9496fe02 0x9a0d6b7a 0x1dbc6f74 0x55f81814 0x1c198746 0xc03e1861 0xa7ade45b 0x34809349 0x45619854 0x31b24374 0x173dc885 0x57ae47d7 0x170aa039 0x40de05bc 0xf1d690c2 0x6cdf938e 0xa60fc3da 0x47262754 0x8be2bd15 0xeeb587f5 0x3f53a4a9 0xf38e1479 0x58fece06 0x53e60be3 0x28df0564 0x1fc5ed7d 0xd493ef85 0x4d992d0 0x1c5f44fd 0xb32dbf4 0x21dc3c0b 0xcd3a9196 0xb0e07e7 0x7d4cd3cf 0x80366f27 0x6cc7721 0xdc91a8a1 0xfe265c8 0x9f99a9aa 0x1228b59f 0x25d3bf4e 0x25a8fc43 0x330ffe13 0xbfaab617 0x979249e4 0x9b2d995d 0xaeaca61 0xa5bfbb00 0x7ea85eb6 0x21d2a8f4 0x4a762cf6 0x30eb20ee 0x47fe5e16 0xdafbbe6d 0x21bddcc7 0x18a07dc4
-userdata 8 0xb97ed324 0xc0845a57 0x4d1ea5b0 0x873751eb 0x6ec55dee 0xceb28691 0x3d10fcf2 0x39a73d46
+super 63 0x2763813d 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0xe3f873c7 0xe54a7334 0x866d1a4e 0x1585779c 0xdf06fa1c 0x947a7c61 0x4eb0063c 0x47929810 0xbafab4b4 0x6ee523bf 0xf875dfec 0xb04b46f6 0x8c073b9 0x8f4019e2 0xf4c212c4 0x5cdbd79e 0x97a1583a 0xfed13ea 0x89bc9b15 0xd425ae49 0xe017f08 0x309972b2 0x8676c5f7 0x45009531 0xf8f39c10 0xeb059426 0x70bf57b1 0x6438f107 0x418e08be 0x581b5c4c 0xd08a5ecc 0x3a84f12c 0x2a070563 0xcea26efa 0xae077b5b 0xd79b36ee 0x2577922e 0x44df8e97 0x1b3f8209 0x7d7a3432 0xdd8c4bbf 0xccdc8199 0xed8087da 0xf7db44ef 0xe4e82e5e 0xafd44014 0x930a0646 0x9215075a 0x3aa46f44 0xb82ceb5b 0x8e4ded4d 0xcdad8eb1 0x3bab71a5 0xe4fdbc0 0x7de8de57 0x1c8b3432 0xdeef3622
+userdata 8 0xa6299c6f 0xc0845a57 0x4d1ea5b0 0x873751eb 0x6ec55dee 0xceb28691 0x3d10fcf2 0x39a73d46
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 825.29 MiB | 824.53 MiB | -772.0 KiB | 273 -> 273 |
| `odm` | `main_a` | resized | 887.48 MiB | 887.49 MiB | +4.0 KiB | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.08 GiB | 3.09 GiB | +4.42 MiB | 1679 -> 1679 |
| `system` | `main_a` | resized | 782.16 MiB | 782.15 MiB | -8.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 701.70 MiB | 702.95 MiB | +1.25 MiB | 2415 -> 2421 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.16 MiB | 17.15 MiB | -4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `14` | `15` |
| `product` | `debug.extractor.ignore_version` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-08-01` | `2025-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-08-01` | `2025-10-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Sep  3 13:11:50 UTC 2025` | `Fri Oct 10 06:56:46 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1756905110` | `1760079406` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Sep  3 13:11:50 UTC 2025` | `Fri Oct 10 06:56:46 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1756905110` | `1760079406` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Wed Sep  3 21:18:57 CST 2025` | `Fri Oct 10 14:58:19 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1756905537` | `1760079499` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `system` | `ro.build.date` | `Wed Sep  3 21:18:41 CST 2025` | `Fri Oct 10 14:58:07 CST 2025` |
| `system` | `ro.build.date.utc` | `1756905521` | `1760079487` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.207.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-524659-9lkg7-tqszh-lcb7k` | `pangu-build-component-system-301726-gz96r-lc2bz-5wtxm` |
| `system` | `ro.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Wed Sep  3 21:18:41 CST 2025` | `Fri Oct 10 14:58:07 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1756905521` | `1760079487` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Sep  3 13:11:50 UTC 2025` | `Fri Oct 10 06:56:46 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1756905110` | `1760079406` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Sep  3 21:18:41 CST 2025` | `Fri Oct 10 14:58:07 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1756905521` | `1760079487` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Sep  3 13:11:50 UTC 2025` | `Fri Oct 10 06:56:46 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1756905110` | `1760079406` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Sep  3 13:11:50 UTC 2025` | `Fri Oct 10 06:56:46 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1756905110` | `1760079406` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.206.0.VNEEUXM` | `OS2.0.207.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~76)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | +4.0 KiB |
| apk | `com.dti.telefonica` | updated | `22.1.47-509` -> `22.3.32-716` | +348.9 KiB |
| apk | `com.mi.appfinder` | updated | `1.1.0` -> `1.1.1` | +60.0 KiB |
| apk | `com.mi.global.bbs` | updated | `5.4.19` -> `5.4.23` | +384.3 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.1-gn` -> `14.39.0.3-gn` | +256.0 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.38` -> `13.33.42` | +52.0 KiB |
| apk | `com.miui.euicc` | updated | `3.1.6` -> `3.2.2.1` | -671.3 KiB |
| apk | `com.miui.huanji` | updated | `4.5.1.6` -> `4.5.2.4` | +188.2 KiB |
| apk | `com.miui.thirdappassistant` | updated | `5.5-global` -> `5.5-global` | +64.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.0` -> `16.14.1` | -503.9 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.14` -> `3.6.7.18` | +116.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.59` -> `2.4.60` | +44.0 KiB |
| apk | `com.xiaomi.mipicks` | updated | `38.6.2.0` -> `39.6.6.1` | +232.7 KiB |
| apk | `com.xiaomi.payment` | updated | `1.14.0-global` -> `1.14.0-global` | +24.0 KiB |
| apk | `com.android.angle` | updated | `100` -> `100` | +104.0 KiB |
| apk | `com.android.camera` | updated | `6.1.000540.0` -> `6.1.000590.1` | +495.7 KiB |
| apk | `com.android.deskclock` | updated | `16.52.0` -> `16.53.0` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | +472.1 KiB |
| apk | `com.android.soundrecorder` | updated | `6.2.22` -> `6.2.22` | +48.0 KiB |
| apk | `com.android.thememanager` | updated | `2.7.8.31-global` -> `2.7.8.31-global` | +152.0 KiB |
| apk | `com.android.updater` | updated | `8.9.4` -> `8.9.5` | +32.0 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240309` -> `V1-240314` | -203.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.23.0` -> `1.0.23.0` | +24.0 KiB |
| apk | `com.milink.service` | updated | `16.1.6.9.2508221852` -> `16.1.6.9.2508221852` | +136.0 KiB |
| apk | `com.miui.accessibility` | updated | `V0.6.3.GL` -> `V0.6.6.GL` | +1 B |
| apk | `com.miui.android.fashiongallery` | updated | `3.23.2` -> `3.23.4` | -530.6 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2246.1.0.0-08271547` -> `RELEASE-2247.0.0.0-09031049` | +96.0 KiB |
| apk | `com.miui.backup` | updated | `6.5.6.1-OS2` -> `6.5.6.2-OS2` | 0 B |
| apk | `com.miui.bugreport` | updated | `16.0.5.3` -> `16.0.5.3` | +24.0 KiB |
| apk | `com.miui.calculator` | updated | `15.4.3` -> `15.4.3` | +16.0 KiB |
| apk | `com.miui.cit` | updated | `1.3.1` -> `1.3.1` | +8.0 KiB |
| apk | `com.miui.cleaner` | updated | `818.1.250704.release` -> `818.1.250704.release` | +296.0 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.27.7` -> `1.12.1.6.28.2` | 0 B |
| apk | `com.miui.core` | updated | `1.20.2.5-7` -> `1.20.2.5-7` | +24.0 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.27.1.0-global` -> `2.0.27.1.0-global` | +488.0 KiB |
| apk | `com.miui.gallery` | updated | `4.2.2.8-global` -> `4.2.3.1-global` | +1.76 MiB |
| apk | `com.miui.global.packageinstaller` | updated | `3.4.2` -> `3.5.6` | +5.97 MiB |
| apk | `com.miui.guardprovider` | updated | `2.1.1-20250604.1` -> `2.1.1-20250604.1` | +24.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11647-08251620` -> `RELEASE-5.39.40.11735-10030227` | +100.2 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.10.0.8.1-global` -> `1.10.0.8.1-global` | +360.0 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2102250802(MediaViewer-Global-ROM)` -> `v2102250902(MediaViewer-Global-ROM)` | +134.3 KiB |
| apk | `com.miui.miservice` | updated | `15.0.0.7.gb` -> `15.0.0.7.gb` | +24.0 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `3.7.12.global` -> `3.7.12.global` | +40.0 KiB |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250821` -> `15-3.0-2-20250821` | +32.0 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.7.0-ALPHA-08061305` -> `4.7.1-ALPHA-09241622` | +103.3 KiB |
| apk | `com.miui.msa.global` | updated | `2024.01.02.00-release` -> `2024.01.02.00-release` | +40.0 KiB |
| apk | `com.miui.notes` | updated | `1.3.1.3` -> `1.3.1.3` | +120.0 KiB |
| apk | `com.miui.notification` | updated | `1.1.6.99` -> `1.1.8.18` | +16.1 KiB |
| apk | `com.miui.player` | updated | `9.24.01.082915i` -> `9.24.05.091817i` | +492.0 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.35-08101614` -> `RELEASE-1.5.2.39-09151700` | +31.9 KiB |
| apk | `com.miui.securitycenter` | updated | `11.0.8-250815.1.1` -> `11.1.0-250911.1.1` | -80.3 KiB |
| apk | `com.miui.securitycore` | updated | `2.3.9-2-250729` -> `2.4.1-2-250826` | +37.9 KiB |
| apk | `com.miui.videoplayer` | updated | `2025060103(MiVideo-GROM)` -> `2025060103(MiVideo-GROM)` | +352.0 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.6.0` -> `G-16.0.6.0` | +16.0 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.6.1.60` -> `5.6.1.60` | +96.0 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025072810` -> `2.3.2-2025072810` | +280.0 KiB |
| apk | `com.xiaomi.cameratools` | updated | `25.02.18.14.0` -> `25.02.18.14.0` | +280.0 KiB |
| apk | `com.xiaomi.discover` | updated | `25.03.28.832` -> `25.03.28.832` | +64.0 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.2.146.10` -> `4.2.146.10` | +24.0 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.37` -> `global-16.00.37` | +40.0 KiB |
| apk | `com.xiaomi.misettings` | updated | `15.00.0821.01-phone` -> `15.00.0821.02-phone` | +20.2 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.15` -> `13.2204.15` | +56.0 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.08.01-R` -> `25.08.01-R` | +16.0 KiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241025` -> `1.2.241025` | +32.0 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.4.97.0` -> `16.0.5.18.0` | +24.9 KiB |
| apk | `com.android.managedprovisioning` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.printspooler` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | 0 B |
| apk | `com.mediatek.ims` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+4 / -0 / 0 DT_NEEDED changed, 7 symbol ABI changed, 24 rebuilt)</summary>

- Added `system_ext/lib/extractors/libglmidiextractor.so` (arm)
- Added `system_ext/lib/extractors/libglmp4extractor.so` (arm)
- Added `system_ext/lib64/extractors/libglmidiextractor.so` (aarch64)
- Added `system_ext/lib64/extractors/libglmp4extractor.so` (aarch64)
- Symbols changed `system/system/lib/libmediautils.so`: -exports (1): `_ZN7android2spINS_14IAppOpsServiceEED2Ev`; +imports (3): `_ZN7android10permission17PermissionChecker44checkPermissionForDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android13AppOpsManager14startOpNoThrowEiiRKNS_8String16EbRKNSt3__18optionalIS1_EES3_`, `_ZN7android13AppOpsManager8finishOpEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`; +exports (1): `_ZN7android18isRecordOpRequiredE14audio_source_t`; -imports (1): `_ZN7android13AppOpsManager18permissionToOpCodeERKNS_8String16E`
- Symbols changed `system/system/lib64/libmediautils.so`: +imports (3): `_ZN7android10permission17PermissionChecker44checkPermissionForDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android13AppOpsManager14startOpNoThrowEiiRKNS_8String16EbRKNSt3__18optionalIS1_EES3_`, `_ZN7android13AppOpsManager8finishOpEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`; +exports (1): `_ZN7android18isRecordOpRequiredE14audio_source_t`; -imports (1): `_ZN7android13AppOpsManager18permissionToOpCodeERKNS_8String16E`
- Symbols changed `system/system/bin/audioserver`: +imports (1): `_ZN7android18isRecordOpRequiredE14audio_source_t`
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: +exports (2): `_ZTVN7android17compositionengine4impl7planner16OutputLayerStateIbLNS2_15LayerStateFieldE4194304EEE`, `_ZTVNSt3__110__function6__funcIN7android17compositionengine4impl7planner10LayerState16mIsBlursDisabledMUlT_E_ENS_9allocatorIS9_EEFbPKNS3_11OutputLayerEEEE`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: +exports (2): `_ZTVN7android17compositionengine4impl7planner16OutputLayerStateIbLNS2_15LayerStateFieldE4194304EEE`, `_ZTVNSt3__110__function6__funcIN7android17compositionengine4impl7planner10LayerState16mIsBlursDisabledMUlT_E_ENS_9allocatorIS9_EEFbPKNS3_11OutputLayerEEEE`
- Symbols changed `system/system/lib/android_location_flags_c_lib.so`: +exports (1): `android_location_flags_update_is_in_emergency_before_on_register`
- Symbols changed `system/system/lib64/android_location_flags_c_lib.so`: +exports (1): `android_location_flags_update_is_in_emergency_before_on_register`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 14 | 259 | 0 |
| `odm` | 0 | 0 | 20 | 1155 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 133 | 1546 | 79 |
| `system` | 0 | 0 | 558 | 3454 | 532 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 6 | 0 | 257 | 2158 | 240 |
| `vendor` | 0 | 0 | 25 | 6016 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
