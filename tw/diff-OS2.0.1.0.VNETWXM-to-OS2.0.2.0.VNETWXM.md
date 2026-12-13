# Firmware Diff: `OS2.0.1.0.VNETWXM` -> `OS2.0.2.0.VNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| Build Date | 2025-01-02 | 2025-01-23 |
| HyperOS | 2.0 | 2.0 |
| Android | 15.0 | 15.0 |
| Security Patch | 2024-12-01 | 2025-01-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 7 functional (39 build-metadata props) |
| VINTF HAL changes | 2 |
| APKs added / removed / updated | +0 / -1 / ~65 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +69 / -53 / ~1237 (14314 unchanged, 940 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~6 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~5 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~2 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 2 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

</details>

<details>
<summary>Ramdisk config diffs (7 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Thu Jan  2 02:24:25 UTC 2025
-ro.bootimage.build.date.utc=1735784665
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys
+ro.bootimage.build.date=Thu Jan 23 14:15:58 UTC 2025
+ro.bootimage.build.date.utc=1737641758
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.1.0.VNETWXM
+ro.bootimage.build.version.incremental=OS2.0.2.0.VNETWXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_file_contexts
+++ b/vendor_ramdisk00_type1:vendor_file_contexts
@@ -113,4 +113,5 @@
 /(vendor|system/vendor)/bin/hw/mtkfusionrild                                                u:object_r:rild_exec:s0
 /(vendor|system/vendor)/app/mcRegistry(/.*)?                       u:object_r:mobicore_vendor_file:s0
+/(odm|vendor/odm|system/vendor)/bin/payjoyca     u:object_r:hal_mpayjoyca_default_exec:s0
 /(vendor|system/vendor)/bin/monitor_ee_crash           u:object_r:monitor_ee_crash_exec:s0
 /(vendor|system/vendor)/bin/hw/wpa_supplicant                                 u:object_r:hal_wifi_supplicant_default_exec:s0
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_property_contexts
+++ b/vendor_ramdisk00_type1:vendor_property_contexts
@@ -979,4 +979,8 @@
 odm.security.rootpub.load                     u:object_r:vendor_payment_security_prop:s0
 odm.security.rotatekey.load                   u:object_r:vendor_payment_security_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "vendor/xiaomi/proprietary/mpayjoyca/aidl/default/sepolicy/property_contexts"
+persist.vendor.sys.pay.payjoy              u:object_r:vendor_payment_security_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_service_contexts
+++ b/vendor_ramdisk00_type1:vendor_service_contexts
@@ -122,4 +122,5 @@
 vendor.mediatek.hardware.apmonitor.IApmService/default u:object_r:mtk_hal_apm_service:s0
 vendor.mediatek.hardware.dplanner2.IDPlanner/default               u:object_r:mtk_hal_dplanner_service:s0
+payjoy_access_service                                   u:object_r:payjoy_access_service:s0
 vendor.mediatek.hardware.aee.IAee/AEE u:object_r:mtk_hal_aee_service:s0
 vendor.mediatek.hardware.log.ILog/default                 u:object_r:mtk_hal_log_service:s0
@@ -150,4 +151,5 @@
 vendor.xiaomi.hardware.mrm.IMrmRemoteAuth/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mikeybag.IMiKeyBagService/default       u:object_r:hal_mikeybag_service:s0
+vendor.xiaomi.hardware.mpayjoyca.IPayjoyService/default        u:object_r:hal_mpayjoyca_service:s0
 vendor.xiaomi.hardware.micharge.IMiCharge/default   u:object_r:hal_micharge_service:s0
 vendor.xiaomi.hardware.batteryantiaging.IBatteryAntiAging/default   u:object_r:hal_batteryantiaging_service:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_file_contexts
+++ b/vendor_ramdisk01_recovery:vendor_file_contexts
@@ -113,4 +113,5 @@
 /(vendor|system/vendor)/bin/hw/mtkfusionrild                                                u:object_r:rild_exec:s0
 /(vendor|system/vendor)/app/mcRegistry(/.*)?                       u:object_r:mobicore_vendor_file:s0
+/(odm|vendor/odm|system/vendor)/bin/payjoyca     u:object_r:hal_mpayjoyca_default_exec:s0
 /(vendor|system/vendor)/bin/monitor_ee_crash           u:object_r:monitor_ee_crash_exec:s0
 /(vendor|system/vendor)/bin/hw/wpa_supplicant                                 u:object_r:hal_wifi_supplicant_default_exec:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_property_contexts
+++ b/vendor_ramdisk01_recovery:vendor_property_contexts
@@ -973,4 +973,8 @@
 odm.security.rootpub.load                     u:object_r:vendor_payment_security_prop:s0
 odm.security.rotatekey.load                   u:object_r:vendor_payment_security_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/mpayjoyca/aidl/default/sepolicy/property_contexts"
+persist.vendor.sys.pay.payjoy              u:object_r:vendor_payment_security_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_service_contexts
+++ b/vendor_ramdisk01_recovery:vendor_service_contexts
@@ -122,4 +122,5 @@
 vendor.mediatek.hardware.apmonitor.IApmService/default u:object_r:mtk_hal_apm_service:s0
 vendor.mediatek.hardware.dplanner2.IDPlanner/default               u:object_r:mtk_hal_dplanner_service:s0
+payjoy_access_service                                   u:object_r:payjoy_access_service:s0
 vendor.mediatek.hardware.aee.IAee/AEE u:object_r:mtk_hal_aee_service:s0
 vendor.mediatek.hardware.log.ILog/default                 u:object_r:mtk_hal_log_service:s0
@@ -146,4 +147,5 @@
 vendor.xiaomi.hardware.mrm.IMrmRemoteAuth/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mikeybag.IMiKeyBagService/default       u:object_r:hal_mikeybag_service:s0
+vendor.xiaomi.hardware.mpayjoyca.IPayjoyService/default        u:object_r:hal_mpayjoyca_service:s0
 vendor.xiaomi.hardware.micharge.IMiCharge/default   u:object_r:hal_micharge_service:s0
 vendor.xiaomi.hardware.batteryantiaging.IBatteryAntiAging/default   u:object_r:hal_batteryantiaging_service:s0
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `646bcb193630` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `db635c2adacb` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `b68a93440b5a` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `796cfc2c7994` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `b2e9ac91a8a5` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `2d899fb193db` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `0a64a6823525` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `c74871f498b0` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `fdb411a08442` | - |
| `images/crclist.txt` | changed | 581 B | 580 B | -1 B | `fa1629e7bb24` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `cdc124c6fa0e` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `635f4fba0265` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `0d9457888ccb` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `19c62be11b9b` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0ef85c27c6c8` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `744a6c3c56b0` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `2b69d233b481` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `ef1e43e8e2fd` | `b2e4d4181_202501020229` -> `b2e4d41_202501231420` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `b64fbd90891d` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `ff77a64042f4` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `0e0d7dd55a45` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | -1.1 KiB | `c60c4c88655d` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `72fff27c546f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `0f04596b1116` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `349e67b77cc2` | `20250102-022940` -> `20250123-142037` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `77d6583cfb98` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `223f0ff7b173` | - |
| `images/sparsecrclist.txt` | changed | 747 B | 755 B | +8 B | `6e76ce1e934e` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `177d6f169717` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `d2a63a25a019` | - |
| `images/super.img` | changed | 7.40 GiB | 7.43 GiB | +29.10 MiB | `c17c91d9ffd6` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `3f3ea99537d4` | - |
| `images/userdata.img` | changed | 539.41 MiB | 717.93 MiB | +178.52 MiB | `3c25f90282c5` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `3a20c0fb4055` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `040ed86cae4e` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `856fddd68575` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `1058378cd2d8` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `96cc41b91482` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `bc19187d20c1` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x11b4fd7b
-init_boot_a 0xae025462
-mcupm_a 0xd73233e8
-mcf_ota_a 0xb10c57b9
-gz_a 0x74f18d54
-spmfw_a 0xb37327e2
-mvpu_algo_a 0xaca7f918
-pi_img_a 0xa0858968
-connsys_bt_a 0x7a061250
-connsys_gnss_a 0x6aebe620
-vbmeta_vendor_a 0xef6e9523
-connsys_wifi_a 0x19ccf3b4
-preloader2 0x9951bd27
-dtbo_a 0x24772c4f
-gpueb_a 0xa45d9e09
-vbmeta_a 0x6542f9f0
-scp_a 0x36e5a0fa
-boot_a 0x20bce609
-preloader1 0x9951bd27
-lk_a 0x8cbccd05
-ccu_a 0xfc093677
-vcp_a 0xa0d2641d
-apusys_a 0x5780f719
-dpm_a 0xa5978df5
-sspm_a 0xd7592c8c
-tee_a 0x327557b5
-vbmeta_system_a 0x463dd9f8
-logo_a 0x53a057a0
+vendor_boot_a 0x93e901f7
+init_boot_a 0xf4d735df
+mcupm_a 0x8fa32fe4
+mcf_ota_a 0x737f7d4d
+gz_a 0x6b09cfc1
+spmfw_a 0xeca9a7a1
+mvpu_algo_a 0xa2384cbe
+pi_img_a 0x8f6a7571
+connsys_bt_a 0x294abb10
+connsys_gnss_a 0xc814e691
+vbmeta_vendor_a 0xf1b57e09
+connsys_wifi_a 0xcc3ab80c
+preloader2 0x11f9e315
+dtbo_a 0xc2e98ddf
+gpueb_a 0xd82da8e3
+vbmeta_a 0xbb9f8734
+scp_a 0x9e8d10d9
+boot_a 0x2f4be781
+preloader1 0x11f9e315
+lk_a 0x568a6b4d
+ccu_a 0x4379d10f
+vcp_a 0x19401d37
+apusys_a 0x76d93a01
+dpm_a 0x57f6ad0b
+sspm_a 0xeeb09bbc
+tee_a 0x96bd0ba5
+vbmeta_system_a 0x29845c8
+logo_a 0xf19646e0
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 60 0xee6da2ea 0xbebe898e 0xe15951a0 0x7e00ae1 0xeb1ca10b 0xccafee9e 0x1fc5e600 0xb0599874 0x32da629a 0x75a9f62e 0xa1b11a7b 0xbec924ff 0x77072e2c 0x675bc7b7 0xca4c3b1a 0x8197fe18 0x9cc305cf 0xe019371f 0x6e8b19a3 0x67aa191b 0x42ad3e68 0x2df6950a 0x362cd4d5 0xaf7639e1 0xefd4466f 0xba9dc8e2 0x623ed9a3 0xa12f0765 0x8217546a 0x735b4b2b 0x4d77d1d7 0xd0be5ba6 0xaecd6bf8 0x2107861 0xaffd5f21 0x3b1385a9 0xc99f2ca2 0x533313c2 0xba6aca1e 0x248580a2 0xcba90763 0x90f1ae6e 0x71398f9b 0xe52179d4 0x63c6313f 0x1d04e298 0x505d713f 0xd48e80d9 0x5b806bdc 0x9dcb0353 0xf57ade3 0x5ee0ebfb 0x6cddfaa4 0x2d3b4ab2 0xa40efb7c 0xc1d419b5 0xe95296fc 0x36f79dea 0x9cd4bef4 0x7678e202
-userdata 5 0x802ff73f 0xf2e95551 0xdff06c67 0x4c68d803 0x8106e2a8
+super 60 0x81d25700 0x5dfa17c1 0x9991ba9b 0x14852a71 0x3a5c2a39 0x259d0ae8 0x5d90cd2b 0x7c50c9dc 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8deff440 0x4f587313 0xe51c1a65 0x1bbc5e6b 0x3398ce27 0x9296389f 0x9fb76dbc 0x268ff889 0xd2bd01d1 0x467047ec 0xe21565c9 0x935d202c 0x9de472de 0xba2c9be2 0x76a5f737 0xf1bb2f8b 0x7474109 0x29b810a4 0x4ea9651c 0x2a2fb5c8 0xee24c26b 0x94e2ebd5 0xcc5ada47 0x949fe71 0xd03684d6 0x28a381 0x2eb63ff4 0x1fc357f8 0xa73b7442 0x2ae18653 0x3d6e1e7f 0x4ef6722b 0xc95a2ada 0x3964257b 0x4a38f302 0x31f0f78
+userdata 6 0xab878032 0xc882f62 0x7433050d 0xa983909f 0xd109dcb2 0xaef80a4f
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 568.25 MiB | 568.25 MiB | 0 B | 115 -> 115 |
| `odm` | `main_a` | resized | 890.92 MiB | 890.95 MiB | +36.0 KiB | 1063 -> 1070 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.94 GiB | 2.97 GiB | +28.35 MiB | 1676 -> 1679 |
| `system` | `main_a` | resized | 782.66 MiB | 782.78 MiB | +120.0 KiB | 4010 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.31 MiB | 692.88 MiB | +580.0 KiB | 2375 -> 2377 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +144.0 KiB | 6039 -> 6042 |
| `vendor_dlkm` | `main_a` | resized | 17.13 MiB | 17.13 MiB | -4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202409` | `15_202411` |
| `system` | `ro.build.version.security_patch` | changed | `2024-12-01` | `2025-01-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-12-01` | `2025-01-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |
| `odm` (`etc/degas_jpkd_3.19.1.prop`) | `ro.product.vendor.name` | added | - | `XIG07` |
| `odm` (`etc/degas_jpkd_3.19.2.prop`) | `ro.product.vendor.name` | added | - | `XIG07` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Jan  2 02:24:25 UTC 2025` | `Thu Jan 23 14:15:58 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1735784665` | `1737641758` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Jan  2 02:24:25 UTC 2025` | `Thu Jan 23 14:15:58 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1735784665` | `1737641758` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `product` | `ro.product.build.date` | `Thu Jan  2 10:28:56 CST 2025` | `Thu Jan 23 22:14:37 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1735784936` | `1737641677` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `system` | `ro.build.date` | `Thu Jan  2 10:28:37 CST 2025` | `Thu Jan 23 22:14:20 CST 2025` |
| `system` | `ro.build.date.utc` | `1735784917` | `1737641660` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.1.0.VNETWXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.2.0.VNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-414039-c5xb9-wcl06-mkb3b` | `pangu-build-component-system-458241-3lc4r-wtglr-g9s2q` |
| `system` | `ro.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `system` | `ro.system.build.date` | `Thu Jan  2 10:28:37 CST 2025` | `Thu Jan 23 22:14:20 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1735784917` | `1737641660` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Jan  2 02:24:25 UTC 2025` | `Thu Jan 23 14:15:58 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1735784665` | `1737641758` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Jan  2 10:28:37 CST 2025` | `Thu Jan 23 22:14:20 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1735784917` | `1737641660` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Jan  2 02:24:25 UTC 2025` | `Thu Jan 23 14:15:58 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1735784665` | `1737641758` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Jan  2 02:24:25 UTC 2025` | `Thu Jan 23 14:15:58 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1735784665` | `1737641758` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.1.0.VNETWXM` | `OS2.0.2.0.VNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.1.0.VNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNETWXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mpayjoyca` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `vendor/etc/vintf/manifest.xml:vendor.xiaomi.hardware.mpayjoyca` (format=aidl;transport=;versions=;fqnames=IPayjoyService/default)
- System features: +0 / -1 (-`com.google.android.feature.TURBO_PRELOAD`)
- Init `.rc` & `fstab`: +1 / -0 / ~1 files
- SELinux policy: types +4/-0, attributes +5/-0, allow rules 23938 -> 23994 (+56), contexts +4/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~1)</summary>

- Added: `odm/etc/init/vendor.xiaomi.hardware.mpayjoyca-service.rc`

**`system_ext/etc/init/init.miui.cameraopt.rc`**

```diff
--- a/system_ext/etc/init/init.miui.cameraopt.rc
+++ b/system_ext/etc/init/init.miui.cameraopt.rc
@@ -85,4 +85,5 @@
     mkdir /dev/memcg/camera/limit 0755 system system
     chmod 0666 /dev/memcg/camera/limit/cgroup.procs
+    chmod 0666 /dev/memcg/memory.reclaim_once
 
     chmod 0666 /dev/memcg/memory.reclaim_once
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -1 / ~68)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.google.android.apps.turbo` | removed | `1.27.0.633116649.android` | -8.77 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | -28.0 KiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | -228.0 KiB |
| apk | `com.android.incallui` | updated | `4.0.1.129` -> `4.0.1.131` | 0 B |
| apk | `com.mi.globalminusscreen` | updated | `13.33.8` -> `13.33.10` | +2 B |
| apk | `com.xiaomi.joyose` | updated | `2.3.82` -> `2.3.92` | +16.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.0.1.2` -> `36.0.2.0` | -44.0 KiB |
| apk | `com.android.camera` | updated | `5.3.000920.6` -> `5.3.001120.2` | +66.6 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `16.22.0` -> `16.24.0` | -2 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | -32.5 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.thememanager` | updated | `2.7.0.31-global` -> `2.7.3.39-global` | +17.42 MiB |
| apk | `com.android.vending` | updated | `42.4.22-31 [0] [PR] 663941805` -> `43.5.26-31 [0] [PR] 693462648` | +2.62 MiB |
| apk | `com.facebook.appmanager` | updated | `108.0.21` -> `113.0.31` | +95.1 KiB |
| apk | `com.facebook.services` | updated | `108.0.21` -> `113.0.31` | -164.6 KiB |
| apk | `com.facebook.system` | updated | `108.0.21` -> `113.0.31` | -8.0 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.40.34.28.arm64` -> `15.46.36.ve.arm64` | -22.91 MiB |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.541450-stub` -> `1.2.543610-stub` | -260.5 KiB |
| apk | `com.google.android.videos` | updated | `4.39.1453.597601570.6-release` -> `4.39.2590.678247678.4-release` | -104.2 KiB |
| apk | `com.milink.service` | updated | `16.1.1.0.2412171832` -> `16.1.3.0.2501081010` | +35.7 KiB |
| apk | `com.miui.aod` | updated | `DEV-2220.0.0.1-12271512` -> `DEV-2220.3.0.1-01031708` | -8.3 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.23.5` -> `1.12.1.6.25.0` | +68.9 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.15.2.0-global` -> `2.0.15.3.0-global` | +8 B |
| apk | `com.miui.gallery` | updated | `3.8.0.8-global` -> `3.8.0.10-global` | +15.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10422-12281019` -> `RELEASE-5.39.31.10629-01212034` | +36.7 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.21-global` -> `1.9.0.6-global` | +232.3 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024123003(MediaViewer-Global-ROM)` -> `v2025013002(MediaViewer-Global-ROM)` | +5.1 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `3.1.3.global` -> `3.1.4.global` | +40.1 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | -1.3 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.3.0-ALPHA-12301555` -> `4.3.6-ALPHA-01211513` | +565.4 KiB |
| apk | `com.miui.notes` | updated | `1.1.4.8` -> `1.1.5.3` | +44.1 KiB |
| apk | `com.miui.phrase` | updated | `3.9.7` -> `3.9.9` | +115 B |
| apk | `com.miui.securitycore` | updated | `2.1.8-2-241204` -> `2.2.1-2-241231` | +821.5 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-16.0.4.3` -> `G-16.0.4.5` | +16.0 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.01` -> `R-24.11.05.02` | +1 B |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2024111417` -> `2.3.1-2025010621` | +14.17 MiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241023` -> `1.2.241025` | +485.5 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.69.0` -> `16.0.2.89.0` | +2.02 MiB |
| apk | `android` | updated | `15` -> `15` | 0 B |
| apk | `com.android.bips` | updated | `15` -> `15` | 0 B |
| apk | `com.android.cameraextensions` | updated | `15` -> `15` | 0 B |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | +28.0 KiB |
| apk | `com.android.providers.contacts` | updated | `15` -> `15` | +8.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.printspooler` | updated | `15` -> `15` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | +296.3 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | -56.9 KiB |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | +272.1 KiB |
| apk | `com.google.android.setupwizard` | updated | `235.666735854` -> `235.696410383` | +722.7 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.mediatek.ims` | updated | `15` -> `15` | 0 B |
| apk | `com.miui.audiomonitor` | updated | `14` -> `14` | 0 B |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | +4.0 KiB |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | -12.4 KiB |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | +28.4 KiB |
| apk | `com.miuix.editor` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.cameramind` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.xiaomi.touchservice` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+8 / -0 / 1 DT_NEEDED changed, 30 symbol ABI changed, 58 rebuilt)</summary>

- Added `odm/bin/payjoyca` (aarch64)
- Added `odm/bin/payjoyca_test` (aarch64)
- Added `odm/lib/libmpayjoy.so` (arm)
- Added `odm/lib64/libmpayjoy.so` (aarch64)
- Added `system/system/lib64/libbyteorder.dylib.so` (aarch64)
- Added `system_ext/lib64/vendor.xiaomi.hardware.quickcamera-V1-ndk.so` (aarch64)
- Added `vendor/lib/vendor.xiaomi.hardware.mpayjoyca-V1-ndk.so` (arm)
- Added `vendor/lib64/vendor.xiaomi.hardware.mpayjoyca-V1-ndk.so` (aarch64)
- Dependencies changed `system_ext/lib64/libcameraopt.so`: +vendor.xiaomi.hardware.quickcamera-V1-ndk.so
- Symbols changed `system_ext/lib64/libcameraopt.so`: -exports (67): `NotifyPostClose`, `NotifyPostOpen`, `NotifyPreOpen`, `_ZN9cameraopt13EventNotifier13boosterCameraERKN7android8String16E`, `_ZN9cameraopt13EventNotifier18notifyCameraStatusEiiRKN7android8String16Eii`, `_ZN9cameraopt14CameraSceneOpt13m_isLivephotoE`, `_ZN9cameraopt14CameraSceneOpt6updateEb`, `_ZN9cameraopt18CameraBoostControl10getThermalEv` (+59 more in diff JSON); +imports (6): `_ZN4aidl6vendor6xiaomi8hardware11quickcamera19IQuickCameraService10descriptorE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraService12createBinderEv`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraService16getInterfaceHashEPNSt3__112basic_stringIcNS5_11char_traitsIcEENS5_9allocatorIcEEEE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraService19getInterfaceVersionEPi`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraServiceC2Ev`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraServiceD2Ev`; +exports (7): `_ZN9cameraopt13EventNotifier18notifyCameraStatusEiRKN7android8String16Eiii`, `_ZN9cameraopt6memory11LeakChecker12checkAbsLeakERNS1_7MemInfoE`, `_ZN9cameraopt6memory11LeakChecker13checkDiffLeakERNS1_7MemInfoE`, `_ZN9cameraopt6memory11LeakChecker13updateLeakMsgERNS1_7UserMsgENS1_15CameraOperationE`, `_ZN9cameraopt6memory11LeakChecker14dumpMemoryInfoERNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN9cameraopt7OsUtils18getTimeStampStringEv`, `notifyCameraStatus`; -imports (18): `AIBinder_Class_define`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_getUserData`, `AIBinder_new`, `AParcel_readInt32`, `AParcel_readString`, `AParcel_writeInt32` (+10 more in diff JSON)
- Symbols changed `system_ext/lib64/libhyos_scenic.dylib.so`: -exports (4): `_RNvNtNtNtCsceSiYXGodLI_11hyos_scenic4view13accessibility21accessibility_manager16get_service_lock`, `_RNvNtNtNtCsceSiYXGodLI_11hyos_scenic4view13accessibility21accessibility_manager32connect_to_accessibility_service`, `_RNvXs2_NtNtNtCsceSiYXGodLI_11hyos_scenic4view13accessibility21accessibility_managerNtB5_16INSTANCE_SERVICENtNtNtCsbEj9qdI97k2_4core3ops5deref5Deref5deref`, `_RNvXs3_NtNtNtCsceSiYXGodLI_11hyos_scenic4view13accessibility21accessibility_managerNtB5_16INSTANCE_SERVICENtCsFdJ1I56BMm_11lazy_static10LazyStatic10initialize`; +imports (63): `_RNvMs1_NtNtNtCsgi06USgkVG_4aidl7android2os6BundleNtB5_6Bundle12contains_key`, `_RNvMs1_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_18AccessibilityEvent16set_package_name`, `_RNvMs1_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_18AccessibilityEvent6obtain`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo10add_action`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo13set_hint_text`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo14set_class_name`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo16set_package_name`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo16set_tooltip_text` (+55 more in diff JSON); +exports (83): `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic5utils6matrixNtB2_6Matrix11multiply_mm`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic5utils6matrixNtB2_6Matrix11multiply_mv`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic5utils6matrixNtB2_6Matrix11translate_m`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic5utils6matrixNtB2_6Matrix14set_identity_m`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic5utils6matrixNtB2_6Matrix8invert_m`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic6engine14flutter_engineNtB2_13FlutterEngine35send_accessibility_focus_gain_event`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic6window13window_globalNtB2_12WindowGlobal14on_hover_event`, `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic6window13window_globalNtB2_12WindowGlobal19on_semantics_update` (+75 more in diff JSON); -imports (2): `_RNvNtCskMcVcAY5Idp_6binder7service11get_service`, `_RNvXs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21IAccessibilityManagerDNtB5_21IAccessibilityManagerEL_NtNtCskMcVcAY5Idp_6binder6binder11FromIBinder8try_from`
- Symbols changed `system_ext/lib64/libaidl_rs.dylib.so`: -exports (62): `_RNvMs2_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_19AccessibilityRecord15write_to_parcel`, `_RNvMs2_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_19AccessibilityRecord18create_from_parcel`, `_RNvXNtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB2_21AccessibilityNodeInfoNtNtNtCskMcVcAY5Idp_6binder6parcel10parcelable10Parcelable15write_to_parcel`, `_RNvXNtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB2_21AccessibilityNodeInfoNtNtNtCskMcVcAY5Idp_6binder6parcel10parcelable10Parcelable16read_from_parcel`, `_RNvXNtNtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfo19AccessibilityActionNtB2_19AccessibilityActionNtNtNtCskMcVcAY5Idp_6binder6parcel10parcelable10Parcelable15write_to_parcel`, `_RNvXNtNtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfo19AccessibilityActionNtB2_19AccessibilityActionNtNtNtCskMcVcAY5Idp_6binder6parcel10parcelable10Parcelable16read_from_parcel`, `_RNvXs2_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility14CollectionInfoNtB5_14CollectionInfoNtNtNtCskMcVcAY5Idp_6binder6parcel10parcelable9Serialize9serialize`, `_RNvXs2_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18CollectionItemInfoNtB5_18CollectionItemInfoNtNtNtCskMcVcAY5Idp_6binder6parcel10parcelable9Serialize9serialize` (+54 more in diff JSON); +imports (1): `_Z26start_input_receive_threadPKciPvS0_PFvP14InputEventDataE`; +exports (88): `_RNvMs1_NtNtNtCsgi06USgkVG_4aidl7android2os6BundleNtB5_6Bundle12contains_key`, `_RNvMs1_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_18AccessibilityEvent14set_event_type`, `_RNvMs1_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_18AccessibilityEvent16set_package_name`, `_RNvMs1_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility18AccessibilityEventNtB5_18AccessibilityEvent6obtain`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo10add_action`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo10get_parent`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo12get_child_id`, `_RNvMs5_NtNtNtNtCsgi06USgkVG_4aidl7android4view13accessibility21AccessibilityNodeInfoNtB5_21AccessibilityNodeInfo12remove_child` (+80 more in diff JSON); -imports (1): `_Z26start_input_receive_threadPKciPvPFvP14InputEventDataE`
- Symbols changed `system/system/lib64/libgui.so`: -exports (1): `_ZTVN7android6VectorINS_2spINS_13GraphicBufferEEEEE`; +imports (20): `_ZN7android6Looper14removeMessagesERKNS_2spINS_14MessageHandlerEEE`, `_ZN7android6Looper14removeMessagesERKNS_2spINS_14MessageHandlerEEEi`, `_ZN7android6Looper8pollOnceEiPiS1_PPv`, `_ZN7android6LooperC1Eb`, `_ZNK7android6Parcel17readExceptionCodeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev` (+12 more in diff JSON); +exports (64): `_ZN7android12FramePredict10markScrollEb`, `_ZN7android12FramePredict11getInstanceEv`, `_ZN7android12FramePredict11sUIFrameNumE`, `_ZN7android12FramePredict12markQueueEndEl`, `_ZN7android12FramePredict12sGPUFrameNumE`, `_ZN7android12FramePredict13clearFrameMapEm`, `_ZN7android12FramePredict13enablePredictEv`, `_ZN7android12FramePredict13writeFrameLogENSt3__13mapIlNS0_14MiMessageQueue9MiHandler14ParameterFrameENS1_4lessIlEENS1_9allocatorINS1_4pairIKlS5_EEEEEEi` (+56 more in diff JSON)
- Symbols changed `system/system/lib/libgui.so`: -exports (1): `_ZTVN7android6VectorINS_2spINS_13GraphicBufferEEEEE`; +imports (19): `_ZN7android6Looper14removeMessagesERKNS_2spINS_14MessageHandlerEEE`, `_ZN7android6Looper14removeMessagesERKNS_2spINS_14MessageHandlerEEEi`, `_ZN7android6Looper8pollOnceEiPiS1_PPv`, `_ZN7android6LooperC1Eb`, `_ZNK7android6Parcel17readExceptionCodeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev` (+11 more in diff JSON); +exports (64): `_ZN7android12FramePredict10markScrollEb`, `_ZN7android12FramePredict11getInstanceEv`, `_ZN7android12FramePredict11sUIFrameNumE`, `_ZN7android12FramePredict12markQueueEndEx`, `_ZN7android12FramePredict12sGPUFrameNumE`, `_ZN7android12FramePredict13clearFrameMapEj`, `_ZN7android12FramePredict13enablePredictEv`, `_ZN7android12FramePredict13writeFrameLogENSt3__13mapIxNS0_14MiMessageQueue9MiHandler14ParameterFrameENS1_4lessIxEENS1_9allocatorINS1_4pairIKxS5_EEEEEEi` (+56 more in diff JSON)
- Symbols changed `system/system/lib64/libhwui.so`: +imports (8): `_ZN7android12FramePredict11getInstanceEv`, `_ZN7android12FramePredict12markQueueEndEl`, `_ZN7android12FramePredict14markDequeueEndEl`, `_ZN7android12FramePredict14markQueueStartEl`, `_ZN7android12FramePredict16markDequeueStartEl`, `_ZN7android12FramePredict17markDrawFramesEndEll`, `_ZN7android12FramePredict19markDrawFramesStartEll`, `com_android_text_flags_miui_layout_engine_second_version`; -imports (22): `AIBinder_Weak_delete`, `AIBinder_Weak_new`, `AIBinder_Weak_promote`, `AIBinder_decStrong`, `AIBinder_incStrong`, `AServiceManager_checkService`, `AStatus_delete`, `AStatus_newOk` (+14 more in diff JSON)
- Symbols changed `system/system/lib/libhwui.so`: +imports (8): `_ZN7android12FramePredict11getInstanceEv`, `_ZN7android12FramePredict12markQueueEndEx`, `_ZN7android12FramePredict14markDequeueEndEx`, `_ZN7android12FramePredict14markQueueStartEx`, `_ZN7android12FramePredict16markDequeueStartEx`, `_ZN7android12FramePredict17markDrawFramesEndExx`, `_ZN7android12FramePredict19markDrawFramesStartExx`, `com_android_text_flags_miui_layout_engine_second_version`; -imports (19): `AIBinder_Weak_delete`, `AIBinder_Weak_new`, `AIBinder_Weak_promote`, `AIBinder_decStrong`, `AIBinder_incStrong`, `AServiceManager_checkService`, `AStatus_delete`, `AStatus_newOk` (+11 more in diff JSON)
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (7): `_ZN7android12FramePredict10markScrollEb`, `_ZN7android12FramePredict11getInstanceEv`, `_ZN7android12FramePredict14markDoFrameEndExxx`, `_ZN7android12FramePredict16markDoFrameStartExxx`, `_ZN7android12FramePredict17markRecordViewEndExxx`, `_ZN7android12FramePredict18notifyFocusChangedEb`, `_ZN7android12FramePredict19markRecordViewStartExxx`; +exports (1): `_ZN7android34register_android_view_FramePredictEP7_JNIEnv`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (7): `_ZN7android12FramePredict10markScrollEb`, `_ZN7android12FramePredict11getInstanceEv`, `_ZN7android12FramePredict14markDoFrameEndElll`, `_ZN7android12FramePredict16markDoFrameStartElll`, `_ZN7android12FramePredict17markRecordViewEndElll`, `_ZN7android12FramePredict18notifyFocusChangedEb`, `_ZN7android12FramePredict19markRecordViewStartElll`; +exports (1): `_ZN7android34register_android_view_FramePredictEP7_JNIEnv`
- Symbols changed `system_ext/lib64/libcameraopt_jni.so`: -exports (6): `_Z21transJstringToCstringP7_JNIEnvP8_jstring`, `_Z27camopt_jni_initJniInterfaceP7_JNIEnvP8_jobject`, `_Z28cameraPerfBoost_acquireBoostP7_JNIEnvP8_jobjectP8_jstringS4_l`, `_Z28cameraPerfBoost_releaseBoostP7_JNIEnvP8_jobjecti`, `_Z31register_camopt_utils_perfBoostP7_JNIEnv`, `_Z33cameraPerfBoost_notifyCameraCloseP7_JNIEnvP8_jobject`; +exports (2): `_Z15camopt_jni_initP7_JNIEnvP8_jobject`, `g_isCameraForeground`; -imports (4): `_ZN9cameraopt18CameraBoostControl11getInstanceEv`, `_ZN9cameraopt18CameraBoostControl12acquireBoostENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES7_i`, `_ZN9cameraopt18CameraBoostControl12releaseBoostEi`, `_ZN9cameraopt18CameraBoostControl17notifyCameraCloseEv`
- Symbols changed `system_ext/lib64/libhyos_system_native.so`: -exports (3): `_Z26start_input_receive_threadPKciPvPFvP14InputEventDataE`, `_ZN24NativeInputEventReceiverC1ERKNSt3__110shared_ptrIN7android12InputChannelEEERKNS2_2spINS2_6LooperEEEPFvP14InputEventDataE`, `_ZN24NativeInputEventReceiverC2ERKNSt3__110shared_ptrIN7android12InputChannelEEERKNS2_2spINS2_6LooperEEEPFvP14InputEventDataE`; +exports (3): `_Z26start_input_receive_threadPKciPvS0_PFvP14InputEventDataE`, `_ZN24NativeInputEventReceiverC1ERKNSt3__110shared_ptrIN7android12InputChannelEEERKNS2_2spINS2_6LooperEEEPKcPFvP14InputEventDataE`, `_ZN24NativeInputEventReceiverC2ERKNSt3__110shared_ptrIN7android12InputChannelEEERKNS2_2spINS2_6LooperEEEPKcPFvP14InputEventDataE`
- Symbols changed `system_ext/lib64/libhyos_shell.dylib.so`: +imports (1): `_RNvMNtNtCsceSiYXGodLI_11hyos_scenic6engine14flutter_engineNtB2_13FlutterEngine35send_accessibility_focus_gain_event`; +exports (2): `_RNvMs_NtCs2jrkUoyBu9i_10hyos_shell11flutter_appNtB4_10FlutterApp27on_gain_accessibility_focus`, `_RNvXs_NtCs2jrkUoyBu9i_10hyos_shell8rust_appNtB4_7RustAppNtB4_6LiveUi27on_gain_accessibility_focus`
- Symbols changed `system/system/lib/libminikin.so`: +imports (1): `com_android_text_flags_miui_layout_engine_second_version`; -imports (1): `com_android_text_flags_miui_layout_engine`
- Symbols changed `system/system/lib64/libminikin.so`: +imports (1): `com_android_text_flags_miui_layout_engine_second_version`; -imports (1): `com_android_text_flags_miui_layout_engine`
- Symbols changed `system/system/bin/lmkd`: +imports (1): `property_get`
- Symbols changed `vendor/bin/hw/mfp-daemon`: +imports (1): `ABinderProcess_startThreadPool`
- Symbols changed `system_ext/lib64/libhyos_system_bridge.dylib.so`: +exports (5): `_RNvNtCsfpu0Xm5WFjo_18hyos_system_bridge10ui_manager24on_accessibility_enabled`, `_RNvNtCsfpu0Xm5WFjo_18hyos_system_bridge10ui_manager25dispatch_semantics_action`, `_RNvNtCsfpu0Xm5WFjo_18hyos_system_bridge10ui_manager25on_accessibility_disabled`, `_RNvNtCsfpu0Xm5WFjo_18hyos_system_bridge10ui_manager26set_accessibility_features`, `_RNvNtCsfpu0Xm5WFjo_18hyos_system_bridge10ui_manager28set_update_semantic_callback`; -imports (1): `_RNvXs1_NtNtCsbEj9qdI97k2_4core3fmt5floatfNtB7_7Display3fmt`
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: +exports (3): `_ZN7android14SurfaceFlinger33getMiLayerSnapshotsForScreenshotsENSt3__18functionIFNS1_6vectorINS1_4pairIPNS_5LayerENS_2spINS_7LayerFEEEEEENS1_9allocatorISA_EEEEvEEENS3_INS1_12basic_stringIcNS1_11char_traitsIcEENSB_IcEEEENSB_ISK_EEEEi`, `_ZN7android14surfaceflinger8frontend21LayerLifecycleManager13hasLayerCycleEjj`, `_ZN7android20MiSurfaceFlingerStub15isInHangUpStateEv`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: +exports (3): `_ZN7android14SurfaceFlinger33getMiLayerSnapshotsForScreenshotsENSt3__18functionIFNS1_6vectorINS1_4pairIPNS_5LayerENS_2spINS_7LayerFEEEEEENS1_9allocatorISA_EEEEvEEENS3_INS1_12basic_stringIcNS1_11char_traitsIcEENSB_IcEEEENSB_ISK_EEEEi`, `_ZN7android14surfaceflinger8frontend21LayerLifecycleManager13hasLayerCycleEjj`, `_ZN7android20MiSurfaceFlingerStub15isInHangUpStateEv`
- Symbols changed `system_ext/lib/libmiinputflinger.so`: +exports (2): `_ZN7android14MiInputManager21isXiaomiDesktopDeviceEi`, `_ZN7android22MiuiDeviceShareManager18hidMessageNeedSendERKNS0_18DeviceShareMessageERKNS0_24DeviceShareListenerStateE`
- Symbols changed `system_ext/lib64/libmiinputflinger.so`: +exports (2): `_ZN7android14MiInputManager21isXiaomiDesktopDeviceEi`, `_ZN7android22MiuiDeviceShareManager18hidMessageNeedSendERKNS0_18DeviceShareMessageERKNS0_24DeviceShareListenerStateE`
- Symbols changed `system/system/lib/aconfig_text_flags_c_lib.so`: +exports (1): `com_android_text_flags_miui_layout_engine_second_version`
- Symbols changed `system/system/lib/android.database.sqlite-aconfig-cc.so`: +exports (1): `android_database_sqlite_oneway_finalizer_close_fixed`
- Symbols changed `system/system/lib/libinputflinger.so`: +exports (1): `_ZN7android15inputdispatcher15InputDispatcher32shouldRejectInjectedMotionLockedERKNS_11MotionEventEiNS_2ui16LogicalDisplayIdENSt3__18optionalINS_3gui3UidEEEi`
- Symbols changed `system/system/lib64/aconfig_text_flags_c_lib.so`: +exports (1): `com_android_text_flags_miui_layout_engine_second_version`
- Symbols changed `system/system/lib64/android.database.sqlite-aconfig-cc.so`: +exports (1): `android_database_sqlite_oneway_finalizer_close_fixed`
- Symbols changed `system/system/lib64/libinputflinger.so`: +exports (1): `_ZN7android15inputdispatcher15InputDispatcher32shouldRejectInjectedMotionLockedERKNS_11MotionEventEiNS_2ui16LogicalDisplayIdENSt3__18optionalINS_3gui3UidEEEi`
- Symbols changed `system_ext/lib/libmbrainSDK.so`: -imports (1): `AServiceManager_isDeclared`
- Symbols changed `system_ext/lib64/libmbrainSDK.so`: -imports (1): `AServiceManager_isDeclared`
- Symbols changed `vendor/lib64/hw/sensors.dynamic_sensor_hal.so`: +exports (1): `_ZN7android12SensorHalExt20DynamicSensorsSubHal15checkUtf8StringEPKc`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 5 | 110 | 0 |
| `odm` | 7 | 0 | 47 | 1016 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 56 | 53 | 142 | 1481 | 92 |
| `system` | 1 | 0 | 640 | 3370 | 581 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 2 | 0 | 360 | 2015 | 267 |
| `vendor` | 3 | 0 | 38 | 6001 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
