# Firmware Diff: `OS1.0.3.0.UNERUXM` -> `OS1.0.6.0.UNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.3.0.UNERUXM` | `OS1.0.6.0.UNERUXM` |
| Build Date | 2024-09-20 | 2024-11-25 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-09-01 | 2024-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 7 functional (43 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -1 / ~65 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +12 / -8 / ~995 (12874 unchanged, 461 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Fri Sep 20 11:00:35 UTC 2024
-ro.bootimage.build.date.utc=1726830035
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys
+ro.bootimage.build.date=Mon Nov 25 12:30:13 UTC 2024
+ro.bootimage.build.date.utc=1732537813
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.3.0.UNERUXM
+ro.bootimage.build.version.incremental=V816.0.6.0.UNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `eb1adde01b87` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `62361d644520` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `7e35ba55cdb8` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `40aacc02b367` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `4ddb713062f8` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `4cf6c2deda94` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `7120f668e3b4` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `dbde971d6974` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `16e513d1b64a` | - |
| `images/crclist.txt` | changed | 580 B | 581 B | +1 B | `41a063b36c85` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `88c4716dc057` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1a937bcec133` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `e6d0fde7ad43` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `34aae98db63a` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `470444f0b6a6` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `61ad8020992b` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `69dcfe204433` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `fe294732c5de` | `b2c0c7d76_202409201105` -> `b2c0c7d76_202411251234` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `f3e2ef79240b` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `e88ac6f32668` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `9a85668a2369` | - |
| `images/modem.img` | changed | 87.27 MiB | 87.28 MiB | +1.4 KiB | `43d378f12ed1` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `45a76fc12afc` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `6aff5456a102` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `ebc249702895` | `20240920-110530` -> `20241125-123453` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `a6700092fa29` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `96931083eeed` | - |
| `images/sparsecrclist.txt` | changed | 789 B | 780 B | -9 B | `9c4a7d2b9e66` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `029ac5b2449f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `9256d27be0d8` | - |
| `images/super.img` | changed | 7.01 GiB | 7.06 GiB | +49.07 MiB | `23ca59f2300f` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `b7e5d00888a6` | - |
| `images/userdata.img` | changed | 1.43 GiB | 1.25 GiB | -178.52 MiB | `1413b2c36527` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `09806ec37d31` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `5f48e4829b21` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0b7a12282ee5` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `d83696818a5f` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `00dd162986b1` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `afb5d94f954f` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xdcf4761
-init_boot_a 0xfb0fd9c8
-mcupm_a 0x4ecedc16
-mcf_ota_a 0xc6f89811
-gz_a 0xc723e737
-spmfw_a 0x38b6f005
-mvpu_algo_a 0x5ffcb7b9
-pi_img_a 0xe8447dac
-connsys_bt_a 0x94463922
-connsys_gnss_a 0x5d727a46
-vbmeta_vendor_a 0x735a20c8
-connsys_wifi_a 0xc7f65a80
-preloader2 0xbebf248e
-dtbo_a 0x80c012ef
-gpueb_a 0x3a3f26f8
-vbmeta_a 0x61688bed
-scp_a 0xf6ed9c6d
-boot_a 0xfc41c606
-preloader1 0xbebf248e
-lk_a 0x58fcff61
-ccu_a 0xdd811a45
-vcp_a 0xf38660fb
-apusys_a 0x29a6889d
-dpm_a 0x22466949
-sspm_a 0xaed5ee78
-tee_a 0xf073cfce
-vbmeta_system_a 0x1b94a16e
-logo_a 0x3a36676a
+vendor_boot_a 0xcd82e237
+init_boot_a 0x8c319e4e
+mcupm_a 0xbe160c9b
+mcf_ota_a 0x91aeadb1
+gz_a 0xc18d740e
+spmfw_a 0xe9b47842
+mvpu_algo_a 0xdd5b8d99
+pi_img_a 0x49cf3953
+connsys_bt_a 0xe527300d
+connsys_gnss_a 0x46b4bb6d
+vbmeta_vendor_a 0xbe81cfe0
+connsys_wifi_a 0x1efdc2b8
+preloader2 0xdc37dce9
+dtbo_a 0xc9c2d4f9
+gpueb_a 0x422b00d0
+vbmeta_a 0x72f68aee
+scp_a 0x4cfe71c3
+boot_a 0x3c8b93b8
+preloader1 0xdc37dce9
+lk_a 0x3c8c8c17
+ccu_a 0xa417a24f
+vcp_a 0x7c5f88b7
+apusys_a 0xb8c78be5
+dpm_a 0xe4b42646
+sspm_a 0x400ae1ba
+tee_a 0x40cd9f8d
+vbmeta_system_a 0x10435dab
+logo_a 0xc54ed33a
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 57 0xd294362f 0x9ef6c783 0x3986481b 0xf0837094 0x1fc3ba5f 0x68e756d9 0x1f20d92 0x72a77725 0xbde3e7dd 0xaf3d58b1 0xf457e8a1 0x95fe9dcf 0xc23f0029 0xa531f737 0x293dc858 0xbd54342 0x37bd6849 0x75c10c2c 0xa9857659 0x808a1433 0x72a93e7e 0xa19cee 0x4b0fa1ea 0x81ce5fce 0x6e3167fe 0xab057afe 0xb176e94c 0xa450ec7 0x752cedf6 0xb0b9e090 0x3fe083d8 0xc5cbdfcb 0xa589ea90 0xeb4d0658 0xb46c0b2 0xd948723e 0xabcd7bfa 0x4301d957 0xd1837d8d 0x35ce3543 0xed4cde76 0xdb649190 0x3820397c 0x60c583b3 0x159f14c9 0x879ddcd8 0xd8c7bb58 0x8e31194f 0xa73d0e03 0xd3c97953 0xca725b25 0x3b728c93 0x55b8474f 0x9e457daf 0x6f118f6b 0x5765c56d 0x9bbcd3e1
-userdata 12 0x7bc76b66 0x3b8c50ee 0x25990be4 0x8426f6c4 0xb4c26675 0x5449d26f 0xa3f312de 0x45780151 0xd219226b 0x61a830d0 0x438c13a5 0x225ad354
+super 57 0xcda6c7a9 0x96d36285 0x9f56580f 0x3ff8cf9d 0xb29fb470 0x26633f5b 0xc3e63532 0x45430025 0x2e8ac851 0x409a65c 0x14a3e3af 0xdf2afb8 0x21f1bfca 0xfb457153 0xa0b90e54 0x53496896 0xab8a64f8 0x2fd76375 0xd43dcdda 0xa4449ba3 0x8e20d26e 0xfb703199 0x3a7e3ae0 0x706183f9 0x7993240a 0xb4976641 0x9093de32 0x82b850c8 0x82a6d1b2 0x3bb65b95 0x8b37adfb 0xa6df40be 0x8f004c3b 0x7ad97ab5 0xffcf7012 0xc9b6e366 0xddda1ab6 0x2d379258 0x8abe5527 0xdac7b9f2 0xef25133 0x6baefc01 0xd653513a 0xd29367b1 0xe170e523 0xd4361a77 0xaea6c500 0x87a089f3 0xe2b6b80d 0x9b8b23ed 0xb24eab7e 0x5628b857 0x59b66a56 0xf8081b67 0x46927c49 0x1e603658 0xf514968
+userdata 11 0xefe64806 0xfe805012 0x49606bda 0xa404b475 0x3b5322c3 0x56c4faf6 0x5203696a 0x168eace7 0xf2d5106d 0xe689a4d3 0x3d67c028
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 558.61 MiB | 559.18 MiB | +584.0 KiB | 104 -> 102 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.84 GiB | 2.89 GiB | +48.62 MiB | 1662 -> 1662 |
| `system` | `main_a` | resized | 664.60 MiB | 664.64 MiB | +40.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.10 MiB | -20.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.95 MiB | 521.07 MiB | +120.0 KiB | 1651 -> 1657 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +16.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.11 MiB | 16.99 MiB | -124.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.3.0.UNERUXM` | `OS1.0.6.0.UNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `02` | `03` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202406` | `14_202408` |
| `system` | `ro.build.version.security_patch` | changed | `2024-09-01` | `2024-11-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-08-01` | `2024-10-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Sep 20 11:00:35 UTC 2024` | `Mon Nov 25 12:30:13 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1726830035` | `1732537813` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Sep 20 11:00:35 UTC 2024` | `Mon Nov 25 12:30:13 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1726830035` | `1732537813` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `product` | `ro.product.build.date` | `Fri Sep 20 11:01:10 UTC 2024` | `Mon Nov 25 12:31:43 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1726830070` | `1732537903` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_ru/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/missi:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `system` | `ro.build.date` | `Fri Sep 20 11:01:09 UTC 2024` | `Mon Nov 25 12:31:41 UTC 2024` |
| `system` | `ro.build.date.utc` | `1726830069` | `1732537901` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.3.0.UNERUXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.6.0.UNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-219129-gw5vx-n2xbx-sqg9n` | `pangu-build-component-system-342182-lh6p8-gdd02-6nd8m` |
| `system` | `ro.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `system` | `ro.system.build.date` | `Fri Sep 20 11:01:09 UTC 2024` | `Mon Nov 25 12:31:41 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1726830069` | `1732537901` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Sep 20 11:00:35 UTC 2024` | `Mon Nov 25 12:30:13 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1726830035` | `1732537813` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Sep 20 11:01:09 UTC 2024` | `Mon Nov 25 12:31:41 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1726830069` | `1732537901` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Sep 20 11:00:35 UTC 2024` | `Mon Nov 25 12:30:13 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1726830035` | `1732537813` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Sep 20 11:00:35 UTC 2024` | `Mon Nov 25 12:30:13 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1726830035` | `1732537813` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Sep 20 11:01:09 UTC 2024` | `Mon Nov 25 12:31:41 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1726830069` | `1732537901` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNERUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNERUXM` | `V816.0.6.0.UNERUXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -1 / ~68)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.touchservice` | added | `14` | +48.4 KiB |
| apk | `com.google.android.apps.bard` | removed | `1.0.626720042` | -1.68 MiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342112000` -> `342410000` | +60.0 KiB |
| apk | `com.android.contacts` | updated | `15.6.0.6` -> `15.6.0.9` | +8.0 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.6.6R` -> `6.8.4R` | -2.38 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.4-gn` -> `14.17.0.3-gn` | +6.29 MiB |
| apk | `com.xiaomi.calendar` | updated | `15.2.1` -> `15.2.3` | -131.7 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.6` -> `3.6.7.9` | +395.9 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.chrome` | updated | `126.0.6478.71` -> `130.0.6723.86` | +1.93 MiB |
| apk | `com.android.deskclock` | updated | `15.31.0` -> `15.36.0` | +16.2 KiB |
| apk | `com.android.nfc` | updated | `14` -> `14` | -40 B |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.thememanager` | updated | `2.3.7.16-global` -> `2.6.2.10-global` | +2.02 MiB |
| apk | `com.android.updater` | updated | `8.5.9` -> `8.6.4` | +20.1 KiB |
| apk | `com.google.android.apps.turbo` | updated | `1.26.0.539008430.release` -> `1.27.0.633116649.android` | +1.05 MiB |
| apk | `com.google.android.configupdater` | updated | `14-11666125` -> `14-11896256` | 0 B |
| apk | `com.google.android.gms` | updated | `24.15.18 (190400-627556096)` -> `24.28.35 (190400-657754416)` | +9.46 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.26.37.28.arm64` -> `15.40.34.28.arm64` | +1.79 MiB |
| apk | `com.google.android.partnersetup` | updated | `100.625721766` -> `100.642292252` | +8.2 KiB |
| apk | `com.google.android.syncadapters.calendar` | updated | `2022.30.2-463576837-release` -> `2024.14.0-622676295-release` | +512.8 KiB |
| apk | `com.google.android.trichromelibrary` | updated | `126.0.6478.71` -> `130.0.6723.86` | +33.84 MiB |
| apk | `com.google.android.webview` | updated | `126.0.6478.71` -> `130.0.6723.86` | +928.3 KiB |
| apk | `com.google.android.youtube` | updated | `19.17.34` -> `19.20.33` | +8.34 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-230637` -> `V1-230648` | +268.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.15` -> `3.1.0.21` | +4.1 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.17.0` -> `1.0.18.0` | 0 B |
| apk | `com.miui.accessibility` | updated | `V0.3.1.00.GL` -> `V0.3.2.00.GL` | +1 B |
| apk | `com.miui.aod` | updated | `RELEASE-2130.0.0.0-08121540` -> `RELEASE-2132.0.0.0-11040945` | +8.0 KiB |
| apk | `com.miui.backup` | updated | `6.5.2.6` -> `6.5.3.0` | +44.0 KiB |
| apk | `com.miui.cit` | updated | `0.6.8` -> `0.8.1` | +55.6 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.15.5` -> `1.12.1.6.15.6` | +12.3 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.2.40` -> `1.12.0.2.70` | +168.0 KiB |
| apk | `com.miui.compass` | updated | `15.0.21.0` -> `15.0.23.0` | 0 B |
| apk | `com.miui.gallery` | updated | `3.7.2.2-global` -> `3.7.2.5-global` | +84.2 KiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8358-09141131` -> `RELEASE-4.39.14.8360-10111041` | -4.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.20.1-global` -> `1.7.7.21-global` | +63.9 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.0.30` -> `1.12.0.0.40` | 0 B |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | -1.4 KiB |
| apk | `com.miui.miwallpaper` | updated | `3.5.0-ALPHA-09121409` -> `3.5.2-ALPHA-11151734` | -2.2 KiB |
| apk | `com.miui.notes` | updated | `7.5.9` -> `7.8.4` | -1.26 MiB |
| apk | `com.miui.qr` | updated | `2024_08_08_02_39` -> `2024_11_14_17_12` | +3 B |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.113-06271450` -> `RELEASE-1.4.122-10151355` | +12.2 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.75-240801.1.1` -> `9.11.77-241015.1.1` | +102.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.5-240830.1.1` -> `9.5.3-241121.1.1` | +597.2 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +356.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.videoplayer` | updated | `2024081300(MiVideo-GROM)` -> `2024092501(MiVideo-GROM)` | +205.1 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.7` -> `13.2204.10` | +188.4 KiB |
| apk | `miui.systemui.plugin` | updated | `15.0.4.25.0` -> `15.0.4.54.0` | +156.4 KiB |
| apk | `com.android.externalstorage` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `14` -> `14` | +52.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk` | updated | `14` -> `14` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +8.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +29.3 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +116.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.wdstechnology.android.kryten` | updated | `1.0.0` -> `1.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 5 symbol ABI changed, 29 rebuilt)</summary>

- Dependencies changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +libmtkcam.atmseventmgr.so
- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +imports (2): `_ZN5NSCam12ATMsEventMgr11getInstanceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_devicemgr.so`: +imports (1): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`; -imports (1): `strcmp`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +exports (2): `VP8LHuffmanTablesAllocate`, `VP8LHuffmanTablesDeallocate`
- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: +exports (1): `_ZN16RtmCatController16handleSimRefreshERKN7android2spI10RfxMessageEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 2 | 8 | 94 | 0 |
| `odm` | 0 | 0 | 98 | 955 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 139 | 1523 | 89 |
| `system` | 6 | 6 | 290 | 2762 | 264 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 6 | 0 | 122 | 1529 | 108 |
| `vendor` | 0 | 0 | 36 | 5988 | 0 |
| `vendor_dlkm` | 0 | 0 | 239 | 10 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
