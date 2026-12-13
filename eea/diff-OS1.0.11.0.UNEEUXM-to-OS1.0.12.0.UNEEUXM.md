# Firmware Diff: `OS1.0.11.0.UNEEUXM` -> `OS1.0.12.0.UNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.11.0.UNEEUXM` | `OS1.0.12.0.UNEEUXM` |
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
| APKs added / removed / updated | +1 / -0 / ~43 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +6 / -0 / ~850 (13213 unchanged, 441 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Fri Oct 18 12:39:33 UTC 2024
-ro.bootimage.build.date.utc=1729255173
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys
+ro.bootimage.build.date=Fri Nov 15 11:50:07 UTC 2024
+ro.bootimage.build.date.utc=1731671407
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.11.0.UNEEUXM
+ro.bootimage.build.version.incremental=V816.0.12.0.UNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `aa12904a90d7` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b92bb8875fe9` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `e3f04cf32fcc` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `242caa94e51f` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `46ba441d8965` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `2de110302722` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `a60d2ddce8bb` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `e360a438d008` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `59cb57c54de3` | - |
| `images/crclist.txt` | changed | 578 B | 581 B | +3 B | `4f4cb89be483` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `b140333ab824` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `6c947883141b` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `b5568e466b8f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `2ef447278cab` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `32c10ec68eb8` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `46540ebb1d2d` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `d844927ac39d` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `4df7f293b6d7` | `b2c0c7d76_202410181244` -> `b2c0c7d76_202411151154` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `9538227b8bc3` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `4246c16f4bdf` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `4f2d6d4073fe` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.27 MiB | -23.0 KiB | `a733c08ded80` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `a31ddc12db3f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `0f5fdc3e9801` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `017c4f969bd6` | `20241018-124422` -> `20241115-115446` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `b8a775457bfb` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `c0745674ff9b` | - |
| `images/sparsecrclist.txt` | changed | 790 B | 767 B | -23 B | `1c53a21929ba` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `2444448e1747` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `51622ffb5c45` | - |
| `images/super.img` | changed | 7.28 GiB | 7.32 GiB | +38.75 MiB | `e5bb456d5fe0` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `9ca64cfb2ef9` | - |
| `images/userdata.img` | changed | 1.22 GiB | 926.50 MiB | -324.95 MiB | `c6de5b2a2bb9` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `f20ce5ad9f40` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `deb438b57a82` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `06cc56c41067` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `173366e9fd99` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `4d1bf0785c1d` | - |
| `misc.txt` | changed | 157 B | 157 B | 0 B | `f8f104571655` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x8c017c7
-init_boot_a 0x4e19ead9
-mcupm_a 0x51eeebe8
-mcf_ota_a 0x1df91169
-gz_a 0x7458991
-spmfw_a 0x3f174cc4
-mvpu_algo_a 0xf97405e4
-pi_img_a 0x672fe410
-connsys_bt_a 0xbce55c1b
-connsys_gnss_a 0x67502ee8
-vbmeta_vendor_a 0x1f6b3cec
-connsys_wifi_a 0x2dab92ee
-preloader2 0xe7e5062a
-dtbo_a 0xae09acea
-gpueb_a 0x7132747e
-vbmeta_a 0x1f4e6d56
-scp_a 0xd3f5928d
-boot_a 0x3091aec7
-preloader1 0xe7e5062a
-lk_a 0xdb3e70a7
-ccu_a 0xafb5f4f2
-vcp_a 0x5aa9d43d
-apusys_a 0x174694ad
-dpm_a 0xe46c666b
-sspm_a 0xccf6138b
-tee_a 0xd95d864
-vbmeta_system_a 0x8b83bf76
-logo_a 0x8bc482f8
+vendor_boot_a 0x38ac425f
+init_boot_a 0xbf167f58
+mcupm_a 0xf1c822cb
+mcf_ota_a 0x6e04aa30
+gz_a 0xe2e627d0
+spmfw_a 0xf1c22568
+mvpu_algo_a 0x86dce497
+pi_img_a 0xb4ee8f79
+connsys_bt_a 0x99475fe7
+connsys_gnss_a 0xc1ad0575
+vbmeta_vendor_a 0x3ab20fbc
+connsys_wifi_a 0x8d55436c
+preloader2 0x2254a468
+dtbo_a 0xc4f3cd98
+gpueb_a 0x1e8e4eac
+vbmeta_a 0x94084d55
+scp_a 0xc0b62901
+boot_a 0x776807fc
+preloader1 0x2254a468
+lk_a 0x11fb20cc
+ccu_a 0x56b55eb4
+vcp_a 0x7c603686
+apusys_a 0xd6cda190
+dpm_a 0xd9a18386
+sspm_a 0x32664021
+tee_a 0xab1c4d30
+vbmeta_system_a 0xd727cb27
+logo_a 0xf26b2ce1
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 59 0xdf7a248b 0x96d36285 0x4125761c 0x499abe55 0xb29fb470 0x26633f5b 0xfbc5e308 0xb0b9bb67 0xc8dbec5b 0xa63513b9 0x22ee41f 0x52f6373c 0x48015347 0xcc4b9f4c 0xc5451a7f 0x12be35c7 0x6aa16d4e 0x40abb03c 0xb29de8e1 0x4cc4a0b2 0x846b1082 0x8bfb1827 0x19ab5793 0xa6e7ed62 0xcac27106 0xa6346658 0x5e0f18d5 0x61e9812e 0x43bf833d 0x5444cc9e 0x55478426 0xc9c32215 0x6a9d5316 0x1139e665 0x35019d66 0x17607f8e 0x6bd1ee96 0x9f217702 0x326eaeae 0xe4425bf3 0xa7bfa200 0xaa99a037 0x314f0349 0x84b8e8c4 0x973caa8e 0x535875d 0xc6d70642 0x58842ec 0xe6f58e73 0x482dea0f 0x517d7056 0x71479031 0x9c31aa90 0x8489a08b 0xb051a5c8 0xe722a788 0xfb97e50d 0x82d54901 0xd7c0d035
-userdata 10 0xc3f5739 0x10e4db85 0x881a08db 0xb924fa1c 0x10927b4 0x548176c0 0xaf08e45c 0xcc0656cc 0xb82d75a3 0x874dbf94
+super 59 0x89686cf5 0x96d36285 0x29a1df2e 0x499abe55 0xb29fb470 0x26633f5b 0xb515d112 0xdd927a40 0xe25df376 0x33aae546 0x5b856e6e 0x598147d2 0x17221249 0x39da73d4 0x95152c0 0xa14828cc 0x3f7baff9 0x4ad75460 0xee067364 0x54334b3b 0x327f8f74 0xd2c3864c 0x69a853c3 0x58e1391f 0xc731fc96 0xddf391bc 0xc2567418 0x20a10190 0x86d4376a 0x3d0c2c93 0x7528df58 0xabece5e1 0x426edf51 0x627368c5 0xf5df4604 0xa64b6533 0xbc08ee2a 0x13df1c21 0x879841 0x1232d2d5 0x49397df2 0x6960ce7 0x70535093 0x339152ae 0x6d19d635 0x9d2ebc50 0x47672e47 0x4465e3b5 0xe86637c 0xff80112b 0xac752524 0x18f7018d 0xa6922a9b 0xcebb5c27 0x95a0e519 0x8e807d5d 0x5a95431f 0xffce96b4 0x69229582
+userdata 8 0x2f3eda72 0xb45cbc27 0x6f51abeb 0xfd95f266 0x3e09cd6d 0xf10a45c3 0x6c164718 0x16bdb21c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 687.43 MiB | 687.62 MiB | +192.0 KiB | 143 -> 143 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.98 GiB | 3.02 GiB | +38.59 MiB | 1796 -> 1796 |
| `system` | `main_a` | resized | 664.63 MiB | 664.64 MiB | +12.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.10 MiB | -20.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 526.80 MiB | 526.92 MiB | +120.0 KiB | 1664 -> 1670 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.02 MiB | 16.99 MiB | -24.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.11.0.UNEEUXM` | `OS1.0.12.0.UNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `05` | `06` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-10-01` | `2024-11-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Oct 18 12:39:33 UTC 2024` | `Fri Nov 15 11:50:07 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1729255173` | `1731671407` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Oct 18 12:39:33 UTC 2024` | `Fri Nov 15 11:50:07 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1729255173` | `1731671407` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `product` | `ro.product.build.date` | `Fri Oct 18 12:40:29 UTC 2024` | `Fri Nov 15 11:52:05 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1729255229` | `1731671525` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `system` | `ro.build.date` | `Fri Oct 18 12:40:27 UTC 2024` | `Fri Nov 15 11:52:02 UTC 2024` |
| `system` | `ro.build.date.utc` | `1729255227` | `1731671522` |
| `system` | `ro.build.description` | `missi_phone_eea_only64-user 14 UP1A.231005.007 V816.0.11.0.UNEEUXM release-keys` | `missi_phone_eea_only64-user 14 UP1A.231005.007 V816.0.12.0.UNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-271861-r6qmf-jp007-wf684` | `pangu-build-component-system-376605-fdvbv-hrc7c-zm24h` |
| `system` | `ro.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `system` | `ro.system.build.date` | `Fri Oct 18 12:40:27 UTC 2024` | `Fri Nov 15 11:52:02 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1729255227` | `1731671522` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Oct 18 12:39:33 UTC 2024` | `Fri Nov 15 11:50:07 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1729255173` | `1731671407` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Oct 18 12:40:27 UTC 2024` | `Fri Nov 15 11:52:02 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1729255227` | `1731671522` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Oct 18 12:39:33 UTC 2024` | `Fri Nov 15 11:50:07 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1729255173` | `1731671407` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Oct 18 12:39:33 UTC 2024` | `Fri Nov 15 11:50:07 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1729255173` | `1731671407` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Oct 18 12:40:27 UTC 2024` | `Fri Nov 15 11:52:02 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1729255227` | `1731671522` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.11.0.UNEEUXM` | `V816.0.12.0.UNEEUXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~46)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.touchservice` | added | `14` | +48.4 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342112000` -> `342410000` | +60.0 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.6` -> `3.6.7.9` | +395.9 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.chrome` | updated | `126.0.6478.71` -> `128.0.6613.127` | +898.6 KiB |
| apk | `com.android.nfc` | updated | `14` -> `14` | -40 B |
| apk | `com.android.thememanager` | updated | `2.6.1.18-global` -> `2.6.2.10-global` | +1.93 MiB |
| apk | `com.dti.bouyguestelecom` | updated | `9.6.003-6484` -> `10.3.042-6642` | +8.10 MiB |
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
| apk | `com.orange.update` | updated | `6.2.0` -> `6.2.2.1` | +16.6 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.8` -> `13.2204.10` | +1.03 MiB |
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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 1 symbol ABI changed, 12 rebuilt)</summary>

- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: +exports (1): `_ZN16RtmCatController16handleSimRefreshERKN7android2spI10RfxMessageEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 2 | 141 | 0 |
| `odm` | 0 | 0 | 19 | 1034 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 114 | 1682 | 82 |
| `system` | 0 | 0 | 271 | 2787 | 251 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 6 | 0 | 121 | 1543 | 108 |
| `vendor` | 0 | 0 | 21 | 6003 | 0 |
| `vendor_dlkm` | 0 | 0 | 239 | 10 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
