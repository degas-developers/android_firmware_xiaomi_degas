# Firmware Diff: `OS1.0.10.0.UNEEUXM` -> `OS1.0.11.0.UNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.10.0.UNEEUXM` | `OS1.0.11.0.UNEEUXM` |
| Build Date | 2024-09-10 | 2024-10-18 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-09-01 | 2024-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (43 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -1 / ~99 |
| APEX modules added / removed / updated | +0 / -0 / ~26 |
| Partition filesystem entries | +16 / -12 / ~819 (13228 unchanged, 528 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~10 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~15 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 15 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/drm_dma_helper.ko`
- Changed: `vendor_boot/lib/modules/kfifo_buf.ko`
- Changed: `vendor_boot/lib/modules/mediatek-drm.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml-mt6897.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_boot/lib/modules/pd_cp_manager.ko`
- Changed: `vendor_boot/lib/modules/reboot-mode.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/reboot-mode.ko`
- Changed: `vendor_dlkm/lib/modules/thermal-generic-adc.ko`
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
-ro.bootimage.build.date=Tue Sep 10 13:14:31 UTC 2024
-ro.bootimage.build.date.utc=1725974071
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys
+ro.bootimage.build.date=Fri Oct 18 12:39:33 UTC 2024
+ro.bootimage.build.date.utc=1729255173
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.10.0.UNEEUXM
+ro.bootimage.build.version.incremental=V816.0.11.0.UNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `ba697e3ff2b1` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `7e0008d643e7` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `6e4e0083454c` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `cd3a2b59309c` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `2b4f42dd2e6d` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `d835ce7860b7` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `7f6f65792fc9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `7a3fbd90c07d` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `70afc9e76ba1` | - |
| `images/crclist.txt` | changed | 578 B | 578 B | 0 B | `fff87afcbc71` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `88c82cfc7d4c` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1a773a19260a` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `e6b549b362f0` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `fab241cdb815` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `1c28923a69da` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `0594d12caee2` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `2b3546e0acbd` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `d58e7977a3b8` | `b2c0c7d76_202409101319` -> `b2c0c7d76_202410181244` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d4f0e43762e1` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `3e1e0e9f1866` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `3349128c8cd3` | - |
| `images/modem.img` | changed | 87.28 MiB | 87.30 MiB | +17.4 KiB | `3f60b7179a81` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P22`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P22_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `e36037c78ce5` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `4222c8c6054e` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `16311e05d9f9` | `20240910-131928` -> `20241018-124422` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `8202cd57d0f3` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `6d3926a58e88` | - |
| `images/sparsecrclist.txt` | changed | 791 B | 790 B | -1 B | `9c5b904ce8d3` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `c655ad75e12e` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `548b63d0f905` | - |
| `images/super.img` | changed | 7.25 GiB | 7.28 GiB | +27.86 MiB | `5a3097934b11` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `3742aef60fab` | - |
| `images/userdata.img` | changed | 1.13 GiB | 1.22 GiB | +94.27 MiB | `a3b6d1a590aa` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `8616fd0fb7c2` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9640827f46bb` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `56a5c6c4285c` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `c4005d04875d` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `a6fb5c53ee8a` | - |
| `misc.txt` | changed | 157 B | 157 B | 0 B | `f3b7cd472d9a` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x3407ddad
-init_boot_a 0x35a5160b
-mcupm_a 0xff57fa6a
-mcf_ota_a 0xf5f30665
-gz_a 0x2706e7e5
-spmfw_a 0x68d71952
-mvpu_algo_a 0xe0f20186
-pi_img_a 0xfeff6c8
-connsys_bt_a 0xbaa98706
-connsys_gnss_a 0xa60b1876
-vbmeta_vendor_a 0xbd2c0617
-connsys_wifi_a 0x1cc2a9fa
-preloader2 0xc166b608
-dtbo_a 0xd60f378
-gpueb_a 0xf211948b
-vbmeta_a 0x6a2d2946
-scp_a 0x33625b6
-boot_a 0xe260acdc
-preloader1 0xc166b608
-lk_a 0xc68ec630
-ccu_a 0xcb62f75f
-vcp_a 0x3f95b6a3
-apusys_a 0xed9acd13
-dpm_a 0x822eb40e
-sspm_a 0x56e4bfd2
-tee_a 0xf6de2f60
-vbmeta_system_a 0xda1be696
-logo_a 0x7b4afd20
+vendor_boot_a 0x8c017c7
+init_boot_a 0x4e19ead9
+mcupm_a 0x51eeebe8
+mcf_ota_a 0x1df91169
+gz_a 0x7458991
+spmfw_a 0x3f174cc4
+mvpu_algo_a 0xf97405e4
+pi_img_a 0x672fe410
+connsys_bt_a 0xbce55c1b
+connsys_gnss_a 0x67502ee8
+vbmeta_vendor_a 0x1f6b3cec
+connsys_wifi_a 0x2dab92ee
+preloader2 0xe7e5062a
+dtbo_a 0xae09acea
+gpueb_a 0x7132747e
+vbmeta_a 0x1f4e6d56
+scp_a 0xd3f5928d
+boot_a 0x3091aec7
+preloader1 0xe7e5062a
+lk_a 0xdb3e70a7
+ccu_a 0xafb5f4f2
+vcp_a 0x5aa9d43d
+apusys_a 0x174694ad
+dpm_a 0xe46c666b
+sspm_a 0xccf6138b
+tee_a 0xd95d864
+vbmeta_system_a 0x8b83bf76
+logo_a 0x8bc482f8
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 59 0x615c1c0f 0x9ef6c783 0xdae5a47e 0xf0837094 0x1fc3ba5f 0x68e756d9 0xe7443899 0x198e5e48 0x6f42c891 0x4373379a 0xb91c7809 0x4ce78483 0xd87d0955 0xa7b91dfd 0x5c18e092 0x2a2096d5 0x45b75187 0x5895e2d6 0x70820208 0x1c65672e 0x56e6e067 0xbf771758 0x3e710e0d 0xecda2faa 0x3a19d9f8 0xc9944781 0xd8e91973 0x90325814 0xd90b421d 0xde695b9c 0xbb830a40 0xa29b459e 0xf323efb4 0x615b9dec 0x43056201 0x42bbb74e 0x27f3773 0x276300a1 0x6c6478b1 0xd41558d2 0x23eb0181 0xa15632ae 0x38514230 0xd66dd008 0x1965950a 0x9d594343 0x734729d2 0x307bf37 0xd9432bf 0x9ef812ef 0x9f8b3bac 0x52ca41da 0xfba004cf 0x8be8cb07 0x5192247c 0x80f87b72 0x27c5bd9e 0xef487901 0xa9134803
-userdata 10 0x2f9eada5 0x59cbaf4e 0x2110ee51 0x624a6047 0x8eb47f90 0x34a0e545 0xab5f2aaf 0x1f320185 0x2afd05f5 0x296a65f
+super 59 0xdf7a248b 0x96d36285 0x4125761c 0x499abe55 0xb29fb470 0x26633f5b 0xfbc5e308 0xb0b9bb67 0xc8dbec5b 0xa63513b9 0x22ee41f 0x52f6373c 0x48015347 0xcc4b9f4c 0xc5451a7f 0x12be35c7 0x6aa16d4e 0x40abb03c 0xb29de8e1 0x4cc4a0b2 0x846b1082 0x8bfb1827 0x19ab5793 0xa6e7ed62 0xcac27106 0xa6346658 0x5e0f18d5 0x61e9812e 0x43bf833d 0x5444cc9e 0x55478426 0xc9c32215 0x6a9d5316 0x1139e665 0x35019d66 0x17607f8e 0x6bd1ee96 0x9f217702 0x326eaeae 0xe4425bf3 0xa7bfa200 0xaa99a037 0x314f0349 0x84b8e8c4 0x973caa8e 0x535875d 0xc6d70642 0x58842ec 0xe6f58e73 0x482dea0f 0x517d7056 0x71479031 0x9c31aa90 0x8489a08b 0xb051a5c8 0xe722a788 0xfb97e50d 0x82d54901 0xd7c0d035
+userdata 10 0xc3f5739 0x10e4db85 0x881a08db 0xb924fa1c 0x10927b4 0x548176c0 0xaf08e45c 0xcc0656cc 0xb82d75a3 0x874dbf94
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 718.09 MiB | 687.43 MiB | -30.66 MiB | 145 -> 143 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.92 GiB | 2.98 GiB | +58.38 MiB | 1790 -> 1796 |
| `system` | `main_a` | resized | 664.31 MiB | 664.63 MiB | +324.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 526.73 MiB | 526.80 MiB | +72.0 KiB | 1664 -> 1664 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.08 MiB | 17.02 MiB | -68.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.10.0.UNEEUXM` | `OS1.0.11.0.UNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `04` | `05` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202406` | `14_202408` |
| `system` | `ro.build.version.security_patch` | changed | `2024-09-01` | `2024-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-08-01` | `2024-10-01` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:39:33 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1725974071` | `1729255173` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:39:33 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1725974071` | `1729255173` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `product` | `ro.product.build.date` | `Tue Sep 10 13:14:34 UTC 2024` | `Fri Oct 18 12:40:29 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1725974074` | `1729255229` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_eea/missi:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `system` | `ro.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:40:27 UTC 2024` |
| `system` | `ro.build.date.utc` | `1725974071` | `1729255227` |
| `system` | `ro.build.description` | `missi_phone_eea_only64-user 14 UP1A.231005.007 V816.0.10.0.UNEEUXM release-keys` | `missi_phone_eea_only64-user 14 UP1A.231005.007 V816.0.11.0.UNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-336292-8rchl-2l4bx-5r5mh` | `pangu-build-component-system-271861-r6qmf-jp007-wf684` |
| `system` | `ro.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `system` | `ro.system.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:40:27 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1725974071` | `1729255227` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:39:33 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1725974071` | `1729255173` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:40:27 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1725974071` | `1729255227` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:39:33 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1725974071` | `1729255173` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:39:33 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1725974071` | `1729255173` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Tue Sep 10 13:14:31 UTC 2024` | `Fri Oct 18 12:40:27 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1725974071` | `1729255227` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.10.0.UNEEUXM:user/release-keys` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.11.0.UNEEUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.10.0.UNEEUXM` | `V816.0.11.0.UNEEUXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -1 / ~125)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.aiasst.vision` | added (moved from `mi_ext`) | `2.0.3` | +46.17 MiB |
| apk | `com.xiaomi.aiasst.vision` | removed (moved to `product`) | `2.0.3` | -38.82 MiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.adbd` | updated | `341520010` -> `341520010` | 0 B |
| apex | `com.google.android.adservices` | updated | `341720000` -> `341913040` | +104.0 KiB |
| apex | `com.google.android.appsearch` | updated | `341510000` -> `341810000` | +36.0 KiB |
| apex | `com.google.android.art` | updated | `341711000` -> `341913000` | 0 B |
| apex | `com.google.android.cellbroadcast` | updated | `341710000` -> `341810000` | +56.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `341614000` -> `341911000` | 0 B |
| apex | `com.google.android.extservices` | updated | `341716003` -> `341911003` | 0 B |
| apex | `com.google.android.healthfitness` | updated | `341717050` -> `341811030` | +336.0 KiB |
| apex | `com.google.android.ipsec` | updated | `341611000` -> `341611000` | 0 B |
| apex | `com.google.android.media` | updated | `341711000` -> `341917000` | 0 B |
| apex | `com.google.android.media.swcodec` | updated | `341711000` -> `341711000` | 0 B |
| apex | `com.google.android.mediaprovider` | updated | `341713020` -> `341914020` | +32.0 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `341717000` -> `341812000` | +16.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `341710000` -> `341812000` | 0 B |
| apex | `com.google.android.permission` | updated | `341711000` -> `341810000` | +28.0 KiB |
| apex | `com.google.android.resolv` | updated | `341510000` -> `341810000` | 0 B |
| apex | `com.google.android.scheduling` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `341710000` -> `341710000` | 0 B |
| apex | `com.google.android.tethering` | updated | `341712060` -> `341810050` | +128.0 KiB |
| apex | `com.google.android.tzdata5` | updated | `341510070` -> `341510070` | 0 B |
| apex | `com.google.android.wifi` | updated | `341711020` -> `341810030` | +8.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `341738000` -> `341919000` | +52.0 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.6.6R` -> `6.8.4R` | -2.38 MiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.626720042` -> `1.0.667532867` | +262.5 KiB |
| apk | `com.google.android.contacts` | updated | `4.22.37.586680692` -> `4.39.53.668481974` | +1.16 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.4-gn` -> `14.17.0.3-gn` | +6.29 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.23.2.3` -> `13.24.6` | +884.1 KiB |
| apk | `com.miui.euicc` | updated | `2.1.4` -> `2.1.7` | +276.1 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.deskclock` | updated | `15.31.0` -> `15.36.0` | +16.2 KiB |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.thememanager` | updated | `2.3.7.16-global` -> `2.6.1.18-global` | +93.7 KiB |
| apk | `com.android.updater` | updated | `8.5.9` -> `8.6.4` | +20.1 KiB |
| apk | `com.dti.telefonica` | updated | `21.0.5-151` -> `21.1.0-190` | +74.9 KiB |
| apk | `com.facebook.appmanager` | updated | `101.0.23` -> `108.0.21` | +109.3 KiB |
| apk | `com.facebook.services` | updated | `101.1.0` -> `108.0.21` | +268.0 KiB |
| apk | `com.facebook.system` | updated | `101.0.23` -> `108.0.21` | -52.0 KiB |
| apk | `com.google.android.apps.turbo` | updated | `1.26.0.539008430.release` -> `1.27.0.633116649.android` | +1.05 MiB |
| apk | `com.google.android.configupdater` | updated | `14-11666125` -> `14-11896256` | 0 B |
| apk | `com.google.android.gms` | updated | `24.15.18 (190400-627556096)` -> `24.28.35 (190400-657754416)` | +9.46 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.07 MiB |
| apk | `com.google.android.partnersetup` | updated | `100.625721766` -> `100.642292252` | +8.2 KiB |
| apk | `com.google.android.syncadapters.calendar` | updated | `2022.30.2-463576837-release` -> `2024.14.0-622676295-release` | +512.8 KiB |
| apk | `com.google.android.youtube` | updated | `19.17.34` -> `19.20.33` | +8.34 MiB |
| apk | `com.google.mainline.adservices` | updated | `2024-05-01 T+` -> `2024-07-01T+` | -1.09 MiB |
| apk | `com.google.mainline.telemetry` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.09 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-230637` -> `V1-230647` | +268.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.11` -> `3.1.0.19` | +12.4 KiB |
| apk | `com.miui.cit` | updated | `0.6.3` -> `0.6.8` | -1.9 KiB |
| apk | `com.miui.gallery` | updated | `3.7.1.12-global` -> `3.7.2.2-global` | +11.80 MiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8355-08291447` -> `RELEASE-4.39.14.8360-10111041` | -4.0 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.58 MiB |
| apk | `com.miui.miwallpaper` | updated | `3.4.8-ALPHA-08261558` -> `3.5.1-ALPHA-10141444` | -692 B |
| apk | `com.miui.notes` | updated | `7.5.9` -> `7.7.7` | -204.1 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.75-240801.1.1` -> `9.11.77-241015.1.1` | +102.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.5-240830.1.1` -> `9.3.3-241015.1.1` | +577.2 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +484.8 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2024081300(MiVideo-GROM)` -> `2024092501(MiVideo-GROM)` | +205.1 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.7` -> `13.2204.8` | -863.4 KiB |
| apk | `miui.systemui.plugin` | updated | `15.0.4.18.0` -> `15.0.4.54.0` | +156.4 KiB |
| apk | `android` | updated | `14` -> `14` | +201 B |
| apk | `com.android.companiondevicemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.htmlviewer` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.managedprovisioning` | updated | `14` -> `14` | 0 B |
| apk | `com.android.mtp` | updated | `14` -> `14` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.downloads` | updated | `22.11.14.105` -> `22.11.14.105` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `14` -> `14` | +52.0 KiB |
| apk | `com.android.providers.settings` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | 0 B |
| apk | `com.android.shell` | updated | `14` -> `14` | 0 B |
| apk | `com.android.soundpicker` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk1.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `14-11275147` -> `14-11275147` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `14-11531109` -> `14-11814667` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-hdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-ldpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-mdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-tvdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxxhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `14-11660417` -> `14-12024689` | +4.0 KiB |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +120.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +25.1 KiB |
| apk | `com.android.storagemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +4.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.mediatek.engineermode` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.location.lppe.main` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `14` -> `14` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 2 symbol ABI changed, 22 rebuilt)</summary>

- Dependencies changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +libmtkcam.atmseventmgr.so
- Symbols changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +imports (2): `_ZN5NSCam12ATMsEventMgr11getInstanceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_devicemgr.so`: +imports (1): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`; -imports (1): `strcmp`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 6 | 7 | 132 | 0 |
| `odm` | 0 | 0 | 97 | 956 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 0 | 130 | 1660 | 85 |
| `system` | 6 | 6 | 410 | 2642 | 327 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 138 | 1526 | 116 |
| `vendor` | 0 | 0 | 27 | 5997 | 0 |
| `vendor_dlkm` | 0 | 0 | 8 | 241 | 0 |
