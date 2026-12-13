# Firmware Diff: `OS2.0.2.0.VNERUXM` -> `OS2.0.4.0.VNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| Build Date | 2025-01-13 | 2025-02-10 |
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
| Functional property changes (metadata churn) | 8 functional (39 build-metadata props) |
| VINTF HAL changes | 2 |
| APKs added / removed / updated | +0 / -1 / ~76 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +171 / -68 / ~1315 (14225 unchanged, 946 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~7 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~5 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~3 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 3 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/mtk_charger_framework.ko`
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
-ro.bootimage.build.date=Mon Jan 13 03:03:37 UTC 2025
-ro.bootimage.build.date.utc=1736737417
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys
+ro.bootimage.build.date=Mon Feb 10 08:31:55 UTC 2025
+ro.bootimage.build.date.utc=1739176315
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.2.0.VNERUXM
+ro.bootimage.build.version.incremental=OS2.0.4.0.VNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `5a69ba65ce6c` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `c7b8a6b9f8fb` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `4920e3778a55` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b6b3c54bbd1a` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `fb0367feb0d0` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `20acf322978b` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `ab622d8c82c8` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `d7bb4cab99b3` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `96b968a35d98` | - |
| `images/crclist.txt` | changed | 579 B | 577 B | -2 B | `b6331a1cceb2` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `0f32b7ae0310` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `b63228d2c853` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `240e18fa16d4` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `0633328b1536` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0e0a9951bf2c` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `73b30bee46c1` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f81c98ec15ba` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `73a636408bd4` | `b2e4d4181_202501130308` -> `b2e4d41_202502100836` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `3160734fdb57` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `4d29569071d2` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `f4f1c1598fca` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | +3.6 KiB | `6829e8c7f9af` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `252be4f6b515` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `befbaef21dea` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `cd22ef232d76` | `20250113-030819` -> `20250210-083656` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `c0c08bae96c2` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `3f390e623a6c` | - |
| `images/sparsecrclist.txt` | changed | 871 B | 867 B | -4 B | `4db2a4cfa9d2` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `a2ca7157d990` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `39178f43c957` | - |
| `images/super.img` | changed | 7.50 GiB | 7.50 GiB | -7.12 MiB | `d8d413e887c4` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `d58dd5d7f244` | - |
| `images/userdata.img` | changed | 1.81 GiB | 1.82 GiB | +2.01 MiB | `26b481e72383` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `13a8a3b8ff26` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c33a31149e24` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `3f1643ed64d4` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `18b743df99b9` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `fa3f36bfba57` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `25794e922514` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x42dc4025
-init_boot_a 0x6aaa8fc8
-mcupm_a 0x94aa7789
-mcf_ota_a 0x19cf310
-gz_a 0x6c44f3be
-spmfw_a 0xd4b26b35
-mvpu_algo_a 0x609466ee
-pi_img_a 0x3a2b2939
-connsys_bt_a 0x767d09e9
-connsys_gnss_a 0xfcfef7f
-vbmeta_vendor_a 0x7bdbd421
-connsys_wifi_a 0x9a53493f
-preloader2 0xf3a2c757
-dtbo_a 0xe540d5ba
-gpueb_a 0x5de5e140
-vbmeta_a 0xecdbf3af
-scp_a 0xd4e73a40
-boot_a 0x4b71d88c
-preloader1 0xf3a2c757
-lk_a 0x71051639
-ccu_a 0xd1d79cc7
-vcp_a 0x77de3fde
-apusys_a 0x33e7d4c1
-dpm_a 0x48d04970
-sspm_a 0xb736c5dd
-tee_a 0x20530084
-vbmeta_system_a 0xf6ef00fb
-logo_a 0xd80d0d5c
+vendor_boot_a 0xa04bd01
+init_boot_a 0x7c54053f
+mcupm_a 0xd44c9651
+mcf_ota_a 0xfe60d5a4
+gz_a 0x59a738b3
+spmfw_a 0x46098ef4
+mvpu_algo_a 0x9eeb983
+pi_img_a 0x3bcc77b2
+connsys_bt_a 0x50c191c
+connsys_gnss_a 0x1f956db5
+vbmeta_vendor_a 0x97b5bb90
+connsys_wifi_a 0x36785e91
+preloader2 0x4de1bb6c
+dtbo_a 0xa291565d
+gpueb_a 0x63d58944
+vbmeta_a 0x8d2f7b7a
+scp_a 0xd5134d71
+boot_a 0x99aabcef
+preloader1 0x4de1bb6c
+lk_a 0x43e6d26c
+ccu_a 0x3f47b9c6
+vcp_a 0x4f67b6bb
+apusys_a 0xeb2abcc3
+dpm_a 0x4ef36f13
+sspm_a 0xe9fe8862
+tee_a 0x51b28491
+vbmeta_system_a 0x54744011
+logo_a 0x27897fc
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0x3ebcc6f8 0xbebe898e 0xe15951a0 0x7e00ae1 0xeb1ca10b 0xccafee9e 0xcdd2a0c4 0xa5fad6ba 0xd0e626e4 0xa73d085f 0x82dd97b7 0xab3835f3 0xa74289b4 0x365c1c24 0x1da66deb 0xc17b422f 0xf84da838 0xf4739b6d 0xcd4148e7 0x5790cd49 0x69b1ff32 0x85c54459 0x1b3f4f66 0xe64f874c 0x278e96b7 0x75fc913e 0x9043273f 0x8604d442 0x9117ef58 0xf23ddb27 0xf6c5cfb6 0x308955aa 0x34614e9b 0xbe865558 0xf92719ec 0x83247ac1 0xf7258184 0x52d86962 0xbe38585f 0xb4eff66c 0xbee9948d 0x6ccaa9ac 0xedd5ea87 0x8e612624 0x1b1974a0 0x4f804103 0x855815ed 0x1a96ab62 0x60266214 0xe8cbf114 0x607e49dd 0xa7bbe69c 0xcca05b8c 0x9898cb3b 0x7e19c12b 0x19da5597 0x5834ddcf 0x6432e596 0x2e98d7a3 0x6b20ec91 0xa723352d
-userdata 15 0x181b0737 0x349976c4 0x8f1532d1 0xed8c0155 0x3abc86a0 0x58383371 0x2112fe89 0xb8cd3321 0x7a480a53 0xc3ef8894 0x5fca5982 0xf1ae2db4 0x11bcefb7 0xe93f4e96 0xf26882bc
+super 61 0x479797e0 0x5dfa17c1 0x9991ba9b 0x8d2f5d6 0x2f496486 0xb8e41fe5 0xeca8d816 0xb2cb4ae6 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8deff440 0x4f587313 0xe51c1a65 0x1bbc5e6b 0x3398ce27 0x9296389f 0x9ffab2ff 0x268ff889 0xd2bd01d1 0xc5246c9c 0x4c58a6fc 0x935d202c 0xae407717 0xac2b4dc5 0x6a01cfd5 0xf1bb2f8b 0x7474109 0x29b810a4 0x5b17ec67 0x9d22eff 0x57d257d6 0xf8e36914 0x71a59bcb 0x5891c2cf 0xaeddcfd9 0x664d99c0 0xafd44014 0x930a0646 0x9215075a 0x3aa46f44 0x6ebc4dc 0xefc71c35 0x88ba2a84 0x60fdd240 0x2754257d 0x48681e79 0xf9ec85cd
+userdata 15 0xb2222898 0x5820f567 0x6f7b7947 0xdbff4830 0xae05ad2b 0x4d14453e 0xba632b36 0x2662afc 0x69d06ae4 0x536af632 0x5694100c 0x5c04148f 0x4b8805fd 0xe8674fa3 0xa6dbdae4
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 651.21 MiB | 643.86 MiB | -7.36 MiB | 111 -> 111 |
| `odm` | `main_a` | resized | 890.92 MiB | 885.24 MiB | -5.68 MiB | 1063 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.96 GiB | 2.97 GiB | +6.62 MiB | 1684 -> 1679 |
| `system` | `main_a` | resized | 782.67 MiB | 782.78 MiB | +116.0 KiB | 4010 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.31 MiB | 692.88 MiB | +580.0 KiB | 2375 -> 2377 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -1.38 MiB | 6039 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `04` | `05` |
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
| `odm` | `ro.odm.build.date` | `Mon Jan 13 03:03:37 UTC 2025` | `Mon Feb 10 08:31:55 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1736737417` | `1739176315` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Jan 13 03:03:37 UTC 2025` | `Mon Feb 10 08:31:55 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1736737417` | `1739176315` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `product` | `ro.product.build.date` | `Mon Jan 13 11:05:22 CST 2025` | `Mon Feb 10 16:29:51 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1736737522` | `1739176191` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.4.0.VNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `system` | `ro.build.date` | `Mon Jan 13 11:05:06 CST 2025` | `Mon Feb 10 16:29:36 CST 2025` |
| `system` | `ro.build.date.utc` | `1736737506` | `1739176176` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.2.0.VNERUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.4.0.VNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-434443-0gs5v-94m2j-3mjss` | `pangu-build-component-system-475294-1lr39-d0jnd-v5771` |
| `system` | `ro.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `system` | `ro.system.build.date` | `Mon Jan 13 11:05:06 CST 2025` | `Mon Feb 10 16:29:36 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1736737506` | `1739176176` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.4.0.VNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Jan 13 03:03:37 UTC 2025` | `Mon Feb 10 08:31:55 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1736737417` | `1739176315` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Jan 13 11:05:06 CST 2025` | `Mon Feb 10 16:29:36 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1736737506` | `1739176176` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.4.0.VNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Jan 13 03:03:37 UTC 2025` | `Mon Feb 10 08:31:55 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1736737417` | `1739176315` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Jan 13 03:03:37 UTC 2025` | `Mon Feb 10 08:31:55 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1736737417` | `1739176315` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.2.0.VNERUXM` | `OS2.0.4.0.VNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` |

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
<summary>APK & APEX changes (+0 / -1 / ~79)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.google.android.apps.turbo` | removed | `1.27.0.633116649.android` | -8.77 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | -28.0 KiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | -228.0 KiB |
| apk | `com.android.incallui` | updated | `4.0.1.129` -> `4.0.1.131` | 0 B |
| apk | `com.android.mms` | updated | `15.0.0.18` -> `15.0.0.22` | +28.2 KiB |
| apk | `com.mi.global.bbs` | updated | `5.3.33` -> `5.4.12` | -4.87 MiB |
| apk | `com.mi.global.shop` | updated | `4.11.0` -> `4.13.0` | -21.1 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.5` -> `13.33.10` | +13 B |
| apk | `com.xiaomi.calendar` | updated | `16.3.0` -> `16.4.0` | +4.1 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.82` -> `2.3.92` | +16.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `32.6.8.0` -> `36.0.2.0` | -3.85 MiB |
| apk | `com.android.camera` | updated | `5.3.000870.3` -> `5.3.001120.2` | +65.9 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `16.19.0` -> `16.24.0` | +97.1 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | -32.5 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.thememanager` | updated | `2.7.0.26-global` -> `2.7.3.39-global` | +16.45 MiB |
| apk | `com.android.vending` | updated | `42.4.22-31 [0] [PR] 663941805` -> `43.5.26-31 [0] [PR] 693462648` | +2.62 MiB |
| apk | `com.bsp.catchlog` | updated | `1.1.9` -> `1.2.1` | +24.0 KiB |
| apk | `com.facebook.appmanager` | updated | `108.0.21` -> `113.0.31` | +95.1 KiB |
| apk | `com.facebook.services` | updated | `108.0.21` -> `113.0.31` | -164.6 KiB |
| apk | `com.facebook.system` | updated | `108.0.21` -> `113.0.31` | -8.0 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.40.34.28.arm64` -> `15.46.36.ve.arm64` | -22.91 MiB |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.541450-stub` -> `1.2.543610-stub` | -260.5 KiB |
| apk | `com.google.android.videos` | updated | `4.39.1453.597601570.6-release` -> `4.39.2590.678247678.4-release` | -104.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.24` -> `3.1.0.26` | 0 B |
| apk | `com.milink.service` | updated | `16.1.0.4.bd49a63.3108703` -> `16.1.3.0.2501081010` | +586.9 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.3.32` -> `3.9.1` | -4.93 MiB |
| apk | `com.miui.aod` | updated | `DEV-2218.0.0.1-12161140` -> `DEV-2220.3.0.1-01031708` | +63.7 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.23.5` -> `1.12.1.6.25.0` | +68.9 KiB |
| apk | `com.miui.compass` | updated | `16.0.4.0` -> `16.0.6.0` | 0 B |
| apk | `com.miui.extraphoto` | updated | `2.0.15.2.0-global` -> `2.0.15.3.0-global` | +8 B |
| apk | `com.miui.gallery` | updated | `3.8.0.8-global` -> `3.8.0.10-global` | +15.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10386-12122207` -> `RELEASE-5.39.31.10629-01212034` | +76.8 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.21-global` -> `1.9.0.6-global` | +232.3 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024113006(MediaViewer-Global-ROM)` -> `v2025013002(MediaViewer-Global-ROM)` | +12.3 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `3.1.3.global` -> `3.1.4.global` | +40.1 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.3 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.2.8-ALPHA-12122118` -> `4.3.6-ALPHA-01211513` | +570.1 KiB |
| apk | `com.miui.notes` | updated | `1.1.4.8` -> `1.1.5.3` | +44.1 KiB |
| apk | `com.miui.phrase` | updated | `3.9.4` -> `3.9.9` | +115 B |
| apk | `com.miui.qr` | updated | `2024_11_29_10_01` -> `2024_12_25_16_22` | +8.1 KiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.1.5.0` -> `2.14.1.8.0` | 0 B |
| apk | `com.miui.securitycore` | updated | `2.1.8-2-241204` -> `2.2.1-2-241231` | +821.5 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-16.0.4.2` -> `G-16.0.4.5` | +32.2 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.05.28.17` -> `R-24.11.05.02` | +78.9 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2024111417` -> `2.3.1-2025010621` | +14.17 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.95.299.2984-phone` -> `14.96.147.4872-phone` | +4.0 KiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241023` -> `1.2.241025` | +485.5 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.54.0` -> `16.0.2.89.0` | +2.08 MiB |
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
<summary>Native ELF binaries & shared libraries (+9 / -1 / 1 DT_NEEDED changed, 152 rebuilt)</summary>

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
| `mi_ext` | 0 | 0 | 9 | 102 | 0 |
| `odm` | 107 | 4 | 67 | 992 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 58 | 63 | 149 | 1472 | 98 |
| `system` | 1 | 0 | 640 | 3370 | 581 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 2 | 0 | 360 | 2015 | 267 |
| `vendor` | 3 | 1 | 85 | 5953 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
