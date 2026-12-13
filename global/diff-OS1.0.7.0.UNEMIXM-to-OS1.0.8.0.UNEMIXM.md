# Firmware Diff: `OS1.0.7.0.UNEMIXM` -> `OS1.0.8.0.UNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.7.0.UNEMIXM` | `OS1.0.8.0.UNEMIXM` |
| Build Date | 2024-10-18 | 2024-11-15 |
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
| Functional property changes (metadata churn) | 5 functional (43 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~42 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +6 / -0 / ~853 (13063 unchanged, 438 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Fri Oct 18 12:48:40 UTC 2024
-ro.bootimage.build.date.utc=1729255720
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys
+ro.bootimage.build.date=Fri Nov 15 11:38:05 UTC 2024
+ro.bootimage.build.date.utc=1731670685
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.7.0.UNEMIXM
+ro.bootimage.build.version.incremental=V816.0.8.0.UNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `9faf1d1fa751` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `85adb15ed1c0` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `0a7eeb86a938` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `53448ded7720` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `c2e0fcdec79a` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `dfcf221eaeec` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `f2db16565ccd` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `b7178ad5dc2a` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `d025e5a501bc` | - |
| `images/crclist.txt` | changed | 577 B | 580 B | +3 B | `d5d46eabe96b` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `2acf79d76adf` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `c623ad4ea3c1` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `39400c5757a8` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `08b25bae1d6e` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `2e2ac85a5502` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `2cb14940df5e` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `565bea8f743d` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `4401caf9a38b` | `b2c0c7d76_202410181253` -> `b2c0c7d76_202411151142` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `28749b3aa7d5` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `fb5f04dcd5ff` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `5c2393fc1493` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.28 MiB | -19.9 KiB | `088e7c60aac3` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `4f8c3746e1d6` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `18da348c0aa3` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `0e4d0a5fb31e` | `20241018-125351` -> `20241115-114251` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -4 B | `146ee902611d` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `3f08128faae9` | - |
| `images/sparsecrclist.txt` | changed | 832 B | 800 B | -32 B | `27eb32dea50e` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `847ef9bcda86` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `69f40d820fb8` | - |
| `images/super.img` | changed | 7.13 GiB | 7.16 GiB | +34.39 MiB | `3b8ff5b57f75` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `1ae79b308c74` | - |
| `images/userdata.img` | changed | 1.76 GiB | 1.45 GiB | -324.96 MiB | `e3ef418f2fb8` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `73d8819a3222` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `53a46e6e42bc` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8bb5b97f90ad` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `e730453fe882` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `eb3b2449b8d0` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `887e53d6d195` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x2b7d0400
-init_boot_a 0x1ed731c4
-mcupm_a 0x21a2e350
-mcf_ota_a 0x839b64f6
-gz_a 0x17e3a2e7
-spmfw_a 0x85a585b2
-mvpu_algo_a 0xeac45af0
-pi_img_a 0x769b342b
-connsys_bt_a 0xb4542daf
-connsys_gnss_a 0x66420656
-vbmeta_vendor_a 0x519f1943
-connsys_wifi_a 0x19f469ca
-preloader2 0x934d437d
-dtbo_a 0x6567436
-gpueb_a 0xc8b36620
-vbmeta_a 0x8d712501
-scp_a 0xb9114c48
-boot_a 0x6dea22ab
-preloader1 0x934d437d
-lk_a 0x3978455c
-ccu_a 0xa0b4a82
-vcp_a 0x8cfa2ac
-apusys_a 0xa9f30643
-dpm_a 0x1740ed57
-sspm_a 0x52caa68f
-tee_a 0x4e3b7517
-vbmeta_system_a 0x92178e86
-logo_a 0x9e7d107
+vendor_boot_a 0x833d6ff4
+init_boot_a 0x3ee421ce
+mcupm_a 0x40f546bd
+mcf_ota_a 0x3ea16dea
+gz_a 0x483b6ed2
+spmfw_a 0x85849d0a
+mvpu_algo_a 0xf275effe
+pi_img_a 0xebe3f693
+connsys_bt_a 0xc9c9dffc
+connsys_gnss_a 0xaf0f92d7
+vbmeta_vendor_a 0xab37685e
+connsys_wifi_a 0xc1d0e4d5
+preloader2 0x36d4505b
+dtbo_a 0x47548664
+gpueb_a 0x7b50a067
+vbmeta_a 0xc8522437
+scp_a 0x5f46817b
+boot_a 0xbdacacd3
+preloader1 0x36d4505b
+lk_a 0x8a454165
+ccu_a 0x163106c8
+vcp_a 0xac8f09a8
+apusys_a 0xce2f9914
+dpm_a 0x813f2cad
+sspm_a 0xb645b1f6
+tee_a 0x55f7c7e5
+vbmeta_system_a 0xefb12d1
+logo_a 0x9e3feb34
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 58 0xdda9a203 0x96d36285 0x814f7d1 0x499abe55 0xb29fb470 0x26633f5b 0x79f5ed1e 0xf6a7846b 0xdc17e17b 0x9a38de91 0xb4d1da02 0x41ded635 0xd3344e6c 0x7d4637be 0xb35b49ac 0xaa0ee885 0x62af0114 0xdd253295 0x6046c129 0x7bb5944 0xb97f2f1f 0x11ee814 0x41b45a98 0xd6b7f751 0xc150d37 0x5004bc75 0x33bb7d61 0xa4788ef2 0x88e342bf 0x1b1abe73 0x468fc6a5 0x6d3829d 0xc751fc96 0x970a9383 0xf562bd16 0xf16d8136 0x26dda76f 0xc4521e87 0x8ed0513f 0xf09565eb 0x54ebe3a7 0x36aa2297 0x8c5e8050 0x5151f246 0x6b17232c 0x7ebcf4b1 0xdd11ed11 0xa2addcb3 0x9d7e751a 0xdeac9af5 0xd9cf9270 0xb398a40 0xa19e93ad 0x477085c1 0x7f13a0c1 0x489ec232 0x1d2abc58 0x31f43368
-userdata 15 0x9243ab3e 0x284fa2e7 0x8da7246a 0xc75c628a 0x6fbbbadc 0xfc1a53d6 0x4182877d 0x3f9d670 0xc585ce81 0x4592e996 0xf4326274 0xb908b682 0x7617b3a9 0x31f80f5c 0x49fa7fef
+super 58 0x99805351 0x96d36285 0x7b75211 0x499abe55 0xb29fb470 0x26633f5b 0x275b4c29 0x9cc7967c 0xadea3450 0x64781db0 0xcb3b5924 0x35f62b2c 0x93e8c3d0 0x7ba9fda5 0x3add321f 0xec4ef95f 0x3d82c59 0x94371fbc 0x57c924e2 0x33c40b8b 0xc606ea2a 0x4eb270c0 0x89cd9e39 0xefd37372 0x5d5c24ca 0x38490d41 0xd546f427 0x8e8e538 0x551b3a62 0x3ed55059 0x5954fd85 0xe00444b0 0x807bd399 0x4cda7409 0x9dc33ffb 0x9475b4b6 0xbd4a32c6 0x7c6f1a9c 0x21e75743 0x1746167e 0xb474487e 0xc431c5ae 0x3420e317 0xb8d1e068 0x5c6cd5e5 0x9d849fd8 0xa181ee6a 0x78c1eb62 0x7610b03b 0x4420c243 0xac572b4c 0xe3d4d491 0x887d6e 0xe7d496bb 0x81542650 0xaf89f679 0xd99c8c37 0x1295ee80
+userdata 12 0x8874c32c 0x3991655 0xce495dc3 0x390b6a78 0x25e1ca72 0x5e6993b6 0x119d7e6d 0xbb5b9332 0x836b09b1 0x9137335c 0x42fa98ba 0x82ee8865
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 762.01 MiB | 762.89 MiB | +900.0 KiB | 149 -> 149 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.76 GiB | 2.80 GiB | +33.54 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.63 MiB | 664.64 MiB | +12.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.10 MiB | -20.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.96 MiB | 521.07 MiB | +112.0 KiB | 1651 -> 1657 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.02 MiB | 16.99 MiB | -24.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.7.0.UNEMIXM` | `OS1.0.8.0.UNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `03` | `04` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-10-01` | `2024-11-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Oct 18 12:48:40 UTC 2024` | `Fri Nov 15 11:38:05 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1729255720` | `1731670685` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Oct 18 12:48:40 UTC 2024` | `Fri Nov 15 11:38:05 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1729255720` | `1731670685` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `product` | `ro.product.build.date` | `Fri Oct 18 12:51:50 UTC 2024` | `Fri Nov 15 11:37:51 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1729255910` | `1731670671` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `system` | `ro.build.date` | `Fri Oct 18 12:51:48 UTC 2024` | `Fri Nov 15 11:37:49 UTC 2024` |
| `system` | `ro.build.date.utc` | `1729255908` | `1731670669` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.7.0.UNEMIXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.8.0.UNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-271628-78qnp-ndgl6-4rfm3` | `pangu-build-component-system-377943-dt662-21r0s-7h509` |
| `system` | `ro.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `system` | `ro.system.build.date` | `Fri Oct 18 12:51:48 UTC 2024` | `Fri Nov 15 11:37:49 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1729255908` | `1731670669` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Oct 18 12:48:40 UTC 2024` | `Fri Nov 15 11:38:05 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1729255720` | `1731670685` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Oct 18 12:51:48 UTC 2024` | `Fri Nov 15 11:37:49 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1729255908` | `1731670669` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Oct 18 12:48:40 UTC 2024` | `Fri Nov 15 11:38:05 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1729255720` | `1731670685` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Oct 18 12:48:40 UTC 2024` | `Fri Nov 15 11:38:05 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1729255720` | `1731670685` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Oct 18 12:51:48 UTC 2024` | `Fri Nov 15 11:37:49 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1729255908` | `1731670669` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.8.0.UNEMIXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.7.0.UNEMIXM` | `V816.0.8.0.UNEMIXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~45)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.touchservice` | added | `14` | +48.4 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342112000` -> `342410000` | +60.0 KiB |
| apk | `com.android.contacts` | updated | `15.6.0.7` -> `15.6.0.9` | +8.0 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.6` -> `3.6.7.9` | +395.9 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.8` -> `13.2204.10` | +1.03 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.chrome` | updated | `126.0.6478.71` -> `128.0.6613.127` | +898.6 KiB |
| apk | `com.android.nfc` | updated | `14` -> `14` | -40 B |
| apk | `com.android.thememanager` | updated | `2.6.1.18-global` -> `2.6.2.10-global` | +1.93 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.26.37.28.arm64` -> `15.40.34.28.arm64` | +1.79 MiB |
| apk | `com.google.android.trichromelibrary` | updated | `126.0.6478.71` -> `128.0.6613.127` | +39.56 MiB |
| apk | `com.google.android.webview` | updated | `126.0.6478.71` -> `128.0.6613.127` | +85.9 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-230647` -> `V1-230648` | +11 B |
| apk | `com.mi.globallayout` | updated | `3.1.0.19` -> `3.1.0.21` | +4.1 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.17.0` -> `1.0.18.0` | 0 B |
| apk | `com.miui.accessibility` | updated | `V0.3.1.00.GL` -> `V0.3.2.00.GL` | +1 B |
| apk | `com.miui.aod` | updated | `RELEASE-2130.0.0.0-08121540` -> `RELEASE-2132.0.0.0-11040945` | +8.0 KiB |
| apk | `com.miui.backup` | updated | `6.5.2.6` -> `6.5.3.0` | +44.0 KiB |
| apk | `com.miui.cit` | updated | `0.6.8` -> `0.8.1` | +55.6 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.15.5` -> `1.12.1.6.15.6` | +12.3 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.2.40` -> `1.12.0.2.70` | +168.0 KiB |
| apk | `com.miui.compass` | updated | `15.0.21.0` -> `15.0.23.0` | 0 B |
| apk | `com.miui.gallery` | updated | `3.7.2.2-global` -> `3.7.2.5-global` | +84.2 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.0.30` -> `1.12.0.0.40` | 0 B |
| apk | `com.miui.notes` | updated | `7.7.7` -> `7.8.4` | -1.06 MiB |
| apk | `com.miui.qr` | updated | `2024_08_08_02_39` -> `2024_11_14_17_12` | +3 B |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.113-06271450` -> `RELEASE-1.4.122-10151355` | +12.2 KiB |
| apk | `com.miui.securitycenter` | updated | `9.3.3-241015.1.1` -> `9.5.1-241112.1.1` | +12.0 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +208.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.externalstorage` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk` | updated | `14` -> `14` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +8.4 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +108.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.wdstechnology.android.kryten` | updated | `1.0.0` -> `1.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 1 symbol ABI changed, 19 rebuilt)</summary>

- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: +exports (1): `_ZN16RtmCatController16handleSimRefreshERKN7android2spI10RfxMessageEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 4 | 145 | 0 |
| `odm` | 0 | 0 | 19 | 1034 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 109 | 1547 | 80 |
| `system` | 0 | 0 | 271 | 2787 | 251 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 6 | 0 | 120 | 1531 | 107 |
| `vendor` | 0 | 0 | 28 | 5996 | 0 |
| `vendor_dlkm` | 0 | 0 | 239 | 10 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
