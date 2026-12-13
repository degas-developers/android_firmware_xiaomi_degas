# Firmware Diff: `OS1.0.5.0.UNEIDXM` -> `OS1.0.7.0.UNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.5.0.UNEIDXM` | `OS1.0.7.0.UNEIDXM` |
| Build Date | 2024-10-25 | 2024-11-25 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-10-01 | 2024-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (43 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~36 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +6 / -0 / ~831 (13068 unchanged, 427 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` -> `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~216 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~512 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Vermagic group (452 modules in `vendor_boot`, `vendor_dlkm`): `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64` -> `6.1.78-android14-11-ga1e277088b4b SMP preempt mod_unload modversions aarch64`
  - Changed: `vendor_boot/lib/modules/8250_mtk.ko`
  - Changed: `vendor_boot/lib/modules/adapter_class.ko`
  - Changed: `vendor_boot/lib/modules/adsp.ko`
  - Changed: `vendor_boot/lib/modules/aee_aed.ko`
  - Changed: `vendor_boot/lib/modules/aee_hangdet.ko`
  - Changed: `vendor_boot/lib/modules/aee_rs.ko`
  - Changed: `vendor_boot/lib/modules/arm_dsu_pmu.ko`
  - Changed: `vendor_boot/lib/modules/bootprof.ko`
  - Changed: `vendor_boot/lib/modules/bq28z610.ko`
  - Changed: `vendor_boot/lib/modules/bus-parity.ko`
  - Changed: `vendor_boot/lib/modules/cache-parity.ko`
  - Changed: `vendor_boot/lib/modules/charger_class.ko`
  - Changed: `vendor_boot/lib/modules/clk-bringup.ko`
  - Changed: `vendor_boot/lib/modules/clk-chk-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-common.ko`
  - Changed: `vendor_boot/lib/modules/clk-dbg-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-disable-unused.ko`
  - Changed: `vendor_boot/lib/modules/clk-fmeter-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-mt6897-adsp.ko`
  - Changed: `vendor_boot/lib/modules/clk-mt6897-bus.ko`
  - ... and 432 more in this group in diff JSON
- Vermagic group (60 modules in `system_dlkm`): `6.1.57-android14-11-g2de3ba70f288-ab11985038 SMP preempt mod_unload modversions aarch64` -> `6.1.78-android14-11-gb6577b760481-ab12075023 SMP preempt mod_unload modversions aarch64`
  - Changed: `system_dlkm/lib/modules/6lowpan.ko`
  - Changed: `system_dlkm/lib/modules/8021q.ko`
  - Changed: `system_dlkm/lib/modules/aqc111.ko`
  - Changed: `system_dlkm/lib/modules/asix.ko`
  - Changed: `system_dlkm/lib/modules/ax88179_178a.ko`
  - Changed: `system_dlkm/lib/modules/bluetooth.ko`
  - Changed: `system_dlkm/lib/modules/bsd_comp.ko`
  - Changed: `system_dlkm/lib/modules/btbcm.ko`
  - Changed: `system_dlkm/lib/modules/btqca.ko`
  - Changed: `system_dlkm/lib/modules/btsdio.ko`
  - Changed: `system_dlkm/lib/modules/can-bcm.ko`
  - Changed: `system_dlkm/lib/modules/can-dev.ko`
  - Changed: `system_dlkm/lib/modules/can-gw.ko`
  - Changed: `system_dlkm/lib/modules/can-raw.ko`
  - Changed: `system_dlkm/lib/modules/can.ko`
  - Changed: `system_dlkm/lib/modules/cdc-acm.ko`
  - Changed: `system_dlkm/lib/modules/cdc_eem.ko`
  - Changed: `system_dlkm/lib/modules/cdc_ether.ko`
  - Changed: `system_dlkm/lib/modules/cdc_ncm.ko`
  - Changed: `system_dlkm/lib/modules/diag.ko`
  - ... and 40 more in this group in diff JSON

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
-ro.bootimage.build.date=Fri Oct 25 11:59:27 UTC 2024
-ro.bootimage.build.date.utc=1729857567
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys
+ro.bootimage.build.date=Mon Nov 25 12:53:25 UTC 2024
+ro.bootimage.build.date.utc=1732539205
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.5.0.UNEIDXM
+ro.bootimage.build.version.incremental=V816.0.7.0.UNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `9d4b5eba038d` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `41b437214586` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `1c4627fd2787` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `038930b19f56` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `c80099c5db4a` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `17ae5cbe56b3` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `1e61f7edf1df` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `3cb42ea2d530` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `6acb098ba933` | - |
| `images/crclist.txt` | changed | 580 B | 579 B | -1 B | `d91cf8ea1db1` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `1b1ef8aec927` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `e9829ea84859` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `3e95f885f56f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `41cc078b0ba3` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `a5096d06f543` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `64e2e7e54e5c` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `d19678e4c172` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `8da1655e3c87` | `b2c0c7d76_202410251204` -> `b2c0c7d76_202411251258` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `ed413a98e82f` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `b082c7f2b4d8` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `e894f565100f` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.27 MiB | -25.0 KiB | `93e8e74b0c60` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `62036b4a7eb2` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `73eebbceb48f` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `592692d91a3c` | `20241025-120438` -> `20241125-125815` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `7ee885fd7efd` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `deeda5d48a77` | - |
| `images/sparsecrclist.txt` | changed | 759 B | 736 B | -23 B | `0f1a7e2aa96c` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `0d3513411b90` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `10c10c78e7c5` | - |
| `images/super.img` | changed | 7.16 GiB | 7.19 GiB | +34.30 MiB | `c2488a4afcb6` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `cccb247bd748` | - |
| `images/userdata.img` | changed | 934.52 MiB | 756.00 MiB | -178.52 MiB | `fa9eba273d4b` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `ecc576c372da` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `adc7effde3fd` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0b19a5fdf0aa` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `4dbed5a86f15` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `df174532c778` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `4273be190d90` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xaa96ac02
-init_boot_a 0xd75c058e
-mcupm_a 0x6ce4cbb3
-mcf_ota_a 0x6334549e
-gz_a 0x56877e12
-spmfw_a 0xdc2353c3
-mvpu_algo_a 0x9a1862dc
-pi_img_a 0x84d7f29b
-connsys_bt_a 0xdaa43c7d
-connsys_gnss_a 0x3607ac0e
-vbmeta_vendor_a 0x1186272
-connsys_wifi_a 0x617e0a69
-preloader2 0xdf1eb27d
-dtbo_a 0x6da66d38
-gpueb_a 0xd6d624fe
-vbmeta_a 0xf1788d54
-scp_a 0x2ed3645e
-boot_a 0xe8b2b57c
-preloader1 0xdf1eb27d
-lk_a 0xd11625ec
-ccu_a 0xc6ed669c
-vcp_a 0xabced3f6
-apusys_a 0xd24212be
-dpm_a 0x51d0d82d
-sspm_a 0x417dfef9
-tee_a 0xa7f49945
-vbmeta_system_a 0x6feeea95
-logo_a 0x89dc4891
+vendor_boot_a 0xcca8dcbe
+init_boot_a 0x80987c92
+mcupm_a 0xa0cfdb7e
+mcf_ota_a 0x725f0aad
+gz_a 0xb5689e0
+spmfw_a 0xc60cf3dc
+mvpu_algo_a 0x95bedb0f
+pi_img_a 0x858b708a
+connsys_bt_a 0x3479d699
+connsys_gnss_a 0x6f87bbf5
+vbmeta_vendor_a 0x9d7dee24
+connsys_wifi_a 0x91c4fbea
+preloader2 0x2a8a430f
+dtbo_a 0xff543dac
+gpueb_a 0x82668eff
+vbmeta_a 0x2444e2c9
+scp_a 0x1a3ba96c
+boot_a 0x779b60a
+preloader1 0x2a8a430f
+lk_a 0x59a999c9
+ccu_a 0x5e5f6bb3
+vcp_a 0xb761bae4
+apusys_a 0x7e21a542
+dpm_a 0x1dc5f7d3
+sspm_a 0x701319e2
+tee_a 0x4868a7d7
+vbmeta_system_a 0x7f029d35
+logo_a 0x507c37a3
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 58 0x6eaf56a7 0x96d36285 0x6fab8e33 0x499abe55 0xb29fb470 0x26633f5b 0x4569f6c4 0x6aed943a 0x215a1dc5 0x75bb4b25 0x207e04ea 0x2ad166cf 0x3c55af19 0x16255402 0x99fd7c66 0x1a5d912c 0x62af0114 0x6399714b 0x29190a1e 0x9fd3d36f 0xa6529ce9 0x170325a7 0xbc48d709 0xa34cb24 0x1332e89b 0x30338e21 0x1dc8a363 0xfc1e201d 0x1ae5b204 0xb439928b 0x3f9e106c 0x332c4cc9 0x8076df40 0x2adbf17c 0x63a4936 0xbb2c404b 0x8a91fc76 0xa20fa431 0xe071dd53 0x530eb04f 0xe615fb8b 0xf4182e82 0x789508d4 0xc6bc096c 0x5adacb2a 0x25a12180 0xb7ef24b1 0x2b8037b0 0x477158dd 0x2462dd29 0xbfb15cf7 0xe77e5cf3 0xa2cddc59 0xae67fca9 0x4eaa9f81 0xddc6d9d8 0x4770476b 0x49ca1323
-userdata 8 0x86a06c31 0x8fe56cb0 0x9faa49de 0xf1ebf152 0xcda19574 0x3c1a3db4 0xe1b6d6d7 0xee8ac588
+super 58 0x69842df 0x96d36285 0x9d5aef29 0x3ff8cf9d 0xb29fb470 0x26633f5b 0x9547dc7a 0x7e1ff36c 0x8b6c879d 0x92daa867 0xfc318518 0x7af9aa51 0xa5b8cb3e 0x9af4b1d7 0x4984edbe 0x9446f28c 0x61dc44c5 0x9e8fe27e 0xe3d5586f 0x37ada28a 0xf6058756 0x32886348 0xa5520820 0x3a7f58a2 0xf8f5c61e 0x3cf6f8b4 0x643dfd9c 0x9672cef0 0xee262748 0xcb8c0cbb 0x1d453e6d 0x230e0e65 0xc3477eec 0x45da2739 0x1e27ffde 0x8dbc52f4 0x601431da 0x15dc51f1 0x298bf261 0x8a4a1424 0x97192a6e 0xf48ee715 0xa8446892 0x32e35e35 0xf511e665 0xdfdd344c 0xc51187f7 0x470e788a 0x6de3e1d0 0x483f1a62 0x2fcf0821 0x900b1146 0x4593d04 0xbf992b1c 0xdb341403 0x7401322e 0xc671f97 0x2bc33c3c
+userdata 6 0xdea54ef9 0xe1179bb1 0x2e139678 0xbd3b5f52 0xf2307750 0x3bee8ae6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 789.07 MiB | 789.94 MiB | +896.0 KiB | 132 -> 132 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.76 GiB | 2.80 GiB | +33.50 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.65 MiB | 664.64 MiB | -8.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.10 MiB | -20.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 521.02 MiB | 521.07 MiB | +56.0 KiB | 1651 -> 1657 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 16.97 MiB | 16.99 MiB | +20.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.5.0.UNEIDXM` | `OS1.0.7.0.UNEIDXM` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-10-01` | `2024-11-01` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Oct 25 11:59:27 UTC 2024` | `Mon Nov 25 12:53:25 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1729857567` | `1732539205` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Oct 25 11:59:27 UTC 2024` | `Mon Nov 25 12:53:25 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1729857567` | `1732539205` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `product` | `ro.product.build.date` | `Fri Oct 25 11:54:17 UTC 2024` | `Mon Nov 25 12:52:41 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1729857257` | `1732539161` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `system` | `ro.build.date` | `Fri Oct 25 11:54:16 UTC 2024` | `Mon Nov 25 12:52:39 UTC 2024` |
| `system` | `ro.build.date.utc` | `1729857256` | `1732539159` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.5.0.UNEIDXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.7.0.UNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-285524-f875v-7j7zs-wrs9w` | `pangu-build-component-system-342234-16vmp-r7tmk-x8sf6` |
| `system` | `ro.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `system` | `ro.system.build.date` | `Fri Oct 25 11:54:16 UTC 2024` | `Mon Nov 25 12:52:39 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1729857256` | `1732539159` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Oct 25 11:59:27 UTC 2024` | `Mon Nov 25 12:53:25 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1729857567` | `1732539205` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Oct 25 11:54:16 UTC 2024` | `Mon Nov 25 12:52:39 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1729857256` | `1732539159` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Oct 25 11:59:27 UTC 2024` | `Mon Nov 25 12:53:25 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1729857567` | `1732539205` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Oct 25 11:59:27 UTC 2024` | `Mon Nov 25 12:53:25 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1729857567` | `1732539205` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Oct 25 11:54:16 UTC 2024` | `Mon Nov 25 12:52:39 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1729857256` | `1732539159` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNEIDXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEIDXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.5.0.UNEIDXM` | `V816.0.7.0.UNEIDXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~38)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.touchservice` | added | `14` | +48.4 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.6` -> `3.6.7.9` | +395.9 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.8` -> `13.2204.10` | +1.03 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.chrome` | updated | `126.0.6478.71` -> `130.0.6723.86` | +1.93 MiB |
| apk | `com.android.nfc` | updated | `14` -> `14` | -40 B |
| apk | `com.android.thememanager` | updated | `2.6.1.19-global` -> `2.6.2.10-global` | +1.93 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.26.37.28.arm64` -> `15.40.34.28.arm64` | +1.79 MiB |
| apk | `com.google.android.trichromelibrary` | updated | `126.0.6478.71` -> `130.0.6723.86` | +33.84 MiB |
| apk | `com.google.android.webview` | updated | `126.0.6478.71` -> `130.0.6723.86` | +928.3 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.20` -> `3.1.0.21` | +4.1 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2130.0.0.0-08121540` -> `RELEASE-2132.0.0.0-11040945` | +8.0 KiB |
| apk | `com.miui.cit` | updated | `0.6.8` -> `0.8.1` | +55.6 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.15.5` -> `1.12.1.6.15.6` | +12.3 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.2.40` -> `1.12.0.2.70` | +168.0 KiB |
| apk | `com.miui.compass` | updated | `15.0.21.0` -> `15.0.23.0` | 0 B |
| apk | `com.miui.gallery` | updated | `3.7.2.2-global` -> `3.7.2.5-global` | +84.2 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.20.1-global` -> `1.7.7.21-global` | +63.9 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.0.35` -> `1.12.0.0.40` | 0 B |
| apk | `com.miui.miwallpaper` | updated | `3.5.1-ALPHA-10141444` -> `3.5.2-ALPHA-11151734` | -2.1 KiB |
| apk | `com.miui.notes` | updated | `7.7.7` -> `7.8.4` | -1.06 MiB |
| apk | `com.miui.qr` | updated | `2024_08_08_02_39` -> `2024_11_14_17_12` | +3 B |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.113-06271450` -> `RELEASE-1.4.122-10151355` | +12.2 KiB |
| apk | `com.miui.securitycenter` | updated | `9.3.4-241022.1.1` -> `9.5.3-241121.1.1` | +28.0 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +208.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.externalstorage` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +12.2 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +4.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 13 rebuilt)</summary>

- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +exports (2): `VP8LHuffmanTablesAllocate`, `VP8LHuffmanTablesDeallocate`
- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: +exports (1): `_ZN16RtmCatController16handleSimRefreshERKN7android2spI10RfxMessageEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 3 | 129 | 0 |
| `odm` | 0 | 0 | 20 | 1033 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 107 | 1549 | 79 |
| `system` | 0 | 0 | 261 | 2797 | 243 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 6 | 0 | 116 | 1535 | 105 |
| `vendor` | 0 | 0 | 22 | 6002 | 0 |
| `vendor_dlkm` | 0 | 0 | 239 | 10 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
