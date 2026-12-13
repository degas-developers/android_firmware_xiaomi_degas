# Firmware Diff: `OS1.0.2.0.UNETRXM` -> `OS1.0.3.0.UNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.2.0.UNETRXM` | `OS1.0.3.0.UNETRXM` |
| Build Date | 2024-08-20 | 2024-09-20 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-08-01 | 2024-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 7 functional (43 build-metadata props) |
| VINTF HAL changes | 36 |
| APKs added / removed / updated | +4 / -0 / ~109 |
| APEX modules added / removed / updated | +0 / -0 / ~29 |
| Partition filesystem entries | +39 / -8 / ~808 (13040 unchanged, 549 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~9 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~15 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 15 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/bq28z610.ko`
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/drm_dma_helper.ko`
- Changed: `vendor_boot/lib/modules/industrialio-triggered-buffer.ko`
- Changed: `vendor_boot/lib/modules/kfifo_buf.ko`
- Changed: `vendor_boot/lib/modules/pd_cp_manager.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/metis.ko`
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
-ro.bootimage.build.date=Tue Aug 20 13:40:24 UTC 2024
-ro.bootimage.build.date.utc=1724161224
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys
+ro.bootimage.build.date=Fri Sep 20 11:18:09 UTC 2024
+ro.bootimage.build.date.utc=1726831089
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.2.0.UNETRXM
+ro.bootimage.build.version.incremental=V816.0.3.0.UNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `bc82bd323268` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b30d75644259` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `88f4db38356b` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b16e884e8627` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `548c14e230fd` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `a165bc9bc3ac` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `f829055a3571` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `0c48c772ae88` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `783f2d02ec2d` | - |
| `images/crclist.txt` | changed | 579 B | 581 B | +2 B | `6b2a46077bd0` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `8728a913d784` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `379600d50cb0` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `4dff2a00931f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `b2fb06ac9944` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | -16 B | `eab2378e4a77` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `ff22ca7205a0` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `0d95a5348068` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `46718b42dd02` | `5db7e5853_202408201346` -> `b2c0c7d76_202409201122` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `8d133861999f` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `f71c42d4378d` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `5d6380119b43` | - |
| `images/modem.img` | changed | 87.27 MiB | 87.28 MiB | +10.7 KiB | `663fca4415db` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P15`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P15_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `afc58597aa8f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `98010ab394c9` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `b420e93d6766` | `20240820-134610` -> `20240920-112235` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `542769cfc8e4` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `25b50fe2bd45` | - |
| `images/sparsecrclist.txt` | changed | 725 B | 735 B | +10 B | `aefa84d51907` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `f1aff429d14e` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | +32 B | `4b71580f83c3` | - |
| `images/super.img` | changed | 6.98 GiB | 7.11 GiB | +128.58 MiB | `5291f6bc20d8` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `826bb6a4dbf0` | - |
| `images/userdata.img` | changed | 745.97 MiB | 806.15 MiB | +60.18 MiB | `f59807fd145a` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `a17b395a15da` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `3b8b4d52ba9f` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `80b72e95fcb1` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `bb59ace15633` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `ba1c5d684d31` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `f14dd6b339d4` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xc21183af
-init_boot_a 0x9124f5bb
-mcupm_a 0x40a59b92
-mcf_ota_a 0xf02479b9
-gz_a 0x340fc51e
-spmfw_a 0xb4ac1849
-mvpu_algo_a 0xc9295a81
-pi_img_a 0x4e237ee
-connsys_bt_a 0x16b2d5ee
-connsys_gnss_a 0xe7690dfc
-vbmeta_vendor_a 0xe63ecdb9
-connsys_wifi_a 0x52ae7836
-preloader2 0x125302a0
-dtbo_a 0xce0fc9ae
-gpueb_a 0x19556aa1
-vbmeta_a 0xce0f37b
-scp_a 0x1cc07bf4
-boot_a 0xe7bcf7ca
-preloader1 0x125302a0
-lk_a 0x4320aa0a
-ccu_a 0xb9504cfb
-vcp_a 0x23b5dccd
-apusys_a 0x1afa0daa
-dpm_a 0xdb085394
-sspm_a 0x1f1eeb05
-tee_a 0x3c31bd82
-vbmeta_system_a 0x93469fe8
-logo_a 0x656a4de3
+vendor_boot_a 0x6e433434
+init_boot_a 0xc7a852d5
+mcupm_a 0x489983cb
+mcf_ota_a 0x1affeb65
+gz_a 0x8887c6a6
+spmfw_a 0xbe913224
+mvpu_algo_a 0x4b11ec15
+pi_img_a 0x3f133362
+connsys_bt_a 0x287e0637
+connsys_gnss_a 0x20acbb37
+vbmeta_vendor_a 0x6133f741
+connsys_wifi_a 0xc12beed2
+preloader2 0x316b2e70
+dtbo_a 0x87503464
+gpueb_a 0xf600119f
+vbmeta_a 0x5e71f854
+scp_a 0x5a47241f
+boot_a 0x3914dd11
+preloader1 0x316b2e70
+lk_a 0x47bdea65
+ccu_a 0xceb7ee4f
+vcp_a 0x8fa206dc
+apusys_a 0xd042a48d
+dpm_a 0x6a7c0bdb
+sspm_a 0x2453e522
+tee_a 0x44b959cd
+vbmeta_system_a 0x4b35e238
+logo_a 0xb3bcaefd
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 57 0xcfa161bf 0x9ef6c783 0xf5beb9ec 0x12cf4618 0x86b970b8 0x76fd18ed 0x540beeb6 0x629b038c 0x6a1b9665 0xdf10bef9 0x9c6ad4e8 0x858c416 0x3b741f6c 0x9ce1a3ee 0x1d726f24 0x3e5bfe25 0xca94b04c 0x1132fecf 0xfc8b37ea 0x4b1c289d 0xbe409cd5 0x1fa00e0f 0xef5ffaff 0x1eaf3e0b 0x905398d2 0x65f2608b 0x81dd9c04 0x67d33df2 0x10cc79e9 0xd9345ef5 0xebcd45de 0x9fdaa619 0x88f7f1bc 0xeeee0681 0x2e3a53c0 0xf57308a8 0xeb396054 0xb0b9a34f 0x4d257dad 0x3d6b40e6 0x23ce72ab 0x1e562e4 0xd8396a57 0xdc3a8f65 0x6afe7a64 0xe132aecf 0x48adce94 0xe8d7b869 0xe2305f7d 0xbb8ccb9d 0xc0a22153 0x3f1fd08c 0xfb87b8ff 0x607a50c0 0x670eb213 0x46365433 0x2b03c91
-userdata 6 0x4808c8e9 0xf9d49b50 0x69db7117 0xb6717dc3 0x1cdf453a 0x4545cbe8
+super 57 0xca4a645b 0x9ef6c783 0xee0143af 0xf0837094 0x1fc3ba5f 0x68e756d9 0x65a08978 0xd68526c5 0xbde3e7dd 0xaf3d58b1 0xf457e8a1 0x95fe9dcf 0xc23f0029 0xa531f737 0x293dc858 0x862fa693 0x3f2f3edf 0x8b7f66cc 0x15dcbe54 0xb19cf91 0xc0b20153 0x69cb88 0x46d1e942 0x2d732993 0x4d5bfbe6 0xc8cf0d23 0xce6f299c 0xe8d1aeb2 0xf53393fe 0xab9a33a0 0x19694ae7 0xa08d2faa 0xeb75b371 0xc0e5d53d 0x1ca2cea2 0x17a2141e 0xabea7b87 0x6c23572c 0x93ddd1d0 0xa548ed0e 0x71ebda8f 0x6b5de5e1 0x96ae39b7 0x8ba06556 0x5ba6648a 0x21bb208b 0xaf843ca9 0x63bdc315 0x5497bcdb 0x4b0e1113 0x5439671a 0xa261570e 0x2af1c146 0xf1a4ce9d 0xfb0e8ac3 0x890d5d99 0x6da110dd
+userdata 7 0x54841c9 0xb8b27f82 0x56726fdb 0x260abe9c 0x8b1e7025 0xf1dd9cf8 0xc26e337f
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 672.07 MiB | 672.10 MiB | +36.0 KiB | 120 -> 120 |
| `odm` | `main_a` | resized | 890.47 MiB | 890.48 MiB | +12.0 KiB | 1051 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.70 GiB | 2.83 GiB | +128.39 MiB | 1633 -> 1656 |
| `system` | `main_a` | resized | 664.15 MiB | 664.60 MiB | +460.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.74 MiB | 520.95 MiB | +212.0 KiB | 1647 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6022 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.08 MiB | 16.97 MiB | -112.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.2.0.UNETRXM` | `OS1.0.3.0.UNETRXM` |
| `product` | `ro.ms.ltw.enable` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-08-01` | `2024-09-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.brand_for_attestation` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.device_for_attestation` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.manufacturer_for_attestation` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.model_for_attestation` | added | - | `XIG07` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Aug 20 13:40:24 UTC 2024` | `Fri Sep 20 11:18:09 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1724161224` | `1726831089` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Aug 20 13:40:24 UTC 2024` | `Fri Sep 20 11:18:09 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1724161224` | `1726831089` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `product` | `ro.product.build.date` | `Tue Aug 20 13:38:48 UTC 2024` | `Fri Sep 20 11:18:00 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1724161128` | `1726831080` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_tr/missi:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `system` | `ro.build.date` | `Tue Aug 20 13:38:47 UTC 2024` | `Fri Sep 20 11:17:58 UTC 2024` |
| `system` | `ro.build.date.utc` | `1724161127` | `1726831078` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.2.0.UNETRXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.3.0.UNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-157353-6c83h-b9g3h-p9lxp` | `pangu-build-component-system-219271-q66b4-hx7hw-jkhxx` |
| `system` | `ro.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `system` | `ro.system.build.date` | `Tue Aug 20 13:38:47 UTC 2024` | `Fri Sep 20 11:17:58 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1724161127` | `1726831078` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Aug 20 13:40:24 UTC 2024` | `Fri Sep 20 11:18:09 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1724161224` | `1726831089` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Aug 20 13:38:47 UTC 2024` | `Fri Sep 20 11:17:58 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1724161127` | `1726831078` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Aug 20 13:40:24 UTC 2024` | `Fri Sep 20 11:18:09 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1724161224` | `1726831089` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Aug 20 13:40:24 UTC 2024` | `Fri Sep 20 11:18:09 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1724161224` | `1726831089` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Tue Aug 20 13:38:47 UTC 2024` | `Fri Sep 20 11:17:58 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1724161127` | `1726831078` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.2.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.2.0.UNETRXM` | `V816.0.3.0.UNETRXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.messaging` (format=aidl;transport=;versions=;fqnames=IMtkRadioExMessaging/slot1,IMtkRadioExMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.modem` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExModem/slot1,IMtkRadioExModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.network` (format=aidl;transport=;versions=;fqnames=IMtkRadioExNetwork/slot1,IMtkRadioExNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.rcs` (format=aidl;transport=;versions=;fqnames=IMtkRadioExRcs/slot1,IMtkRadioExRcs/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.sim` (format=aidl;transport=;versions=;fqnames=IMtkRadioExSim/slot1,IMtkRadioExSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.voice` (format=aidl;transport=;versions=;fqnames=IMtkRadioExVoice/slot1,IMtkRadioExVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- ... and 6 more added HALs in diff JSON
- System features: +4 / -0 (+`android.software.contextualsearch`, +`com.google.android.feature.AICORE_MT`, +`com.google.android.feature.AICORE_MT_MT6897`, +`com.google.android.feature.CONTEXTUAL_SEARCH`)
- Init `.rc` & `fstab`: +1 / -0 / ~0 files
- SELinux policy: types +4/-0, attributes +1/-0, allow rules 23308 -> 23338 (+30), contexts +3/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~0)</summary>

- Added: `system_ext/etc/init/virtual_keyboard.rc`

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+4 / -0 / ~138)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.android.overlay.circletosearch` | added | `1.0` | +8.3 KiB |
| apk | `com.microsoft.appmanager` | added | `1.24044.55.0` | +85.32 MiB |
| apk | `com.microsoft.deviceintegrationservice` | added | `2.24044.7.22.0` | +2.79 MiB |
| apk | `com.microsoftsdk.crossdeviceservicebroker` | added | `14` | +12.4 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.rkpd` | updated | `1` -> `1` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.android.vndk.v34` | updated | `1` -> `1` | 0 B |
| apex | `com.google.android.adbd` | updated | `341520010` -> `341520010` | 0 B |
| apex | `com.google.android.adservices` | updated | `341720000` -> `341913040` | +104.0 KiB |
| apex | `com.google.android.appsearch` | updated | `341510000` -> `341810000` | +36.0 KiB |
| apex | `com.google.android.art` | updated | `341711000` -> `341913000` | 0 B |
| apex | `com.google.android.cellbroadcast` | updated | `341710000` -> `341810000` | +56.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `341614000` -> `341911000` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342010000` -> `342112000` | +120.0 KiB |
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
| apk | `com.google.android.as.oss` | updated | `1.0.release.629465116` -> `1.0.release.650247599` | -1.64 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.3-gn` -> `14.10.1.4-gn` | +24.1 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.23.2.3` -> `13.24.6` | +884.1 KiB |
| apk | `com.miui.euicc` | updated | `2.1.4` -> `2.1.7` | +276.1 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.240416` -> `2.0.240718` | 0 B |
| apk | `com.xiaomi.joyose` | updated | `2.3.40` -> `2.3.47` | +24.3 KiB |
| apk | `com.android.camera` | updated | `5.2.002490.0` -> `5.2.002570.0` | +5.3 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.threebutton` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.nfc` | updated | `14` -> `14` | -240 B |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `24.01.18.109` -> `24.01.18.110` | +20.0 KiB |
| apk | `com.facebook.appmanager` | updated | `101.0.23` -> `108.0.21` | +109.3 KiB |
| apk | `com.facebook.services` | updated | `101.1.0` -> `108.0.21` | +268.0 KiB |
| apk | `com.facebook.system` | updated | `101.0.23` -> `108.0.21` | -52.0 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.22.32.28.arm64` -> `15.26.37.28.arm64` | +65.67 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.07 MiB |
| apk | `com.google.mainline.adservices` | updated | `2024-05-01 T+` -> `2024-07-01T+` | -1.09 MiB |
| apk | `com.google.mainline.telemetry` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.09 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.09` -> `3.1.0.15` | +12.4 KiB |
| apk | `com.milink.service` | updated | `15.0.2.2.e49bad3.3008745` -> `15.1.5.4.61bb79b.3058513` | +7.27 MiB |
| apk | `com.miui.accessibility` | updated | `V0.0.3.00.GL` -> `V0.3.1.00.GL` | +108.2 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2128.3.0.0-07041821` -> `RELEASE-2130.0.0.0-08121540` | +2.52 MiB |
| apk | `com.miui.cit` | updated | `0.5.10-SNAPSHOT` -> `0.6.8` | +7.1 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.14.5` -> `1.12.1.6.15.5` | +825.9 KiB |
| apk | `com.miui.compass` | updated | `15.0.14.0` -> `15.0.21.0` | +12.1 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.9.2.0-global` -> `2.0.15.1.0-global` | +1018.9 KiB |
| apk | `com.miui.gallery` | updated | `3.7.1.10-global` -> `3.7.2.2-global` | +11.87 MiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8305-08011503` -> `RELEASE-4.39.14.8358-09141131` | +28.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.16.2-global` -> `1.7.7.20.1-global` | +18.3 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024063004(MediaViewer-Global-ROM)` -> `v2024073005(MediaViewer-Global-ROM)` | -1.7 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.58 MiB |
| apk | `com.miui.miwallpaper` | updated | `3.4.4-ALPHA-07291710` -> `3.5.0-ALPHA-09121409` | +980 B |
| apk | `com.miui.qr` | updated | `2024_03_12_08_43` -> `2024_08_08_02_39` | -101.6 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.3-240712.1.1` -> `9.2.5-240830.1.1` | +32.0 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +336.8 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.0.1.2.0` -> `15.0.1.3.0` | +28.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2024060700(MiVideo-GROM)` -> `2024081300(MiVideo-GROM)` | -606.5 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.1` -> `2.0.3` | +165.8 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-15.00.23` -> `global-15.01.01` | +212.9 KiB |
| apk | `com.xiaomi.xmsf` | updated | `6.1.7-G` -> `6.1.61-G` | +2.32 MiB |
| apk | `miui.systemui.plugin` | updated | `15.0.4.18.0` -> `15.0.4.25.0` | 0 B |
| apk | `android` | updated | `14` -> `14` | +4.2 KiB |
| apk | `com.android.companiondevicemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.managedprovisioning` | updated | `14` -> `14` | 0 B |
| apk | `com.android.mtp` | updated | `14` -> `14` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | +68.0 KiB |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.downloads` | updated | `22.11.14.105` -> `22.11.14.105` | 0 B |
| apk | `com.android.providers.settings` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.telephony` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | +16.0 KiB |
| apk | `com.android.shell` | updated | `14` -> `14` | 0 B |
| apk | `com.android.soundpicker` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk1.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.wallpaper.livepicker` | updated | `14` -> `14` | 0 B |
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
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | +12.4 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +4.0 KiB |
| apk | `com.android.emergency` | updated | `14` -> `14` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +116.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +53.2 KiB |
| apk | `com.android.storagemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +16.1 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | +4.0 KiB |
| apk | `com.mediatek.engineermode` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.ims` | updated | `14` -> `14` | 0 B |
| apk | `com.mediatek.location.lppe.main` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.miravision.ui` | updated | `14` -> `14` | 0 B |
| apk | `com.miui.audiomonitor` | updated | `14` -> `14` | +48.0 KiB |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.freeform` | updated | `14` -> `14` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | +4.0 KiB |
| apk | `com.xiaomi.bluetooth` | updated | `14` -> `14` | +12.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+1 / -0 / 1 DT_NEEDED changed, 10 symbol ABI changed, 32 rebuilt)</summary>

- Added `system_ext/bin/virtual_keyboard` (aarch64)
- Dependencies changed `system/system/lib64/libmicontinuity_sdk.so`: +libandroid.so
- Symbols changed `system/system/lib64/libmicontinuity_sdk.so`: +imports (7): `__cmsg_nxthdr`, `freeifaddrs`, `getifaddrs`, `if_indextoname`, `if_nametoindex`, `recvmsg`, `sendmsg`; +exports (1): `Java_com_xiaomi_continuity_channel_NChannel_hasFragmentSupport`; -imports (4): `__strrchr_chk`, `ferror`, `fgets`, `setbuf`
- Symbols changed `system/system/lib64/libinputflinger.so`: -exports (3): `_ZN7android15inputdispatcher15InputDispatcher17finishDragAndDropEiff`, `_ZNK7android15inputdispatcher15InputDispatcher25findTouchedWindowAtLockedEiffbb`, `_ZNK7android15inputdispatcher15InputDispatcher29findTouchedSpyWindowsAtLockedEiffb`; +exports (3): `_ZN7android15inputdispatcher15InputDispatcher17finishDragAndDropEiffb`, `_ZNK7android15inputdispatcher15InputDispatcher25findTouchedWindowAtLockedEiffbbb`, `_ZNK7android15inputdispatcher15InputDispatcher29findTouchedSpyWindowsAtLockedEiffbb`
- Symbols changed `system/system/lib64/libsurfaceflinger.so`: -exports (1): `_ZTCN7android7LayerFEE0_NS_17compositionengine7LayerFEE`; +exports (2): `_ZNK7android17compositionengine4impl6Output18isBlackScreenLayerEi`, `_ZTCN7android7LayerFEE232_NS_17compositionengine7LayerFEE`
- Symbols changed `system/system/lib64/libwilhelm.so`: +imports (1): `_ZN7android10AudioTrack20stopAndJoinCallbacksEv`
- Symbols changed `system/system/lib64/libaudiopolicyengineconfigurable.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicyenginedefault.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicymanagerdefault.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system_ext/lib64/libaudiopolicycustomextensions.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `vendor/lib64/libmialgoengine.so`: +exports (1): `_ZN7midebug16MiDebugInterface12sIsCinematicE`
- Symbols changed `vendor/lib64/libmicamera_hal_core.so`: +exports (1): `_ZN7midebug16MiDebugInterface12sIsCinematicE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 8 | 112 | 0 |
| `odm` | 2 | 0 | 27 | 1024 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 31 | 8 | 134 | 1491 | 95 |
| `system` | 0 | 0 | 439 | 2619 | 333 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 4 | 0 | 158 | 1489 | 121 |
| `vendor` | 2 | 0 | 30 | 5992 | 0 |
| `vendor_dlkm` | 0 | 0 | 10 | 239 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `vintf:hals_md_list`.
