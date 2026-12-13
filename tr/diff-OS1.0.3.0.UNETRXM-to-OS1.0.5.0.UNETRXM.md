# Firmware Diff: `OS1.0.3.0.UNETRXM` -> `OS1.0.5.0.UNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.3.0.UNETRXM` | `OS1.0.5.0.UNETRXM` |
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
| APKs added / removed / updated | +0 / -0 / ~48 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +10 / -10 / ~655 (13222 unchanged, 448 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~10 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~14 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 14 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/drm_dma_helper.ko`
- Changed: `vendor_boot/lib/modules/kfifo_buf.ko`
- Changed: `vendor_boot/lib/modules/mediatek-drm.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml-mt6897.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_boot/lib/modules/syscon-reboot-mode.ko`
- Changed: `vendor_boot/lib/modules/zram.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/syscon-reboot-mode.ko`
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
-ro.bootimage.build.date=Fri Sep 20 11:18:09 UTC 2024
-ro.bootimage.build.date.utc=1726831089
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys
+ro.bootimage.build.date=Thu Oct 31 13:43:34 UTC 2024
+ro.bootimage.build.date.utc=1730382214
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.3.0.UNETRXM
+ro.bootimage.build.version.incremental=V816.0.5.0.UNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `57100c1c8010` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `577873603b60` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `f5ade5bae5be` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b9722339d6dd` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `ac90d6b31f5b` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `a8537f766ed7` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `fab34842dd34` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `de33b9850536` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `e5a8c63525e8` | - |
| `images/crclist.txt` | changed | 581 B | 579 B | -2 B | `399846ac67f8` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `abb3d58af377` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `dd367a94a5cc` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `bd41e4cd309b` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `296679b2e9d2` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0ad86889e65b` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `3306421ccabe` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `267ba20fd203` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `6d885a0dc816` | `b2c0c7d76_202409201122` -> `b2c0c7d76_202410311348` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `fa8bc255c741` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `c5c1bd437751` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `db776ae5102a` | - |
| `images/modem.img` | changed | 87.28 MiB | 87.30 MiB | +20.2 KiB | `81640eb8a706` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `805edcb59dd4` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `3c0169ebe8e7` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `b29e5a6d0fdd` | `20240920-112235` -> `20241031-134807` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `4ac4f1de31c8` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `472dc32595f7` | - |
| `images/sparsecrclist.txt` | changed | 735 B | 743 B | +8 B | `6f0e4dca5923` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `9df372aa1f3b` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `f967b1188d50` | - |
| `images/super.img` | changed | 7.11 GiB | 7.13 GiB | +17.22 MiB | `1ffd171c42f5` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `f829ca4609af` | - |
| `images/userdata.img` | changed | 806.15 MiB | 816.18 MiB | +10.03 MiB | `e725a92f3aeb` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `be87fbb3f885` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `056e54ff4ba1` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `765a8dda7d57` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `bb3dff66bfac` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b76c4d4fb57f` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `d85bafb35ba7` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x6e433434
-init_boot_a 0xc7a852d5
-mcupm_a 0x489983cb
-mcf_ota_a 0x1affeb65
-gz_a 0x8887c6a6
-spmfw_a 0xbe913224
-mvpu_algo_a 0x4b11ec15
-pi_img_a 0x3f133362
-connsys_bt_a 0x287e0637
-connsys_gnss_a 0x20acbb37
-vbmeta_vendor_a 0x6133f741
-connsys_wifi_a 0xc12beed2
-preloader2 0x316b2e70
-dtbo_a 0x87503464
-gpueb_a 0xf600119f
-vbmeta_a 0x5e71f854
-scp_a 0x5a47241f
-boot_a 0x3914dd11
-preloader1 0x316b2e70
-lk_a 0x47bdea65
-ccu_a 0xceb7ee4f
-vcp_a 0x8fa206dc
-apusys_a 0xd042a48d
-dpm_a 0x6a7c0bdb
-sspm_a 0x2453e522
-tee_a 0x44b959cd
-vbmeta_system_a 0x4b35e238
-logo_a 0xb3bcaefd
+vendor_boot_a 0x9c85ef78
+init_boot_a 0x67fe1def
+mcupm_a 0x4ae8f482
+mcf_ota_a 0x36c7c430
+gz_a 0xa608916b
+spmfw_a 0x62f818c9
+mvpu_algo_a 0x36c51293
+pi_img_a 0xb182d4b
+connsys_bt_a 0x8fd804fb
+connsys_gnss_a 0x5846e819
+vbmeta_vendor_a 0x36afbe46
+connsys_wifi_a 0x7305dfeb
+preloader2 0xc49fae5e
+dtbo_a 0x89565042
+gpueb_a 0x7961fd4f
+vbmeta_a 0x85d19ba8
+scp_a 0x2d6d5011
+boot_a 0xa5f6030
+preloader1 0xc49fae5e
+lk_a 0xd0921537
+ccu_a 0x711724ee
+vcp_a 0x6d20792e
+apusys_a 0x6c4a5e7b
+dpm_a 0x5b304957
+sspm_a 0x8ee48fc2
+tee_a 0xd64accfa
+vbmeta_system_a 0x9fa7ed26
+logo_a 0x8d8af10c
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 57 0xca4a645b 0x9ef6c783 0xee0143af 0xf0837094 0x1fc3ba5f 0x68e756d9 0x65a08978 0xd68526c5 0xbde3e7dd 0xaf3d58b1 0xf457e8a1 0x95fe9dcf 0xc23f0029 0xa531f737 0x293dc858 0x862fa693 0x3f2f3edf 0x8b7f66cc 0x15dcbe54 0xb19cf91 0xc0b20153 0x69cb88 0x46d1e942 0x2d732993 0x4d5bfbe6 0xc8cf0d23 0xce6f299c 0xe8d1aeb2 0xf53393fe 0xab9a33a0 0x19694ae7 0xa08d2faa 0xeb75b371 0xc0e5d53d 0x1ca2cea2 0x17a2141e 0xabea7b87 0x6c23572c 0x93ddd1d0 0xa548ed0e 0x71ebda8f 0x6b5de5e1 0x96ae39b7 0x8ba06556 0x5ba6648a 0x21bb208b 0xaf843ca9 0x63bdc315 0x5497bcdb 0x4b0e1113 0x5439671a 0xa261570e 0x2af1c146 0xf1a4ce9d 0xfb0e8ac3 0x890d5d99 0x6da110dd
-userdata 7 0x54841c9 0xb8b27f82 0x56726fdb 0x260abe9c 0x8b1e7025 0xf1dd9cf8 0xc26e337f
+super 58 0x8f346342 0x96d36285 0xc358822c 0x499abe55 0xb29fb470 0x26633f5b 0x22a77fe8 0x1396dc2a 0x4452d7b2 0xf0c2a5c4 0x8a5f64c5 0xa9e0fd68 0xfa185caa 0x68db65b1 0x99fd7c66 0x87637efc 0xec0f8e34 0x86e02c2a 0x8a29a731 0x66411711 0x79b5bac7 0x8209bca9 0x3bcbe77e 0x301686a0 0x348d76c5 0x880c7f62 0x9a7e72e4 0xe64bb27f 0xdb145f0c 0x57723990 0x7e743df9 0x75459000 0x9c19bc6e 0x9dadcd25 0xdfc26442 0xc50aadc 0x80dc82f7 0x38208164 0x34dd209f 0x9c64cfb3 0x268b2de0 0x185787af 0xa3f68865 0x473e30a 0x2d02a64 0x7a3b5b70 0x7fa0a094 0xedeae834 0x55afeb6e 0xe81ac092 0x38c182 0xfe6052a1 0x9e9ef848 0x321a1cdf 0x3319d832 0x6a3c2eac 0x1be1ed96 0x8205b730
+userdata 7 0x184f975c 0x3d870a77 0xf6546717 0x278b769b 0x183502b 0xa4d6432 0x29993ad7
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 672.10 MiB | 674.80 MiB | +2.70 MiB | 120 -> 120 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.83 GiB | 2.84 GiB | +14.45 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.60 MiB | 664.65 MiB | +48.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.95 MiB | 521.02 MiB | +72.0 KiB | 1651 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 16.97 MiB | 16.99 MiB | +16.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.3.0.UNETRXM` | `OS1.0.5.0.UNETRXM` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202406` | `14_202408` |
| `system` | `ro.build.version.security_patch` | changed | `2024-09-01` | `2024-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-08-01` | `2024-10-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Sep 20 11:18:09 UTC 2024` | `Thu Oct 31 13:43:34 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1726831089` | `1730382214` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Sep 20 11:18:09 UTC 2024` | `Thu Oct 31 13:43:34 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1726831089` | `1730382214` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `product` | `ro.product.build.date` | `Fri Sep 20 11:18:00 UTC 2024` | `Thu Oct 31 13:39:24 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1726831080` | `1730381964` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_tr/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `system` | `ro.build.date` | `Fri Sep 20 11:17:58 UTC 2024` | `Thu Oct 31 13:39:22 UTC 2024` |
| `system` | `ro.build.date.utc` | `1726831078` | `1730381962` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.3.0.UNETRXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.5.0.UNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-219271-q66b4-hx7hw-jkhxx` | `pangu-build-component-system-296813-9xlmz-1zd7s-zgv3b` |
| `system` | `ro.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `system` | `ro.system.build.date` | `Fri Sep 20 11:17:58 UTC 2024` | `Thu Oct 31 13:39:22 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1726831078` | `1730381962` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Sep 20 11:18:09 UTC 2024` | `Thu Oct 31 13:43:34 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1726831089` | `1730382214` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Sep 20 11:17:58 UTC 2024` | `Thu Oct 31 13:39:22 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1726831078` | `1730381962` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Sep 20 11:18:09 UTC 2024` | `Thu Oct 31 13:43:34 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1726831089` | `1730382214` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Sep 20 11:18:09 UTC 2024` | `Thu Oct 31 13:43:34 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1726831089` | `1730382214` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Sep 20 11:17:58 UTC 2024` | `Thu Oct 31 13:39:22 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1726831078` | `1730381962` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.3.0.UNETRXM` | `V816.0.5.0.UNETRXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~51)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342112000` -> `342410000` | +60.0 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.6.6R` -> `6.8.4R` | -2.38 MiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.626720042` -> `1.0.667532867` | +262.5 KiB |
| apk | `com.google.android.contacts` | updated | `4.22.37.586680692` -> `4.39.53.668481974` | +1.16 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.4-gn` -> `14.17.0.3-gn` | +6.29 MiB |
| apk | `com.xiaomi.calendar` | updated | `15.2.1` -> `15.2.3` | -131.7 KiB |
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
| apk | `com.miui.videoplayer` | updated | `2024081300(MiVideo-GROM)` -> `2024092501(MiVideo-GROM)` | +205.1 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.7` -> `13.2204.8` | -863.4 KiB |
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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 2 symbol ABI changed, 20 rebuilt)</summary>

- Dependencies changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +libmtkcam.atmseventmgr.so
- Symbols changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +imports (2): `_ZN5NSCam12ATMsEventMgr11getInstanceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_devicemgr.so`: +imports (1): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`; -imports (1): `strcmp`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 4 | 6 | 110 | 0 |
| `odm` | 0 | 0 | 97 | 956 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 118 | 1538 | 82 |
| `system` | 6 | 6 | 280 | 2772 | 261 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 119 | 1532 | 105 |
| `vendor` | 0 | 0 | 26 | 5998 | 0 |
| `vendor_dlkm` | 0 | 0 | 7 | 242 | 0 |
