# Firmware Diff: `OS1.0.3.0.UNETWXM` -> `OS1.0.5.0.UNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.3.0.UNETWXM` | `OS1.0.5.0.UNETWXM` |
| Build Date | 2024-09-20 | 2024-10-31 |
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
| APKs added / removed / updated | +0 / -0 / ~47 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +8 / -8 / ~661 (13213 unchanged, 448 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~7 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~11 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 11 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/arm_dsu_pmu.ko`
- Changed: `vendor_boot/lib/modules/drm_dma_helper.ko`
- Changed: `vendor_boot/lib/modules/mediatek-drm.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml-mt6897.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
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
-ro.bootimage.build.date=Fri Sep 20 10:54:11 UTC 2024
-ro.bootimage.build.date.utc=1726829651
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys
+ro.bootimage.build.date=Thu Oct 31 13:44:45 UTC 2024
+ro.bootimage.build.date.utc=1730382285
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.3.0.UNETWXM
+ro.bootimage.build.version.incremental=V816.0.5.0.UNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `2174aa6cd376` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `18af6dfb422b` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `9e41ed195663` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `02cc09363444` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `dfb087535fca` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `2593b6a635cc` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `bf1d4d426009` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `d375b548e232` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `ef6c2b175a5e` | - |
| `images/crclist.txt` | changed | 580 B | 575 B | -5 B | `77c358fca4cf` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `eeb8af5d3a9b` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `f552a67521f2` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `03c52b47d3f5` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `69215c1c6149` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `26aefcf192b4` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `ce6ebdff2aa6` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `bbb2cdd96e70` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `5326664e2acb` | `b2c0c7d76_202409201059` -> `b2c0c7d76_202410311349` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `51ff243cb46a` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `102e4892a7dd` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `d561c5adb02c` | - |
| `images/modem.img` | changed | 87.28 MiB | 87.30 MiB | +14.4 KiB | `6b809d8afe05` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `9b8019045b63` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a26b6c0c55e7` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `90768738ceb1` | `20240920-105902` -> `20241031-134916` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `b385e9da78b1` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `19181967e9c9` | - |
| `images/sparsecrclist.txt` | changed | 727 B | 727 B | 0 B | `18085aee103c` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `0484ee7d7d19` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `a04f7fefbb5e` | - |
| `images/super.img` | changed | 6.97 GiB | 6.99 GiB | +16.36 MiB | `f8b54faf7ed7` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2e07faac99fd` | - |
| `images/userdata.img` | changed | 689.81 MiB | 689.81 MiB | 0 B | `72c1977ceba5` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `733f572534ae` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c4a65f20edae` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9a9fd38775fb` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `5adb761013ec` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `0ebbf82415a4` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `f84b5a2bb479` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xacfcf31f
-init_boot_a 0x8b48cef6
-mcupm_a 0x5e2ee708
-mcf_ota_a 0x57772993
-gz_a 0x228fe0cb
-spmfw_a 0x6cb8cb7c
-mvpu_algo_a 0xf4ef4258
-pi_img_a 0xe9be40a2
-connsys_bt_a 0xee6e0f7
-connsys_gnss_a 0x8419ddcf
-vbmeta_vendor_a 0x7c09f8bd
-connsys_wifi_a 0xb7934d00
-preloader2 0x630578dd
-dtbo_a 0x419ca7b7
-gpueb_a 0xe49a5fe8
-vbmeta_a 0xeae1553d
-scp_a 0xce5c7b5f
-boot_a 0x9b82beb8
-preloader1 0x630578dd
-lk_a 0x179f170e
-ccu_a 0xd862431b
-vcp_a 0x29ecc086
-apusys_a 0xefcb76c2
-dpm_a 0x6d0e4083
-sspm_a 0x8bf6a76f
-tee_a 0xb92b71fe
-vbmeta_system_a 0x217fd727
-logo_a 0x1aea68e9
+vendor_boot_a 0x6b3ec06e
+init_boot_a 0x838ab19
+mcupm_a 0x79bc46d
+mcf_ota_a 0x42dc8629
+gz_a 0xeec81732
+spmfw_a 0xca396e6f
+mvpu_algo_a 0x7b104140
+pi_img_a 0xbfcd11c9
+connsys_bt_a 0x47ca603e
+connsys_gnss_a 0xd1357444
+vbmeta_vendor_a 0xf0fc4a7
+connsys_wifi_a 0x2f44de2d
+preloader2 0x812eae8b
+dtbo_a 0x95fbea6e
+gpueb_a 0x1757f6b9
+vbmeta_a 0xdd143e7a
+scp_a 0x8489d613
+boot_a 0xf25beffa
+preloader1 0x812eae8b
+lk_a 0x809a2c0d
+ccu_a 0x43d391e2
+vcp_a 0x3408521
+apusys_a 0x4796f8f4
+dpm_a 0x212dd7b0
+sspm_a 0xf95edd
+tee_a 0x6ee62ad7
+vbmeta_system_a 0x6a7699e7
+logo_a 0x61cddde8
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 57 0xfc39ad88 0x9ef6c783 0x816fba2e 0xf0837094 0x1fc3ba5f 0x68e756d9 0x3914bd66 0x4371a37d 0x18a10d79 0x4cf022a1 0xf457e8a1 0x87b20254 0x591d6a27 0x5ddd6635 0x293dc858 0x65f4a9b4 0x13e58219 0xbe625bd5 0xf9574055 0xd5248c6f 0x7240fd59 0xdb3cb40b 0x31ffcd32 0xf2ba8216 0x81fd9d07 0x97faa9ab 0x789121ec 0x5f9bb17a 0x3d6d7e3d 0xf1a241d3 0x9de93959 0x326ca104 0x83cc752d 0x388f998a 0x842bc6d0 0x975d3d53 0xfca4d07e 0xf5272404 0x26a09709 0x5973f42a 0xc202d97b 0xcf001779 0x9c853ac 0xbaf45fea 0xbcf4ff11 0x30cc8649 0xaefa2dda 0x79e36ca9 0xcb73e32f 0xfed937fd 0xc09f6ce2 0x67d8ce4c 0x2c1d0a5e 0x617e95fc 0xc6b44b1a 0xed794067 0x474d8c2e
-userdata 6 0x6a3e24e4 0xa1d9711f 0xe93ef3d0 0x3aba0c83 0xcd4679ba 0x3159e1e6
+super 57 0xd2059f6c 0x96d36285 0xac367bad 0x499abe55 0xb29fb470 0x26633f5b 0xee15a432 0x1ee9877d 0x215a1dc5 0x75bb4b25 0x207e04ea 0x2ad166cf 0x3c55af19 0x16255402 0x99fd7c66 0x1a5d912c 0x62af0114 0xf3b88ce3 0x29190a1e 0x9fd3d36f 0xa6529ce9 0x170325a7 0xbc48d709 0xa34cb24 0x1332e89b 0x30338e21 0x1dc8a363 0xfc1e201d 0xa1e812f6 0xc032e04f 0x3f9e106c 0x694b3059 0x8076df40 0x2adbf17c 0x89e8a8f2 0x200b8b6a 0x97c9bfae 0x807dac2c 0x9b010557 0x3209b2b4 0x5a2aaf0e 0x2ee1282d 0xdf11557a 0x4b5c3e8d 0x5ecfe1d9 0x1f3ed197 0x8995845f 0xead9593f 0x92adeaca 0xaf76b87d 0xce70b7e6 0x346a55d0 0x4fba1207 0x8bc9f64c 0xd0bd6fb4 0x2ca58446 0x99135db4
+userdata 6 0x71d1e20a 0xf1282a10 0xe9201a7e 0xe6c26bff 0xcd4679ba 0x284a372e
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 616.52 MiB | 617.86 MiB | +1.33 MiB | 115 -> 115 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.75 GiB | 2.76 GiB | +14.95 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.60 MiB | 664.65 MiB | +48.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.95 MiB | 521.02 MiB | +68.0 KiB | 1651 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +8.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.00 MiB | 17.01 MiB | +16.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.3.0.UNETWXM` | `OS1.0.5.0.UNETWXM` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202406` | `14_202408` |
| `system` | `ro.build.version.security_patch` | changed | `2024-09-01` | `2024-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-08-01` | `2024-10-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Sep 20 10:54:11 UTC 2024` | `Thu Oct 31 13:44:45 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1726829651` | `1730382285` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Sep 20 10:54:11 UTC 2024` | `Thu Oct 31 13:44:45 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1726829651` | `1730382285` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `product` | `ro.product.build.date` | `Fri Sep 20 10:56:07 UTC 2024` | `Thu Oct 31 13:44:05 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1726829767` | `1730382245` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `system` | `ro.build.date` | `Fri Sep 20 10:56:05 UTC 2024` | `Thu Oct 31 13:44:04 UTC 2024` |
| `system` | `ro.build.date.utc` | `1726829765` | `1730382244` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.3.0.UNETWXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.5.0.UNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-219118-kbf63-gcns9-8ldfb` | `pangu-build-component-system-296816-3fp98-qwbmn-svvxf` |
| `system` | `ro.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `system` | `ro.system.build.date` | `Fri Sep 20 10:56:05 UTC 2024` | `Thu Oct 31 13:44:04 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1726829765` | `1730382244` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Sep 20 10:54:11 UTC 2024` | `Thu Oct 31 13:44:45 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1726829651` | `1730382285` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Sep 20 10:56:05 UTC 2024` | `Thu Oct 31 13:44:04 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1726829765` | `1730382244` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Sep 20 10:54:11 UTC 2024` | `Thu Oct 31 13:44:45 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1726829651` | `1730382285` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Sep 20 10:54:11 UTC 2024` | `Thu Oct 31 13:44:45 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1726829651` | `1730382285` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Sep 20 10:56:05 UTC 2024` | `Thu Oct 31 13:44:04 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1726829765` | `1730382244` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETWXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETWXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNETWXM` | `V816.0.5.0.UNETWXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~50)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342112000` -> `342410000` | +60.0 KiB |
| apk | `com.android.contacts` | updated | `15.6.0.6` -> `15.6.0.7` | +3 B |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.6.6R` -> `6.8.4R` | -2.38 MiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.626720042` -> `1.0.667532867` | +262.5 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.4-gn` -> `14.17.0.3-gn` | +6.29 MiB |
| apk | `com.xiaomi.calendar` | updated | `15.2.1` -> `15.2.3` | -131.7 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.7` -> `13.2204.8` | -863.4 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.deskclock` | updated | `15.31.0` -> `15.36.0` | +16.2 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.thememanager` | updated | `2.3.7.16-global` -> `2.6.1.19-global` | +93.7 KiB |
| apk | `com.android.updater` | updated | `8.5.9` -> `8.6.4` | +20.1 KiB |
| apk | `com.google.android.apps.turbo` | updated | `1.26.0.539008430.release` -> `1.27.0.633116649.android` | +1.05 MiB |
| apk | `com.google.android.configupdater` | updated | `14-11666125` -> `14-11896256` | 0 B |
| apk | `com.google.android.gms` | updated | `24.15.18 (190400-627556096)` -> `24.28.35 (190400-657754416)` | +9.46 MiB |
| apk | `com.google.android.partnersetup` | updated | `100.625721766` -> `100.642292252` | +8.2 KiB |
| apk | `com.google.android.syncadapters.calendar` | updated | `2022.30.2-463576837-release` -> `2024.14.0-622676295-release` | +512.8 KiB |
| apk | `com.google.android.youtube` | updated | `19.17.34` -> `19.20.33` | +8.34 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-230637` -> `V1-230648` | +268.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.15` -> `3.1.0.20` | 0 B |
| apk | `com.mi.healthglobal` | updated | `1.0.17.0` -> `1.0.18.0` | 0 B |
| apk | `com.miui.accessibility` | updated | `V0.3.1.00.GL` -> `V0.3.2.00.GL` | +1 B |
| apk | `com.miui.backup` | updated | `6.5.2.6` -> `6.5.3.0` | +44.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8358-09141131` -> `RELEASE-4.39.14.8360-10111041` | -4.0 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.0.30` -> `1.12.0.0.35` | 0 B |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | -1.4 KiB |
| apk | `com.miui.miwallpaper` | updated | `3.5.0-ALPHA-09121409` -> `3.5.1-ALPHA-10141444` | -148 B |
| apk | `com.miui.notes` | updated | `7.5.9` -> `7.7.7` | -204.1 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.75-240801.1.1` -> `9.11.77-241015.1.1` | +102.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.5-240830.1.1` -> `9.3.4-241022.1.1` | +569.2 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +148.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `miui.systemui.plugin` | updated | `15.0.4.25.0` -> `15.0.4.54.0` | +156.4 KiB |
| apk | `com.android.htmlviewer` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `14` -> `14` | +52.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk` | updated | `14` -> `14` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +17.1 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +112.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.wdstechnology.android.kryten` | updated | `1.0.0` -> `1.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 2 symbol ABI changed, 26 rebuilt)</summary>

- Dependencies changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +libmtkcam.atmseventmgr.so
- Symbols changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +imports (2): `_ZN5NSCam12ATMsEventMgr11getInstanceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_devicemgr.so`: +imports (1): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`; -imports (1): `strcmp`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 2 | 8 | 105 | 0 |
| `odm` | 0 | 0 | 97 | 956 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 116 | 1540 | 82 |
| `system` | 6 | 6 | 280 | 2772 | 261 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 119 | 1532 | 105 |
| `vendor` | 0 | 0 | 32 | 5992 | 0 |
| `vendor_dlkm` | 0 | 0 | 7 | 242 | 0 |
