# Firmware Diff: `OS2.0.2.0.VNETWXM` -> `OS2.0.101.0.VNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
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
| APKs added / removed / updated | +2 / -2 / ~65 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +105 / -17 / ~1157 (14446 unchanged, 885 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Jan 23 14:15:58 UTC 2025
-ro.bootimage.build.date.utc=1737641758
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys
+ro.bootimage.build.date=Wed Mar 26 09:31:56 UTC 2025
+ro.bootimage.build.date.utc=1742981516
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.2.0.VNETWXM
+ro.bootimage.build.version.incremental=OS2.0.101.0.VNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `a879378bfe10` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `4e43765f5cf3` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `e0ce1b141371` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `5c32eb46da58` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `771b202f7a71` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `b99297ea91ef` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `9f6bb9d5b878` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `219288e69e73` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `427e5d2a0383` | - |
| `images/crclist.txt` | changed | 580 B | 578 B | -2 B | `bd1f1ba91599` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `8eb3b27dfd0a` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `7ce8533e1010` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `b5ebfa763d59` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `4abaa4304ccf` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `41be46095dea` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `dcd692e1ea75` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `47991d949b33` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `b8ce4999649a` | `b2e4d41_202501231420` -> `b2e4d4181_202503260936` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `e5a66d4a98d3` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `428475d796e0` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `82ec8d8f30ff` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | +1.7 KiB | `d0d9708f74cb` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `fca38564c1ec` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `9e9dcfd3a117` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `d49ede227211` | `20250123-142037` -> `20250326-093648` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `beb88b9d31bc` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `4093a43e3fc7` | - |
| `images/sparsecrclist.txt` | changed | 755 B | 751 B | -4 B | `faa635dce02e` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `8ebbbd435792` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `a4636c4e068c` | - |
| `images/super.img` | changed | 7.43 GiB | 7.42 GiB | -8.24 MiB | `912ad4a89ee9` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `79ccbb4712b9` | - |
| `images/userdata.img` | changed | 717.93 MiB | 717.93 MiB | 0 B | `b8a8459943d3` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `9f71828afa6e` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `917dfe229c7c` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `ba3815733074` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `2d4b12418210` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `a531dfed05e0` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `3265b01cb70c` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x93e901f7
-init_boot_a 0xf4d735df
-mcupm_a 0x8fa32fe4
-mcf_ota_a 0x737f7d4d
-gz_a 0x6b09cfc1
-spmfw_a 0xeca9a7a1
-mvpu_algo_a 0xa2384cbe
-pi_img_a 0x8f6a7571
-connsys_bt_a 0x294abb10
-connsys_gnss_a 0xc814e691
-vbmeta_vendor_a 0xf1b57e09
-connsys_wifi_a 0xcc3ab80c
-preloader2 0x11f9e315
-dtbo_a 0xc2e98ddf
-gpueb_a 0xd82da8e3
-vbmeta_a 0xbb9f8734
-scp_a 0x9e8d10d9
-boot_a 0x2f4be781
-preloader1 0x11f9e315
-lk_a 0x568a6b4d
-ccu_a 0x4379d10f
-vcp_a 0x19401d37
-apusys_a 0x76d93a01
-dpm_a 0x57f6ad0b
-sspm_a 0xeeb09bbc
-tee_a 0x96bd0ba5
-vbmeta_system_a 0x29845c8
-logo_a 0xf19646e0
+vendor_boot_a 0xd7b913f8
+init_boot_a 0x325bb86c
+mcupm_a 0xe613aa0a
+mcf_ota_a 0xff83a380
+gz_a 0xda537470
+spmfw_a 0x4fbe5598
+mvpu_algo_a 0xbc309354
+pi_img_a 0x3a42affb
+connsys_bt_a 0x9bcb6e0e
+connsys_gnss_a 0x7f759f50
+vbmeta_vendor_a 0xc0bc5088
+connsys_wifi_a 0xe0fe679a
+preloader2 0x262c5ea7
+dtbo_a 0x329400d6
+gpueb_a 0xd1fad46
+vbmeta_a 0x49c47e31
+scp_a 0x696031d2
+boot_a 0x877d842d
+preloader1 0x262c5ea7
+lk_a 0xbc426edc
+ccu_a 0x72399725
+vcp_a 0x39334225
+apusys_a 0xad0e07d6
+dpm_a 0xfdf82cd4
+sspm_a 0x5d910393
+tee_a 0xcae8196
+vbmeta_system_a 0x3d7c7ca5
+logo_a 0x71b35b3
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 60 0x81d25700 0x5dfa17c1 0x9991ba9b 0x14852a71 0x3a5c2a39 0x259d0ae8 0x5d90cd2b 0x7c50c9dc 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8deff440 0x4f587313 0xe51c1a65 0x1bbc5e6b 0x3398ce27 0x9296389f 0x9fb76dbc 0x268ff889 0xd2bd01d1 0x467047ec 0xe21565c9 0x935d202c 0x9de472de 0xba2c9be2 0x76a5f737 0xf1bb2f8b 0x7474109 0x29b810a4 0x4ea9651c 0x2a2fb5c8 0xee24c26b 0x94e2ebd5 0xcc5ada47 0x949fe71 0xd03684d6 0x28a381 0x2eb63ff4 0x1fc357f8 0xa73b7442 0x2ae18653 0x3d6e1e7f 0x4ef6722b 0xc95a2ada 0x3964257b 0x4a38f302 0x31f0f78
-userdata 6 0xab878032 0xc882f62 0x7433050d 0xa983909f 0xd109dcb2 0xaef80a4f
+super 60 0xe46689d0 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0xaff411c1 0xa1f0deea 0x61a9f9ba 0x744cb895 0xfd023f83 0x92ae7b0a 0x95741560 0x90ee5433 0xd422d88 0x2a0a4e4e 0x45d5756b 0x212f557b 0x94ed9783 0x10f117b4 0x720ab5f7 0x775bb3e 0xfe540b0c 0x67738188 0x2fa3018d 0x56566233 0x51f4f8fd 0x922fa045 0x91369b7 0xf2758506 0xd0c766e6 0x809b5c56 0x2a2ba63c 0x64b85eef 0xd4182d2 0xa92a67d3 0x159350cf 0xc9903086 0x8e92a4d 0xd76973a3 0xdd90c08 0x2f459c5 0xb1f1e897 0xc7a8d2f6 0xbc2a188 0x8e3bec12 0x24faaaa2 0x7dc674e 0x9d9c78c7 0x373845c1 0xa6c7d890 0x786673c7 0x63ebef58 0x27f4848e 0x8ce78faf 0x9524e781 0xb06639df 0x10dbd1ed 0xf8c9d6ef 0x1efba895 0x76718442
+userdata 6 0x4c116693 0xc882f62 0x51a6d613 0xbe2520dd 0xf9430782 0xd8a9049e
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 568.25 MiB | 629.87 MiB | +61.61 MiB | 115 -> 119 |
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
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `product` | `persist.sys.hyper_transition_v` | added | - | `2` |
| `system` | `persist.hyper.barfollow_anim` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-01-01` | `2025-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-01-01` | `2025-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Jan 23 14:15:58 UTC 2025` | `Wed Mar 26 09:31:56 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1737641758` | `1742981516` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Jan 23 14:15:58 UTC 2025` | `Wed Mar 26 09:31:56 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1737641758` | `1742981516` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `product` | `ro.product.build.date` | `Thu Jan 23 22:14:37 CST 2025` | `Wed Mar 26 17:30:33 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1737641677` | `1742981433` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `system` | `ro.build.date` | `Thu Jan 23 22:14:20 CST 2025` | `Wed Mar 26 17:30:19 CST 2025` |
| `system` | `ro.build.date.utc` | `1737641660` | `1742981419` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.2.0.VNETWXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.101.0.VNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-458241-3lc4r-wtglr-g9s2q` | `pangu-build-component-system-546226-f8cjj-cvj3k-f2hwp` |
| `system` | `ro.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `system` | `ro.system.build.date` | `Thu Jan 23 22:14:20 CST 2025` | `Wed Mar 26 17:30:19 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1737641660` | `1742981419` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Jan 23 14:15:58 UTC 2025` | `Wed Mar 26 09:31:56 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1737641758` | `1742981516` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Jan 23 22:14:20 CST 2025` | `Wed Mar 26 17:30:19 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1737641660` | `1742981419` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Jan 23 14:15:58 UTC 2025` | `Wed Mar 26 09:31:56 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1737641758` | `1742981516` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Jan 23 14:15:58 UTC 2025` | `Wed Mar 26 09:31:56 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1737641758` | `1742981516` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.2.0.VNETWXM` | `OS2.0.101.0.VNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNETWXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23994 -> 23995 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+2 / -2 / ~67)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.android.soundrecorder` | added (moved from `product`) | `6.1.43` | +13.77 MiB |
| apk | `com.miui.notes` | added (moved from `product`) | `1.2.6.5` | +64.99 MiB |
| apk | `com.android.soundrecorder` | removed (moved to `mi_ext`) | `6.1.2.3` | -14.88 MiB |
| apk | `com.miui.notes` | removed (moved to `mi_ext`) | `1.1.5.3` | -64.76 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.google.android.as.oss` | updated | `1.0.release.650247599` -> `1.0.release.696479765` | +534.7 KiB |
| apk | `com.mi.global.shop` | updated | `4.13.0` -> `4.15.2` | -2.86 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.8-gn` -> `14.17.0.10-gn` | -3 B |
| apk | `com.mi.globalminusscreen` | updated | `13.33.10` -> `13.33.14` | +201.1 KiB |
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
| `mi_ext` | 4 | 0 | 12 | 103 | 0 |
| `odm` | 100 | 4 | 43 | 1023 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 1 | 12 | 155 | 1512 | 93 |
| `system` | 0 | 0 | 570 | 3441 | 531 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 299 | 2078 | 261 |
| `vendor` | 0 | 1 | 70 | 5971 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
