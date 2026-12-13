# Firmware Diff: `OS2.0.206.0.VNETWXM` -> `OS2.0.207.0.VNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| Build Date | 2025-11-17 | 2025-12-18 |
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
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~921 (14838 unchanged, 826 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Mon Nov 17 06:41:24 UTC 2025
-ro.bootimage.build.date.utc=1763361684
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys
+ro.bootimage.build.date=Thu Dec 18 08:56:34 UTC 2025
+ro.bootimage.build.date.utc=1766048194
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.206.0.VNETWXM
+ro.bootimage.build.version.incremental=OS2.0.207.0.VNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `6062d1e2c627` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `d881e1789bf2` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `ca0e25f80944` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `694a25eb6695` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `0d84605d79ed` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `d1669e4288f7` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `ab4ab9e3647f` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `35f2075f5480` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `5c5cf06c1f71` | - |
| `images/crclist.txt` | changed | 581 B | 581 B | 0 B | `d02e9b001677` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `dca2576ad323` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `91709957fe81` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `497c48a469b3` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `3a6d9fd8c82d` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `c1d5fca353c2` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `52bab5ca521f` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `036643fe43b9` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `b956c050ada8` | `54beb40f6_202511170646` -> `54beb40f6_202512180902` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `103a9a5bc232` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `aec38db60003` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `a8a31ae6554c` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.30 MiB | +9.1 KiB | `94d37f8614b3` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `48f6f3a94e5b` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a72a84560a72` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `72d44ae785c6` | `20251117-064605` -> `20251218-090232` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -3 B | `7cbfe5e551fd` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `09cf12dfc044` | - |
| `images/sparsecrclist.txt` | changed | 754 B | 753 B | -1 B | `a660e6bc06d7` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ea7839058aca` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `0bb910faf002` | - |
| `images/super.img` | changed | 7.49 GiB | 7.49 GiB | +1.00 MiB | `6928e732a097` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `ee44b1285ec2` | - |
| `images/userdata.img` | changed | 515.34 MiB | 515.34 MiB | 0 B | `5105ec30b85f` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `fcc21de17f75` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f1864127d896` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e97f55ef38cc` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `46e87fd65f64` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `9f35220f2bbf` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `8d8b7dba209d` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xaff30dc1
-init_boot_a 0x62b62fe0
-mcupm_a 0xcb1a4fcf
-mcf_ota_a 0xe0ac1829
-gz_a 0xf4bc2437
-spmfw_a 0xebe8a816
-mvpu_algo_a 0xb1181f48
-pi_img_a 0xcd472d09
-connsys_bt_a 0x8d18efa4
-connsys_gnss_a 0x151e58a1
-vbmeta_vendor_a 0x4664afe1
-connsys_wifi_a 0x908285f4
-preloader2 0xe520fa7a
-dtbo_a 0x55d7e1ef
-gpueb_a 0x23ebb86c
-vbmeta_a 0xcdfdae6b
-scp_a 0x3b1a5d6e
-boot_a 0x18aafd89
-preloader1 0xe520fa7a
-lk_a 0x2d84d1b7
-ccu_a 0x312f101f
-vcp_a 0x3c768a76
-apusys_a 0x633eb039
-dpm_a 0x7e0cdc26
-sspm_a 0x26189d93
-tee_a 0x6f678bd6
-vbmeta_system_a 0xbb21314a
-logo_a 0x7a9193f0
+vendor_boot_a 0xdebbe155
+init_boot_a 0x44042cd3
+mcupm_a 0x230c1197
+mcf_ota_a 0xfd1ca460
+gz_a 0x971fd8e4
+spmfw_a 0x8d78a8a4
+mvpu_algo_a 0x96385fae
+pi_img_a 0xdcdecd5d
+connsys_bt_a 0x60113917
+connsys_gnss_a 0xf7e56c89
+vbmeta_vendor_a 0x5d860d37
+connsys_wifi_a 0x59d35924
+preloader2 0xcdf7c056
+dtbo_a 0xb2a1aa7c
+gpueb_a 0x534d5d2e
+vbmeta_a 0x59d91b1a
+scp_a 0x1c251f06
+boot_a 0x4cf759fb
+preloader1 0xcdf7c056
+lk_a 0x7c5f870a
+ccu_a 0x20da6cd3
+vcp_a 0x44018305
+apusys_a 0x59bf89ec
+dpm_a 0x91304802
+sspm_a 0x62b5c1fe
+tee_a 0xd05357ad
+vbmeta_system_a 0xeedf046c
+logo_a 0xce31b389
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0x9f7d18da 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x2d5cad5 0x3676abf3 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x2dd99c5f 0x71a66a3e 0x92db2574 0xdc6e649d 0x7687b7b2 0xb04e4049 0xe1ddff20 0x46a61cfe 0x1112efd5 0xc6d83415 0x9ed40b1f 0xc18ea3e5 0xf118e5d9 0xba9d79d0 0xb72a8276 0x1d534f82 0x165d25c4 0x86317e3d 0x90f0cad5 0xd115dde0 0xec302940 0x11aae58 0x67ba80f7 0x79e66377 0x9dfbf74 0x450ba4f 0xe8fa5a4 0xe40f6a98 0x2148d765 0xd6a4401c 0x3f4cedc4 0x1fd5c8e0 0x1b86fa
-userdata 5 0xf284bcff 0x79295f72 0x8947d692 0x9d42b162 0x990a046f
+super 61 0x6b5c87e6 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x699ce918 0x6add8c63 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x91f985c1 0x50656bcc 0x17ca433 0x1b8e3a32 0xd0270f38 0x4152ef09 0x6e6d9950 0x9f58fbc3 0x3e28432c 0x3651b47f 0x1efe103e 0x3004cca6 0xdcf0a5f2 0xc51361 0x6e0c8ef 0x99967f4a 0x9ac1c6d5 0xb05072c5 0xe92a8af4 0x39be77da 0xb4f4340d 0xb33a0d92 0xf59d650 0x74779dc2 0x9f7e4d87 0x67244d41 0x7ea8c39d 0xf396ef9 0x5e79baeb 0x5015db17 0x492016b9 0xc203e57 0xb0e5d86
+userdata 5 0xa935a5e8 0x79295f72 0x8947d692 0x9d42b162 0x990a046f
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 611.18 MiB | 611.18 MiB | 0 B | 126 -> 126 |
| `odm` | `main_a` | unchanged | 887.49 MiB | 887.49 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 2.99 GiB | 2.99 GiB | 0 B | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.14 MiB | 783.14 MiB | +1016.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 697.09 MiB | 697.09 MiB | 0 B | 2408 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.205.0.VNETWXM` | `OS2.0.206.0.VNETWXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `system` | `ro.build.version.security_patch` | changed | `2025-11-01` | `2025-12-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-11-01` | `2025-12-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Nov 17 06:41:24 UTC 2025` | `Thu Dec 18 08:56:34 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1763361684` | `1766048194` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Nov 17 06:41:24 UTC 2025` | `Thu Dec 18 08:56:34 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1763361684` | `1766048194` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `product` | `ro.product.build.date` | `Mon Nov 17 14:44:05 CST 2025` | `Thu Dec 18 16:56:36 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1763361845` | `1766048196` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `system` | `ro.build.date` | `Mon Nov 17 14:43:46 CST 2025` | `Thu Dec 18 16:56:17 CST 2025` |
| `system` | `ro.build.date.utc` | `1763361826` | `1766048177` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNETWXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.207.0.VNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-353469-r4hds-m6pg1-lzq2l` | `pangu-build-component-system-908310-q9fs8-4v0g4-mdf5g` |
| `system` | `ro.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `system` | `ro.system.build.date` | `Mon Nov 17 14:43:46 CST 2025` | `Thu Dec 18 16:56:17 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1763361826` | `1766048177` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Nov 17 06:41:24 UTC 2025` | `Thu Dec 18 08:56:34 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1763361684` | `1766048194` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Nov 17 14:43:46 CST 2025` | `Thu Dec 18 16:56:17 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1763361826` | `1766048177` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Nov 17 06:41:24 UTC 2025` | `Thu Dec 18 08:56:34 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1763361684` | `1766048194` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Nov 17 06:41:24 UTC 2025` | `Thu Dec 18 08:56:34 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1763361684` | `1766048194` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.206.0.VNETWXM` | `OS2.0.207.0.VNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNETWXM:user/release-keys` |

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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 7 symbol ABI changed, 19 rebuilt)</summary>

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
| `mi_ext` | 0 | 0 | 1 | 125 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 71 | 1600 | 66 |
| `system` | 0 | 0 | 550 | 3462 | 526 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 252 | 2156 | 234 |
| `vendor` | 0 | 0 | 20 | 6021 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
