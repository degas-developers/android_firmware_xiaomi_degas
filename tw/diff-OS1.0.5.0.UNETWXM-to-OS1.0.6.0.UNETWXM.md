# Firmware Diff: `OS1.0.5.0.UNETWXM` -> `OS1.0.6.0.UNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.5.0.UNETWXM` | `OS1.0.6.0.UNETWXM` |
| Build Date | 2024-10-31 | 2024-11-25 |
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
| APKs added / removed / updated | +1 / -0 / ~37 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +6 / -0 / ~837 (13045 unchanged, 427 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Oct 31 13:44:45 UTC 2024
-ro.bootimage.build.date.utc=1730382285
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys
+ro.bootimage.build.date=Mon Nov 25 12:58:14 UTC 2024
+ro.bootimage.build.date.utc=1732539494
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.5.0.UNETWXM
+ro.bootimage.build.version.incremental=V816.0.6.0.UNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `c9bd4e292eea` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `7e2884f3e8e8` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `a4015ce2eff1` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `866ad2b5e7c4` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `76e7871d8d35` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `a23c2cbf4a61` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `85ad01d216d1` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `f2fd680b2254` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `6f48ccd5f5f2` | - |
| `images/crclist.txt` | changed | 575 B | 578 B | +3 B | `0d63ff87459a` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `bd22d175fe39` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `e17bb9824aae` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `c0eac5fabb34` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `6cedae26bb90` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `7ac3d4284dd5` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `397e24e2eea5` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `6965f7f2632f` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `6a0dc867897a` | `b2c0c7d76_202410311349` -> `b2c0c7d76_202411251306` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `c7e50ac365b4` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `794e71c9b4c0` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `3a4b44a45d27` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.28 MiB | -14.6 KiB | `58d685eb5e01` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `c32b58bc8f7f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7df524eda941` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `2f19d2801df8` | `20241031-134916` -> `20241125-130625` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `54e7c11ad7ad` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `54a11450c895` | - |
| `images/sparsecrclist.txt` | changed | 727 B | 702 B | -25 B | `851d5fb8fb01` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `ab983354ffd0` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `8e6ced196b3f` | - |
| `images/super.img` | changed | 6.99 GiB | 7.02 GiB | +34.28 MiB | `b0ca6c8c60e4` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `eb433fd6c635` | - |
| `images/userdata.img` | changed | 689.81 MiB | 511.29 MiB | -178.52 MiB | `a75d96cec387` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `79f70053f52c` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e38ddb39aef4` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e8eefbdecc8e` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `1d1e50549d9f` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8078f15f6291` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `d0405549008a` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x6b3ec06e
-init_boot_a 0x838ab19
-mcupm_a 0x79bc46d
-mcf_ota_a 0x42dc8629
-gz_a 0xeec81732
-spmfw_a 0xca396e6f
-mvpu_algo_a 0x7b104140
-pi_img_a 0xbfcd11c9
-connsys_bt_a 0x47ca603e
-connsys_gnss_a 0xd1357444
-vbmeta_vendor_a 0xf0fc4a7
-connsys_wifi_a 0x2f44de2d
-preloader2 0x812eae8b
-dtbo_a 0x95fbea6e
-gpueb_a 0x1757f6b9
-vbmeta_a 0xdd143e7a
-scp_a 0x8489d613
-boot_a 0xf25beffa
-preloader1 0x812eae8b
-lk_a 0x809a2c0d
-ccu_a 0x43d391e2
-vcp_a 0x3408521
-apusys_a 0x4796f8f4
-dpm_a 0x212dd7b0
-sspm_a 0xf95edd
-tee_a 0x6ee62ad7
-vbmeta_system_a 0x6a7699e7
-logo_a 0x61cddde8
+vendor_boot_a 0x1851fe57
+init_boot_a 0x3ebb9820
+mcupm_a 0xda0cfa7
+mcf_ota_a 0xa23b5035
+gz_a 0x67564f8
+spmfw_a 0x4931d777
+mvpu_algo_a 0xcdba486e
+pi_img_a 0x2a3fb26
+connsys_bt_a 0xb60ddbd7
+connsys_gnss_a 0xcc80fefd
+vbmeta_vendor_a 0xa833ef23
+connsys_wifi_a 0x83b99111
+preloader2 0x2065cac1
+dtbo_a 0x2d6818da
+gpueb_a 0xd5fc199d
+vbmeta_a 0x2e28886c
+scp_a 0xbcf52282
+boot_a 0x83884bf0
+preloader1 0x2065cac1
+lk_a 0xee31012e
+ccu_a 0x314eacf6
+vcp_a 0x7ffa255e
+apusys_a 0xf8e55136
+dpm_a 0x230511e1
+sspm_a 0x6e6d21f9
+tee_a 0x344d10df
+vbmeta_system_a 0xe38e72e5
+logo_a 0xa894302d
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 57 0xd2059f6c 0x96d36285 0xac367bad 0x499abe55 0xb29fb470 0x26633f5b 0xee15a432 0x1ee9877d 0x215a1dc5 0x75bb4b25 0x207e04ea 0x2ad166cf 0x3c55af19 0x16255402 0x99fd7c66 0x1a5d912c 0x62af0114 0xf3b88ce3 0x29190a1e 0x9fd3d36f 0xa6529ce9 0x170325a7 0xbc48d709 0xa34cb24 0x1332e89b 0x30338e21 0x1dc8a363 0xfc1e201d 0xa1e812f6 0xc032e04f 0x3f9e106c 0x694b3059 0x8076df40 0x2adbf17c 0x89e8a8f2 0x200b8b6a 0x97c9bfae 0x807dac2c 0x9b010557 0x3209b2b4 0x5a2aaf0e 0x2ee1282d 0xdf11557a 0x4b5c3e8d 0x5ecfe1d9 0x1f3ed197 0x8995845f 0xead9593f 0x92adeaca 0xaf76b87d 0xce70b7e6 0x346a55d0 0x4fba1207 0x8bc9f64c 0xd0bd6fb4 0x2ca58446 0x99135db4
-userdata 6 0x71d1e20a 0xf1282a10 0xe9201a7e 0xe6c26bff 0xcd4679ba 0x284a372e
+super 57 0x2e88630e 0x96d36285 0x27bfaa3a 0x3ff8cf9d 0xb29fb470 0x26633f5b 0x8aa6bdee 0xed5d9f2f 0x8b6c879d 0x92daa867 0xfc318518 0x7af9aa51 0xa5b8cb3e 0x9af4b1d7 0x4984edbe 0x9446f28c 0x61dc44c5 0xd43bade9 0xe3d5586f 0x37ada28a 0xf6058756 0x32886348 0xa5520820 0x3a7f58a2 0xf8f5c61e 0x3cf6f8b4 0x643dfd9c 0x9672cef0 0x2d7294e0 0x678b1a20 0x1d453e6d 0x8d77345 0xc3477eec 0x45da2739 0xc5abfa3 0x10d283d1 0x9b07de63 0x572cb279 0x59650b98 0x6d272395 0x39f2f68c 0x1e07438a 0x8419936e 0x8cead77a 0x496b23bd 0x67331e9 0x26bc4e9d 0x7f34bb6e 0xad822d97 0x944fa8c3 0xfec1b7be 0x93f71914 0x576d8d90 0x3ddae3c7 0x509be2d3 0x1025d318 0x3ee28b40
+userdata 4 0x815d6676 0x1cd26b54 0x5acbb3c3 0xc64eae3
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 617.86 MiB | 618.74 MiB | +904.0 KiB | 115 -> 115 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.76 GiB | 2.80 GiB | +33.50 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.65 MiB | 664.64 MiB | -8.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.10 MiB | -20.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 521.02 MiB | 521.07 MiB | +48.0 KiB | 1651 -> 1657 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +8.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.01 MiB | 16.99 MiB | -20.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.5.0.UNETWXM` | `OS1.0.6.0.UNETWXM` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-10-01` | `2024-11-01` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Oct 31 13:44:45 UTC 2024` | `Mon Nov 25 12:58:14 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1730382285` | `1732539494` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Oct 31 13:44:45 UTC 2024` | `Mon Nov 25 12:58:14 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1730382285` | `1732539494` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `product` | `ro.product.build.date` | `Thu Oct 31 13:44:05 UTC 2024` | `Mon Nov 25 12:55:52 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1730382245` | `1732539352` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `system` | `ro.build.date` | `Thu Oct 31 13:44:04 UTC 2024` | `Mon Nov 25 12:55:51 UTC 2024` |
| `system` | `ro.build.date.utc` | `1730382244` | `1732539351` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.5.0.UNETWXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.6.0.UNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-296816-3fp98-qwbmn-svvxf` | `pangu-build-component-system-343031-gjnhq-1zfnx-00nns` |
| `system` | `ro.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `system` | `ro.system.build.date` | `Thu Oct 31 13:44:04 UTC 2024` | `Mon Nov 25 12:55:51 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1730382244` | `1732539351` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Oct 31 13:44:45 UTC 2024` | `Mon Nov 25 12:58:14 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1730382285` | `1732539494` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Oct 31 13:44:04 UTC 2024` | `Mon Nov 25 12:55:51 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1730382244` | `1732539351` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Oct 31 13:44:45 UTC 2024` | `Mon Nov 25 12:58:14 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1730382285` | `1732539494` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Oct 31 13:44:45 UTC 2024` | `Mon Nov 25 12:58:14 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1730382285` | `1732539494` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Thu Oct 31 13:44:04 UTC 2024` | `Mon Nov 25 12:55:51 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1730382244` | `1732539351` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETWXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.5.0.UNETWXM` | `V816.0.6.0.UNETWXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~39)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.touchservice` | added | `14` | +48.4 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.contacts` | updated | `15.6.0.7` -> `15.6.0.9` | +8.0 KiB |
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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 18 rebuilt)</summary>

- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +exports (2): `VP8LHuffmanTablesAllocate`, `VP8LHuffmanTablesDeallocate`
- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: +exports (1): `_ZN16RtmCatController16handleSimRefreshERKN7android2spI10RfxMessageEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 4 | 111 | 0 |
| `odm` | 0 | 0 | 20 | 1033 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 107 | 1549 | 79 |
| `system` | 0 | 0 | 261 | 2797 | 243 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 6 | 0 | 116 | 1535 | 105 |
| `vendor` | 0 | 0 | 27 | 5997 | 0 |
| `vendor_dlkm` | 0 | 0 | 239 | 10 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
