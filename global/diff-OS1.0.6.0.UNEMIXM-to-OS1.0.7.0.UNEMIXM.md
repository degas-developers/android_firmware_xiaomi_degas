# Firmware Diff: `OS1.0.6.0.UNEMIXM` -> `OS1.0.7.0.UNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.6.0.UNEMIXM` | `OS1.0.7.0.UNEMIXM` |
| Build Date | 2024-09-12 | 2024-10-18 |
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
| APKs added / removed / updated | +0 / -0 / ~73 |
| APEX modules added / removed / updated | +0 / -0 / ~26 |
| Partition filesystem entries | +16 / -16 / ~743 (13157 unchanged, 482 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~9 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~16 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 16 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/industrialio-triggered-buffer.ko`
- Changed: `vendor_boot/lib/modules/mediatek-drm.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml-mt6897.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_boot/lib/modules/reboot-mode.ko`
- Changed: `vendor_boot/lib/modules/zram.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/reboot-mode.ko`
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
-ro.bootimage.build.date=Thu Sep 12 13:51:49 UTC 2024
-ro.bootimage.build.date.utc=1726149109
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys
+ro.bootimage.build.date=Fri Oct 18 12:48:40 UTC 2024
+ro.bootimage.build.date.utc=1729255720
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.6.0.UNEMIXM
+ro.bootimage.build.version.incremental=V816.0.7.0.UNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `9df87302284f` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `c07619e1a57e` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `4143af4246be` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `aa0b8025d6aa` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `40ed4c083bae` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `5e3dc502d155` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `107acdb9b1d9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `06b7665faf75` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `fe202746c031` | - |
| `images/crclist.txt` | changed | 578 B | 577 B | -1 B | `1de8ef80d79e` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `6d34c11d9bc3` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `d233f936400e` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `4cee93fb2170` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `bf834ece22cd` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `21b44d6a06d8` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `3690693742d7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `852dbe05005f` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `a50d5207612d` | `b2c0c7d76_202409121357` -> `b2c0c7d76_202410181253` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `9f3bc0c3f58c` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `99f8bc583ac5` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `8a01b887b838` | - |
| `images/modem.img` | changed | 87.28 MiB | 87.30 MiB | +19.9 KiB | `9f60b40a15e5` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `1b38391af9d5` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `acb2cd1e7db5` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `b7d5f063c955` | `20240912-135702` -> `20241018-125351` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `827a024c383a` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `608bc245193b` | - |
| `images/sparsecrclist.txt` | changed | 837 B | 832 B | -5 B | `5ee7e2c272f1` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `4b83f1ab9f70` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `c96c2e4a291b` | - |
| `images/super.img` | changed | 7.12 GiB | 7.13 GiB | +14.39 MiB | `3998027ec981` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `1ff815e484bb` | - |
| `images/userdata.img` | changed | 1.78 GiB | 1.76 GiB | -12.04 MiB | `479e0533a3e0` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `034b36620062` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `146182a046df` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `21d649888fc2` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `33f91f95998d` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `0cd137591f8c` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `fbb61f49e722` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x56798344
-init_boot_a 0x8c1a1735
-mcupm_a 0x451b1db7
-mcf_ota_a 0xd77370c
-gz_a 0x6a431b03
-spmfw_a 0x3af343e3
-mvpu_algo_a 0x56195ee0
-pi_img_a 0xfa01ea4
-connsys_bt_a 0x1d662804
-connsys_gnss_a 0xea9a6e52
-vbmeta_vendor_a 0xaabca253
-connsys_wifi_a 0x82814245
-preloader2 0x3cfdf410
-dtbo_a 0xec4c1bb8
-gpueb_a 0x670ef0c5
-vbmeta_a 0x40bab93b
-scp_a 0x2b09b1bb
-boot_a 0x17f57f9f
-preloader1 0x3cfdf410
-lk_a 0x2e217c7f
-ccu_a 0x6b20a315
-vcp_a 0xde286ff2
-apusys_a 0xe3d2451
-dpm_a 0xe0b328f3
-sspm_a 0x34810063
-tee_a 0x45a406d8
-vbmeta_system_a 0x83cda613
-logo_a 0x84b34f29
+vendor_boot_a 0x2b7d0400
+init_boot_a 0x1ed731c4
+mcupm_a 0x21a2e350
+mcf_ota_a 0x839b64f6
+gz_a 0x17e3a2e7
+spmfw_a 0x85a585b2
+mvpu_algo_a 0xeac45af0
+pi_img_a 0x769b342b
+connsys_bt_a 0xb4542daf
+connsys_gnss_a 0x66420656
+vbmeta_vendor_a 0x519f1943
+connsys_wifi_a 0x19f469ca
+preloader2 0x934d437d
+dtbo_a 0x6567436
+gpueb_a 0xc8b36620
+vbmeta_a 0x8d712501
+scp_a 0xb9114c48
+boot_a 0x6dea22ab
+preloader1 0x934d437d
+lk_a 0x3978455c
+ccu_a 0xa0b4a82
+vcp_a 0x8cfa2ac
+apusys_a 0xa9f30643
+dpm_a 0x1740ed57
+sspm_a 0x52caa68f
+tee_a 0x4e3b7517
+vbmeta_system_a 0x92178e86
+logo_a 0x9e7d107
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 58 0xbf113491 0x9ef6c783 0x57c91b78 0xf0837094 0x1fc3ba5f 0x68e756d9 0xa92b7dc0 0xb8a86242 0xfbcbe4b6 0xc65d5d01 0x3256d707 0xda8bc533 0xcd3727a3 0x9c647176 0xa9df4ee4 0xbd77af4b 0xb5dc160e 0xa7dbd4e2 0xa15b0743 0x7220ec33 0xab63d134 0xd0f1b1a9 0x780e463e 0x7dc9ffda 0xeebd7fc1 0x8ca6640d 0x39deebf2 0x51f6166 0xa2d85a6e 0x2aab0fb3 0x19113d74 0xa5ca8c68 0x18f7e0b0 0xcdc8c2d3 0xe29df1fa 0xffe78f66 0x81e94e03 0x85cbec03 0x9875251f 0x4da3a9a6 0x48e87abc 0x60aa3d71 0x83e05311 0xcfcc7bb4 0x4282c25a 0xa97470ea 0xf891817d 0x84102812 0x4ad3789b 0x5e3d6b13 0x265be50f 0xd9c2e9f4 0xf3896b02 0x96482722 0x6c61bfeb 0xb7f3ee3 0x5f8f8b02 0x85385c71
-userdata 15 0xfc3b1a5b 0x5a210e16 0x34cf86d7 0x50173a64 0x91a024c3 0x17bad244 0xe3d6c1dd 0x3376b25d 0xdd7103b0 0xb7028a3d 0xf6fb163c 0x4cab0522 0x5106fec3 0x7d0439e3 0x76f6c0b1
+super 58 0xdda9a203 0x96d36285 0x814f7d1 0x499abe55 0xb29fb470 0x26633f5b 0x79f5ed1e 0xf6a7846b 0xdc17e17b 0x9a38de91 0xb4d1da02 0x41ded635 0xd3344e6c 0x7d4637be 0xb35b49ac 0xaa0ee885 0x62af0114 0xdd253295 0x6046c129 0x7bb5944 0xb97f2f1f 0x11ee814 0x41b45a98 0xd6b7f751 0xc150d37 0x5004bc75 0x33bb7d61 0xa4788ef2 0x88e342bf 0x1b1abe73 0x468fc6a5 0x6d3829d 0xc751fc96 0x970a9383 0xf562bd16 0xf16d8136 0x26dda76f 0xc4521e87 0x8ed0513f 0xf09565eb 0x54ebe3a7 0x36aa2297 0x8c5e8050 0x5151f246 0x6b17232c 0x7ebcf4b1 0xdd11ed11 0xa2addcb3 0x9d7e751a 0xdeac9af5 0xd9cf9270 0xb398a40 0xa19e93ad 0x477085c1 0x7f13a0c1 0x489ec232 0x1d2abc58 0x31f43368
+userdata 15 0x9243ab3e 0x284fa2e7 0x8da7246a 0xc75c628a 0x6fbbbadc 0xfc1a53d6 0x4182877d 0x3f9d670 0xc585ce81 0x4592e996 0xf4326274 0xb908b682 0x7617b3a9 0x31f80f5c 0x49fa7fef
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 759.55 MiB | 762.01 MiB | +2.46 MiB | 149 -> 149 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.75 GiB | 2.76 GiB | +11.59 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.32 MiB | 664.63 MiB | +312.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.95 MiB | 520.96 MiB | +4.0 KiB | 1651 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +12.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 16.97 MiB | 17.02 MiB | +44.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.6.0.UNEMIXM` | `OS1.0.7.0.UNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `02` | `03` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202406` | `14_202408` |
| `system` | `ro.build.version.security_patch` | changed | `2024-09-01` | `2024-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-08-01` | `2024-10-01` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Sep 12 13:51:49 UTC 2024` | `Fri Oct 18 12:48:40 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1726149109` | `1729255720` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Sep 12 13:51:49 UTC 2024` | `Fri Oct 18 12:48:40 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1726149109` | `1729255720` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `product` | `ro.product.build.date` | `Thu Sep 12 13:50:38 UTC 2024` | `Fri Oct 18 12:51:50 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1726149038` | `1729255910` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `system` | `ro.build.date` | `Thu Sep 12 13:50:36 UTC 2024` | `Fri Oct 18 12:51:48 UTC 2024` |
| `system` | `ro.build.date.utc` | `1726149036` | `1729255908` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.6.0.UNEMIXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.7.0.UNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-330724-3k0kj-jp9kk-0wjms` | `pangu-build-component-system-271628-78qnp-ndgl6-4rfm3` |
| `system` | `ro.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `system` | `ro.system.build.date` | `Thu Sep 12 13:50:36 UTC 2024` | `Fri Oct 18 12:51:48 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1726149036` | `1729255908` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Sep 12 13:51:49 UTC 2024` | `Fri Oct 18 12:48:40 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1726149109` | `1729255720` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Sep 12 13:50:36 UTC 2024` | `Fri Oct 18 12:51:48 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1726149036` | `1729255908` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Sep 12 13:51:49 UTC 2024` | `Fri Oct 18 12:48:40 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1726149109` | `1729255720` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Sep 12 13:51:49 UTC 2024` | `Fri Oct 18 12:48:40 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1726149109` | `1729255720` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Thu Sep 12 13:50:36 UTC 2024` | `Fri Oct 18 12:51:48 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1726149036` | `1729255908` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNEMIXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.7.0.UNEMIXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.6.0.UNEMIXM` | `V816.0.7.0.UNEMIXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~99)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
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
| apk | `com.android.contacts` | updated | `15.6.0.6` -> `15.6.0.7` | +3 B |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.6.6R` -> `6.8.4R` | -2.38 MiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.626720042` -> `1.0.667532867` | +262.5 KiB |
| apk | `com.google.android.contacts` | updated | `4.22.37.586680692` -> `4.39.53.668481974` | +1.16 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.4-gn` -> `14.17.0.3-gn` | +6.29 MiB |
| apk | `com.miui.euicc` | updated | `2.1.4` -> `2.1.7` | +276.1 KiB |
| apk | `com.miui.videoplayer` | updated | `2024081300(MiVideo-GROM)` -> `2024092501(MiVideo-GROM)` | +209.8 KiB |
| apk | `com.xiaomi.calendar` | updated | `15.2.1` -> `15.2.3` | -131.7 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.7` -> `13.2204.8` | -863.4 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.deskclock` | updated | `15.31.0` -> `15.36.0` | +16.2 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.thememanager` | updated | `2.3.7.16-global` -> `2.6.1.18-global` | +93.7 KiB |
| apk | `com.android.updater` | updated | `8.5.9` -> `8.6.4` | +20.1 KiB |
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
| apk | `com.mi.globallayout` | updated | `3.1.0.15` -> `3.1.0.19` | 0 B |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8357-09062136` -> `RELEASE-4.39.14.8360-10111041` | -4.0 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | -1.4 KiB |
| apk | `com.miui.miwallpaper` | updated | `3.5.0-ALPHA-09121409` -> `3.5.1-ALPHA-10141444` | -148 B |
| apk | `com.miui.notes` | updated | `7.5.9` -> `7.7.7` | -204.1 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.75-240801.1.1` -> `9.11.77-241015.1.1` | +102.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.5-240830.1.1` -> `9.3.3-241015.1.1` | +577.2 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +148.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.3` -> `2.0.3` | 0 B |
| apk | `miui.systemui.plugin` | updated | `15.0.4.25.0` -> `15.0.4.54.0` | +156.4 KiB |
| apk | `com.android.htmlviewer` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `14` -> `14` | +52.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | 0 B |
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
| apk | `com.android.provision` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +12.9 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +4.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 2 symbol ABI changed, 27 rebuilt)</summary>

- Dependencies changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +libmtkcam.atmseventmgr.so
- Symbols changed `vendor/lib64/mt6897/libmtkcam_pip.so`: +imports (2): `_ZN5NSCam12ATMsEventMgr11getInstanceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`
- Symbols changed `vendor/lib64/mt6897/libmtkcam_devicemgr.so`: +imports (1): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`; -imports (1): `strcmp`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 4 | 10 | 135 | 0 |
| `odm` | 0 | 0 | 97 | 956 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 6 | 112 | 1538 | 82 |
| `system` | 6 | 6 | 367 | 2685 | 299 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 113 | 1538 | 101 |
| `vendor` | 0 | 0 | 32 | 5992 | 0 |
| `vendor_dlkm` | 0 | 0 | 10 | 239 | 0 |
