# Firmware Diff: `OS2.0.5.0.VNEMIDC` -> `OS2.0.8.0.VNEMIDC`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global DC (`global_dc`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| Build Date | 2025-01-09 | 2025-04-28 |
| HyperOS | 2.0 | 2.0 |
| Android | 15.0 | 15.0 |
| Security Patch | 2024-12-01 | 2025-04-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 9 functional (39 build-metadata props) |
| VINTF HAL changes | 2 |
| APKs added / removed / updated | +0 / -1 / ~94 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +173 / -70 / ~1390 (14226 unchanged, 961 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~7 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~5 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~6 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 6 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/mtk_charger_framework.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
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
-ro.bootimage.build.date=Wed Jan  8 15:41:54 UTC 2025
-ro.bootimage.build.date.utc=1736350914
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys
+ro.bootimage.build.date=Mon Apr 28 13:51:10 UTC 2025
+ro.bootimage.build.date.utc=1745848270
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.5.0.VNEMIDC
+ro.bootimage.build.version.incremental=OS2.0.8.0.VNEMIDC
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `bb5985059219` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `4f55b02a5eb1` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `58227ad259f8` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `d193020a0c92` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `cbc333e31b22` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `2031e77a2cff` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `0f65c4217d37` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `c95df5e9e7ba` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `7d2c3eac304d` | - |
| `images/crclist.txt` | changed | 580 B | 580 B | 0 B | `c9c676d5e3c6` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `df8a685ff394` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `8b53e84f68d2` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `1e8b12e78c3b` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `c3f810a589bf` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `1e4c62d7e8b3` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `d0e9ef41db86` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `483640c77e85` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `b2f231d8ad3e` | `b2e4d4181_202501081546` -> `b2e4d4181_202504281356` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `6077366ab33a` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `bc9afd92bbf8` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `27a5012db8c0` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | -5.3 KiB | `dcde0e3aed90` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `5751977f4cbd` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a934cbb5ed1c` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `079b685e42c8` | `20250108-154647` -> `20250428-135621` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `b66204590a37` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `c63aff56c461` | - |
| `images/sparsecrclist.txt` | changed | 725 B | 726 B | +1 B | `819b61049547` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `db6e444211cf` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `a7dd47596d12` | - |
| `images/super.img` | changed | 7.61 GiB | 7.61 GiB | -296.0 KiB | `2e9cf3cbb4bb` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `109966236e6f` | - |
| `images/userdata.img` | changed | 5.83 MiB | 5.83 MiB | 0 B | `91b8e0193820` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `17b5fe9f7fbc` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `bdab44d43614` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `74611cf76e4c` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `813e34db1069` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `193c5c4d03ec` | - |
| `misc.txt` | changed | 161 B | 161 B | 0 B | `f0d53a741021` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x41eca8fa
-init_boot_a 0xf896a197
-mcupm_a 0xdcbb5611
-mcf_ota_a 0x26ee9468
-gz_a 0xd565faf7
-spmfw_a 0x4a86f364
-mvpu_algo_a 0x1fad55e7
-pi_img_a 0xb65da90d
-connsys_bt_a 0x423b5f4f
-connsys_gnss_a 0xf2d84e91
-vbmeta_vendor_a 0x71278d39
-connsys_wifi_a 0x769b5abe
-preloader2 0x98b9e577
-dtbo_a 0xb526ec67
-gpueb_a 0x5a3ba9b8
-vbmeta_a 0x1d1e3206
-scp_a 0xc3d69c43
-boot_a 0x1d4ee535
-preloader1 0x98b9e577
-lk_a 0x3e564638
-ccu_a 0x8237ba35
-vcp_a 0xae4dd765
-apusys_a 0xe9d75cc
-dpm_a 0xe170b4c9
-sspm_a 0x8017cb72
-tee_a 0x1b173fa9
-vbmeta_system_a 0x1b950332
-logo_a 0x7799f30b
+vendor_boot_a 0x86a96148
+init_boot_a 0xbe5883e3
+mcupm_a 0xdb05110d
+mcf_ota_a 0x58dd59da
+gz_a 0x508c36b8
+spmfw_a 0x476dfa10
+mvpu_algo_a 0xa8f1aad4
+pi_img_a 0x1f87d749
+connsys_bt_a 0xee322138
+connsys_gnss_a 0x2e3caff9
+vbmeta_vendor_a 0x8e469191
+connsys_wifi_a 0x511644cc
+preloader2 0x3fed3a54
+dtbo_a 0xa50c8abd
+gpueb_a 0x639e9045
+vbmeta_a 0x7c9a3a7e
+scp_a 0x13c44bb6
+boot_a 0x2381b6cf
+preloader1 0x3fed3a54
+lk_a 0x27254a18
+ccu_a 0xcac88445
+vcp_a 0x9995ff3f
+apusys_a 0x1d6569a
+dpm_a 0x5fe4bddf
+sspm_a 0xd66c1c18
+tee_a 0x52663d23
+vbmeta_system_a 0xef81466a
+logo_a 0x91f16047
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x4a56ed2f 0xbebe898e 0xe15951a0 0x7e00ae1 0xeb1ca10b 0xccafee9e 0x762b1721 0xaa7c4bbc 0xd0e626e4 0xcba13d77 0x3cd3ff5e 0x1cc01429 0x3e26af25 0x82228519 0xfe5b8ca3 0x157576a5 0x2bc56261 0x9ad71aa6 0xab441dbd 0xf8003760 0x4a552d53 0x68f255f 0x51f889d7 0x211ce373 0xba160f1d 0x2b1fce43 0xfe981b5d 0x4fe4e708 0xcf893e72 0x7eff5647 0x929395f5 0x679cd7fd 0xddc14e0e 0x5c1e9ddf 0x5a7e0acd 0xa45f0b6 0x14d5ca25 0xdcf824a7 0x2656d84f 0xed77bd24 0xc4ef7d82 0x1a924f9d 0xfc60579c 0xd38f9b5d 0x1b1974a0 0x4f804103 0xdbc784fb 0x2e3c46c4 0x9237e95d 0x232c2bb7 0x607e49dd 0xa7bbe69c 0xcca05b8c 0x9898cb3b 0x1ae79e86 0xfb304735 0xa701d0d2 0x90659c8b 0xd986cc5f 0xf3e9d450 0x8c61bcb3 0x6c7e194e
-userdata 1 0xfad13693
+super 62 0x402365d3 0x5dfa17c1 0x9991ba9b 0xacdc310a 0x558077f4 0xaff411c1 0x410eb2b7 0x5af1c3ff 0x3255198f 0x68d2bdb1 0x9c043593 0x11542d12 0xff362fcc 0x59592c1b 0x94914ee8 0xf469f6a6 0x67b721f 0x142a1d62 0x8d4e506f 0x869f1cdc 0xc7e26f63 0x723acdfa 0xd210f983 0xd3e57fe6 0x9e65ccda 0x7bccb35b 0x30b665b1 0x8a221ccd 0xfb4f6615 0x2b74642f 0x39491375 0x44f17a3 0x10f6f0d2 0xdc3c3358 0xff4f12e3 0xb0ba34fd 0x5b9b102a 0xc260acc9 0x5ec8b984 0xac606492 0x9d217bc4 0x3ef7eb19 0xe59cdfd6 0xb8b655e8 0x2d4354cf 0xae2b6f89 0xf8503197 0xbd460f8f 0xc0a98a9c 0x16aeda8c 0x448ddc4e 0xa5528099 0x12918657 0xf81e8991 0xec64ecaa 0x3416aded 0x2e61ae7c 0xa161b051 0x53f7a1e1 0x54acef1e 0x7efc0def 0xc19ae929
+userdata 1 0x678d9f17
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 764.85 MiB | 756.37 MiB | -8.48 MiB | 189 -> 189 |
| `odm` | `main_a` | resized | 890.92 MiB | 885.24 MiB | -5.68 MiB | 1063 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.96 GiB | 2.97 GiB | +14.64 MiB | 1684 -> 1679 |
| `system` | `main_a` | resized | 782.66 MiB | 782.83 MiB | +168.0 KiB | 4010 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.31 MiB | 692.80 MiB | +500.0 KiB | 2375 -> 2377 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -1.38 MiB | 6039 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS2.0.6.0.VNEMIDC` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `06` | `07` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202409` | `15_202411` |
| `system` | `ro.build.version.security_patch` | changed | `2024-12-01` | `2025-04-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-12-01` | `2025-04-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |
| `odm` (`etc/degas_jpkd_3.19.1.prop`) | `ro.product.vendor.name` | added | - | `XIG07` |
| `odm` (`etc/degas_jpkd_3.19.2.prop`) | `ro.product.vendor.name` | added | - | `XIG07` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Jan  8 15:41:54 UTC 2025` | `Mon Apr 28 13:51:10 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1736350914` | `1745848270` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Jan  8 15:41:54 UTC 2025` | `Mon Apr 28 13:51:10 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1736350914` | `1745848270` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `product` | `ro.product.build.date` | `Wed Jan  8 23:43:28 CST 2025` | `Mon Apr 28 21:55:19 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1736351008` | `1745848519` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `system` | `ro.build.date` | `Wed Jan  8 23:43:13 CST 2025` | `Mon Apr 28 21:54:57 CST 2025` |
| `system` | `ro.build.date.utc` | `1736350993` | `1745848497` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.5.0.VNEMIDC release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.8.0.VNEMIDC release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-427919-n7shl-1xwjn-qkbb3` | `pangu-build-component-system-173037-kc3vr-7gxq7-1p1mr` |
| `system` | `ro.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `system` | `ro.system.build.date` | `Wed Jan  8 23:43:13 CST 2025` | `Mon Apr 28 21:54:57 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1736350993` | `1745848497` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Jan  8 15:41:54 UTC 2025` | `Mon Apr 28 13:51:10 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1736350914` | `1745848270` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Jan  8 23:43:13 CST 2025` | `Mon Apr 28 21:54:57 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1736350993` | `1745848497` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `vendor` | `ro.vendor.build.date` | `Wed Jan  8 15:41:54 UTC 2025` | `Mon Apr 28 13:51:10 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1736350914` | `1745848270` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Jan  8 15:41:54 UTC 2025` | `Mon Apr 28 13:51:10 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1736350914` | `1745848270` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.5.0.VNEMIDC` | `OS2.0.8.0.VNEMIDC` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.5.0.VNEMIDC:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.8.0.VNEMIDC:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mpayjoyca` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `vendor/etc/vintf/manifest.xml:vendor.xiaomi.hardware.mpayjoyca` (format=aidl;transport=;versions=;fqnames=IPayjoyService/default)
- System features: +0 / -1 (-`com.google.android.feature.TURBO_PRELOAD`)
- Init `.rc` & `fstab`: +1 / -0 / ~1 files
- SELinux policy: types +4/-0, attributes +5/-0, allow rules 23938 -> 23995 (+57), contexts +4/-0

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
<summary>APK & APEX changes (+0 / -1 / ~97)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.google.android.apps.turbo` | removed | `1.27.0.633116649.android` | -8.77 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | -28.0 KiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | -228.0 KiB |
| apk | `com.android.incallui` | updated | `4.0.1.128` -> `4.0.1.131` | +12.0 KiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20240806_01_RC02.phone_dynamic` -> `messages.android_20241029_00_RC01.phone_dynamic` | +3.39 MiB |
| apk | `com.google.android.contacts` | updated | `4.40.48.672619802` -> `4.40.48.672619802` | 0 B |
| apk | `com.mi.global.bbs` | updated | `5.3.33` -> `5.4.12` | -4.87 MiB |
| apk | `com.mi.global.shop` | updated | `4.11.0` -> `4.13.0` | -21.1 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.24.6` -> `13.33.10` | -3.66 MiB |
| apk | `com.miui.euicc` | updated | `3.0.4` -> `3.0.8` | +56 B |
| apk | `com.miui.videoplayer` | updated | `2025022504(MiVideo-GROM)` -> `2025022506(MiVideo-GROM)` | +8.1 KiB |
| apk | `com.payjoy.access` | updated | `5.1.1.0` -> `5.1.2.0` | +8 B |
| apk | `com.xiaomi.calendar` | updated | `16.2.6` -> `16.4.0` | +378.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.80` -> `2.3.92` | +20.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `32.6.8.0` -> `36.0.2.0` | -3.85 MiB |
| apk | `android.aosp.overlay.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.camera` | updated | `5.3.000790.0` -> `5.3.001170.0` | +148.9 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `16.19.0` -> `16.24.0` | +97.1 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | +21.3 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.thememanager` | updated | `2.7.0.24-global` -> `2.7.3.39-global` | +18.28 MiB |
| apk | `com.android.updater` | updated | `8.8.3` -> `8.8.4` | +1.15 MiB |
| apk | `com.android.vending` | updated | `42.4.22-31 [0] [PR] 663941805` -> `43.5.26-31 [0] [PR] 693462648` | +2.62 MiB |
| apk | `com.bsp.catchlog` | updated | `1.1.9` -> `1.2.1` | +24.0 KiB |
| apk | `com.facebook.appmanager` | updated | `108.0.21` -> `115.0.13` | +71.1 KiB |
| apk | `com.facebook.services` | updated | `108.0.21` -> `115.0.13` | -128.6 KiB |
| apk | `com.facebook.system` | updated | `108.0.21` -> `115.0.13` | -8.0 KiB |
| apk | `com.google.android.apps.photos` | updated | `6.96.0.664905419` -> `7.11.0.705590205` | +7.07 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.40.34.28.arm64` -> `15.46.36.ve.arm64` | -22.91 MiB |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.541450-stub` -> `1.2.543610-stub` | -260.5 KiB |
| apk | `com.google.android.videos` | updated | `4.39.1453.597601570.6-release` -> `4.39.2590.678247678.4-release` | -104.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.23` -> `3.1.0.26` | 0 B |
| apk | `com.milink.service` | updated | `16.1.0.4.bd49a63.3108703` -> `16.1.3.0.2501081010` | +586.9 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.3.31` -> `3.9.1` | -3.25 MiB |
| apk | `com.miui.aod` | updated | `DEV-2217.0.0.1-12061147` -> `DEV-2220.3.0.1-01031708` | -996.5 KiB |
| apk | `com.miui.cit` | updated | `0.8.3` -> `0.8.9` | +29.7 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.23.0` -> `1.12.1.6.25.0` | +100.9 KiB |
| apk | `com.miui.compass` | updated | `16.0.4.0` -> `16.0.6.0` | 0 B |
| apk | `com.miui.core` | updated | `1.20.2.5-1` -> `1.20.2.5-3` | +4.0 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.15.2.0-global` -> `2.0.15.3.0-global` | +8 B |
| apk | `com.miui.gallery` | updated | `3.8.0.7-global` -> `3.8.0.10-global` | +22.9 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10335-12171852` -> `RELEASE-5.39.31.10629-01212034` | +72.2 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.21-global` -> `1.9.0.6-global` | +232.3 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024113006(MediaViewer-Global-ROM)` -> `v2025013002(MediaViewer-Global-ROM)` | +12.3 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `3.1.3.global` -> `3.1.4.global` | +40.1 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.3 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.2.6-ALPHA-11271601` -> `4.3.7-ALPHA-01221059` | +2.24 MiB |
| apk | `com.miui.notes` | updated | `1.1.4.8` -> `1.1.5.3` | +44.1 KiB |
| apk | `com.miui.phrase` | updated | `3.9.3` -> `3.9.9` | +115 B |
| apk | `com.miui.qr` | updated | `2024_11_29_10_01` -> `2024_12_25_16_22` | +8.1 KiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.1.5.0` -> `2.14.1.8.0` | 0 B |
| apk | `com.miui.securitycenter` | updated | `10.2.5-241105.1.1` -> `10.4.1-241206.1.1` | +1.03 MiB |
| apk | `com.miui.securitycore` | updated | `2.1.7-2-241118` -> `2.2.2-2-250114` | +866.0 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | -6 B |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-16.0.4.2` -> `G-16.0.4.6` | +32.2 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.05.28.17` -> `R-24.11.05.02` | +78.9 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2024111417` -> `2.3.1-2025010621` | +14.17 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.95.299.2984-phone` -> `14.96.147.4872-phone` | +4.0 KiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241023` -> `1.2.241025` | +485.5 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.53.0` -> `16.0.2.89.0` | +2.08 MiB |
| apk | `android` | updated | `15` -> `15` | 0 B |
| apk | `com.android.bips` | updated | `15` -> `15` | 0 B |
| apk | `com.android.cameraextensions` | updated | `15` -> `15` | 0 B |
| apk | `com.android.devicediagnostics` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | +48.0 KiB |
| apk | `com.android.providers.contacts` | updated | `15` -> `15` | +8.0 KiB |
| apk | `com.android.providers.downloads` | updated | `24.04.12.102` -> `24.04.12.102` | 0 B |
| apk | `com.android.providers.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.google.android.packageinstaller` | updated | `15-12154782` -> `15-12973341` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.printspooler` | updated | `15` -> `15` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | +88.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | +124.9 KiB |
| apk | `com.android.storagemanager` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | +316.6 KiB |
| apk | `com.android.systemui.accessibility.accessibilitymenu` | updated | `15` -> `15` | 0 B |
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
<summary>Native ELF binaries & shared libraries (+9 / -1 / 1 DT_NEEDED changed, 172 rebuilt)</summary>

- Added `odm/bin/payjoyca` (aarch64)
- Added `odm/bin/payjoyca_test` (aarch64)
- Added `odm/lib/libmpayjoy.so` (arm)
- Added `odm/lib64/libminikin.xiaomi.so` (aarch64)
- Added `odm/lib64/libmpayjoy.so` (aarch64)
- Added `system/system/lib64/libbyteorder.dylib.so` (aarch64)
- Added `system_ext/lib64/vendor.xiaomi.hardware.quickcamera-V1-ndk.so` (aarch64)
- Added `vendor/lib/vendor.xiaomi.hardware.mpayjoyca-V1-ndk.so` (arm)
- Added `vendor/lib64/vendor.xiaomi.hardware.mpayjoyca-V1-ndk.so` (aarch64)
- Removed `vendor/lib64/libminikin.xiaomi.so` (aarch64)
- Dependencies changed `system_ext/lib64/libcameraopt.so`: +vendor.xiaomi.hardware.quickcamera-V1-ndk.so

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 2 | 13 | 174 | 0 |
| `odm` | 107 | 4 | 68 | 991 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 58 | 63 | 171 | 1450 | 99 |
| `system` | 1 | 0 | 669 | 3341 | 588 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 2 | 0 | 376 | 1999 | 274 |
| `vendor` | 3 | 1 | 85 | 5953 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
