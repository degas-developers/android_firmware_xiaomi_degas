# Firmware Diff: `OS2.0.2.0.VNEEUXM` -> `OS2.0.5.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| Build Date | 2024-11-27 | 2025-01-20 |
| HyperOS | 2.0 | 2.0 |
| Android | 15.0 | 15.0 |
| Security Patch | 2024-11-01 | 2025-01-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 11 functional (39 build-metadata props) |
| VINTF HAL changes | 2 |
| APKs added / removed / updated | +0 / -2 / ~182 |
| APEX modules added / removed / updated | +0 / -0 / ~30 |
| Partition filesystem entries | +78 / -67 / ~1455 (14258 unchanged, 1008 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Tue Nov 26 16:21:50 UTC 2024
-ro.bootimage.build.date.utc=1732638110
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Sun Jan 19 16:32:21 UTC 2025
+ro.bootimage.build.date.utc=1737304341
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.2.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.5.0.VNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `fdfcf8f2a1a0` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `49b139187d08` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `31b145247219` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `6ed16315c11e` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `d731b650f101` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `1b45c4acd4eb` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `c6b38a35b0d7` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `264ba33d4ae7` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `44bc97842721` | - |
| `images/crclist.txt` | changed | 579 B | 579 B | 0 B | `316b023899e6` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `19bb432ddecd` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `b0af2d75a73a` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `9242dd3c0d0a` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `6fe114a2d9c7` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `30dc97ff9b7e` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `4b639cf74afc` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f1d37faee5f2` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `1d4c89eccb3b` | `b2e4d4181_202411261626` -> `b2e4d41_202501191637` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `a23ba08f53d2` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `c192cf600160` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `0312e6534400` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | -3.9 KiB | `cf195bc4d923` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P60`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P60_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `27d038687e9c` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `0ba19c5323a6` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `9ea35fe3a3c7` | `20241126-162643` -> `20250119-163716` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `b7bfea048a68` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `ea4921d9104c` | - |
| `images/sparsecrclist.txt` | changed | 809 B | 836 B | +27 B | `b3f546ade9cd` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `9d2d707bf90d` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `4a4f7ddaad74` | - |
| `images/super.img` | changed | 7.74 GiB | 7.72 GiB | -12.31 MiB | `1e33a35238ae` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `3adf7c32c136` | - |
| `images/userdata.img` | changed | 926.54 MiB | 1.22 GiB | +324.95 MiB | `a60f5b987381` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `1219d1516124` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9643b166ae18` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `ddbb493a65ec` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `17d6a0f38de3` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `bc456d4381c6` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `fcbc89206fb0` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x53c657d2
-init_boot_a 0x98963857
-mcupm_a 0x13a6175c
-mcf_ota_a 0xf026b562
-gz_a 0x215d62ee
-spmfw_a 0xbe149e61
-mvpu_algo_a 0x366650bc
-pi_img_a 0x6426b649
-connsys_bt_a 0x232d5a91
-connsys_gnss_a 0x1250e040
-vbmeta_vendor_a 0x8477041d
-connsys_wifi_a 0xbfe2f99d
-preloader2 0x421e2078
-dtbo_a 0x5cd35488
-gpueb_a 0x712abafb
-vbmeta_a 0x9dd6d373
-scp_a 0xa345f677
-boot_a 0x71752495
-preloader1 0x421e2078
-lk_a 0x45986065
-ccu_a 0xfaeaa08e
-vcp_a 0x730be80
-apusys_a 0xf271881c
-dpm_a 0x52f9e01b
-sspm_a 0xd2873207
-tee_a 0x71b8e3fe
-vbmeta_system_a 0xb22d45b
-logo_a 0x9a371686
+vendor_boot_a 0x8e8b320b
+init_boot_a 0x224dc54b
+mcupm_a 0x3760878d
+mcf_ota_a 0xa08446b1
+gz_a 0xbced42f7
+spmfw_a 0xcf9e577c
+mvpu_algo_a 0x81872e6a
+pi_img_a 0x8e360feb
+connsys_bt_a 0xfc1abf25
+connsys_gnss_a 0xf366040
+vbmeta_vendor_a 0x2e5109f9
+connsys_wifi_a 0x63c16c50
+preloader2 0x1e6cb13f
+dtbo_a 0xeb533173
+gpueb_a 0xc73a1a6
+vbmeta_a 0xe6ef404e
+scp_a 0x82022019
+boot_a 0x913ac0ba
+preloader1 0x1e6cb13f
+lk_a 0x2e48d16c
+ccu_a 0x769e4f89
+vcp_a 0xd6f07686
+apusys_a 0xd1ab2263
+dpm_a 0x332880a6
+sspm_a 0x136813aa
+tee_a 0x51c88e88
+vbmeta_system_a 0xa7daa4ef
+logo_a 0xdc08079c
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0x828746d2 0xbebe898e 0xe15951a0 0x7e00ae1 0xeb1ca10b 0xccafee9e 0x6d83454b 0x215ddf73 0x12129948 0x18e8bc12 0x7cbfe87f 0x2af86bd9 0x64a85e4b 0xd554e6b0 0x97b55d34 0x33f90e3e 0x5ccab008 0x96089722 0x1206736 0xee78370c 0x244f362c 0x369ae2b6 0xfe7947c1 0xb8132179 0x1814a5a3 0x4537d85f 0xc70002eb 0x5e442038 0x604a7425 0xceed4622 0x464ef561 0xd46178bc 0x795f6f67 0x4bf49507 0xa5e9736 0xc2349a9c 0xffebddaa 0x20bb0e96 0xf007ffea 0x55f8bceb 0xfd439ad4 0xf3e4144 0x44684831 0xdb3c1a6a 0x5c935726 0xf93a021f 0x202d36b8 0x23b4a1f2 0xb7a6f75f 0x812f102a 0xcb4f1e5f 0xf57ade3 0x5ee0ebfb 0x6cddfaa4 0x2d3b4ab2 0x6ed78de2 0xdd838fc2 0x7bbfb86d 0xf8b7e92f 0xd85d4e74 0xf4bd982e 0xddacfed8 0xd719298
-userdata 8 0x10d0ca5 0x9e9d41ac 0xeefba8c1 0xefd8ba0f 0xc786b9c9 0xdfb0cc6e 0xedc06ca0 0xda1d7c4d
+super 63 0x65618fac 0x5dfa17c1 0x9991ba9b 0x14852a71 0x3a5c2a39 0x259d0ae8 0x3d7c112a 0x20ebb617 0x32da629a 0xfb61efc 0x20d13cde 0x9b56d757 0x192e8ad7 0x76513c7f 0xe44df89e 0x9de3b333 0x3ce70b15 0x2f432f4b 0x4866cd7d 0x7a96dce5 0x82d7da30 0x3af68dad 0x284c3d1 0x8f9c12c2 0xd2317915 0x26a8b423 0x61ef5acb 0x96512b6e 0x2ade6ec8 0xa8f1bb52 0xe810e494 0xccacfea 0x7db773eb 0xe25add0d 0x62449e5e 0x3ce44eb4 0xeacc5483 0x6e01b5df 0xe010ab35 0x54065af5 0x626e258f 0xddb90c31 0xd45e756d 0x42492de5 0xfbf48f53 0x24ed9e44 0x6180b969 0x57acc77b 0x4925e6dd 0xae216fb0 0x5be2b022 0x324837ee 0x2347e541 0xa49b7b1e 0xf136bfe3 0x42ecba7b 0x3079ae8e 0x6877c11c 0xcc6aae7b 0x2f011839 0x6d961e43 0xf0c3a58d 0x2d38c550
+userdata 10 0xd049e3a1 0x4a96bde0 0x73235cb8 0x8867ed8b 0xabcf999b 0x8f2d7c31 0x37eb6962 0xe3c3c06a 0x48955eb7 0x612c542c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 794.98 MiB | 779.89 MiB | -15.08 MiB | 267 -> 267 |
| `odm` | `main_a` | resized | 890.92 MiB | 890.95 MiB | +36.0 KiB | 1063 -> 1070 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.04 GiB | 3.05 GiB | +12.40 MiB | 1687 -> 1685 |
| `system` | `main_a` | resized | 784.42 MiB | 782.78 MiB | -1.64 MiB | 4010 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 706.88 MiB | 698.74 MiB | -8.14 MiB | 2388 -> 2390 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +140.0 KiB | 6039 -> 6042 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.flavor` | added | - | `phone` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `07` | `08` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202409` | `15_202411` |
| `product` | `ro.trackingId.com.lzd.appid` | removed | `/cust/etc/ariseconfiginfo` | - |
| `system` | `ro.build.version.security_patch` | changed | `2024-11-01` | `2025-01-01` |
| `system` | `ro.product.locale` | changed | `en-US` | `en-GB` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-11-01` | `2025-01-01` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `degas` | `Xiaomi 14T` |
| `odm` (`etc/degas_jpkd_3.19.1.prop`) | `ro.product.vendor.name` | added | - | `XIG07` |
| `odm` (`etc/degas_jpkd_3.19.2.prop`) | `ro.product.vendor.name` | added | - | `XIG07` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Nov 26 16:21:50 UTC 2024` | `Sun Jan 19 16:32:21 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1732638110` | `1737304341` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Nov 26 16:21:50 UTC 2024` | `Sun Jan 19 16:32:21 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1732638110` | `1737304341` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Wed Nov 27 00:26:09 CST 2024` | `Mon Jan 20 00:30:26 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1732638369` | `1737304226` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `system` | `ro.build.date` | `Wed Nov 27 00:25:56 CST 2024` | `Mon Jan 20 00:30:12 CST 2025` |
| `system` | `ro.build.date.utc` | `1732638356` | `1737304212` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.2.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.5.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-344741-hx35v-lcjd3-c8zhh` | `pangu-build-component-system-447350-7rflv-qd8x2-hbf0f` |
| `system` | `ro.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Wed Nov 27 00:25:56 CST 2024` | `Mon Jan 20 00:30:12 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1732638356` | `1737304212` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Nov 26 16:21:50 UTC 2024` | `Sun Jan 19 16:32:21 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1732638110` | `1737304341` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Nov 27 00:25:56 CST 2024` | `Mon Jan 20 00:30:12 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1732638356` | `1737304212` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Nov 26 16:21:50 UTC 2024` | `Sun Jan 19 16:32:21 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1732638110` | `1737304341` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Nov 26 16:21:50 UTC 2024` | `Sun Jan 19 16:32:21 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1732638110` | `1737304341` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.2.0.VNEEUXM` | `OS2.0.5.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` |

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
<summary>APK & APEX changes (+0 / -2 / ~212)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.google.android.apps.podcasts` | removed | `1.0.0.530731879` | -3.22 MiB |
| apk | `com.google.android.apps.turbo` | removed | `1.27.0.633116649.android` | -8.77 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | -332.0 KiB |
| apex | `com.android.nfcservices` | updated | `352090000` -> `352090000` | -148.0 KiB |
| apex | `com.android.rkpd` | updated | `352090000` -> `352090000` | -8.0 KiB |
| apex | `com.android.uwb` | updated | `352090000` -> `352090000` | -4.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | -28.0 KiB |
| apex | `com.google.android.adbd` | updated | `350820380` -> `351010000` | -124.0 KiB |
| apex | `com.google.android.adservices` | updated | `350820260` -> `351017080` | +52.0 KiB |
| apex | `com.google.android.appsearch` | updated | `350820380` -> `351010000` | -16.0 KiB |
| apex | `com.google.android.art` | updated | `350820380` -> `351011240` | +172.0 KiB |
| apex | `com.google.android.cellbroadcast` | updated | `350820380` -> `351011020` | +28.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `350820380` -> `351010000` | -4.0 KiB |
| apex | `com.google.android.conscrypt` | updated | `350820380` -> `351010000` | -96.0 KiB |
| apex | `com.google.android.extservices` | updated | `350820383` -> `350912023` | 0 B |
| apex | `com.google.android.healthfitness` | updated | `350820380` -> `351016140` | +148.0 KiB |
| apex | `com.google.android.ipsec` | updated | `350820380` -> `351010000` | 0 B |
| apex | `com.google.android.media` | updated | `350820380` -> `350914000` | +4.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `350820380` -> `350914020` | +12.0 KiB |
| apex | `com.google.android.mediaprovider` | updated | `350820380` -> `351013100` | +2.03 MiB |
| apex | `com.google.android.neuralnetworks` | updated | `350820380` -> `351010000` | -88.0 KiB |
| apex | `com.google.android.ondevicepersonalization` | updated | `350820260` -> `351020000` | -140.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `350820260` -> `350911020` | +8.0 KiB |
| apex | `com.google.android.permission` | updated | `350820380` -> `351014000` | +68.0 KiB |
| apex | `com.google.android.resolv` | updated | `350820380` -> `351011000` | -76.0 KiB |
| apex | `com.google.android.scheduling` | updated | `350820380` -> `351010000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `350820380` -> `350910000` | -4.0 KiB |
| apex | `com.google.android.tethering` | updated | `350820380` -> `351010220` | +472.0 KiB |
| apex | `com.google.android.tzdata6` | updated | `350820260` -> `351010000` | 0 B |
| apex | `com.google.android.wifi` | updated | `350820380` -> `351010040` | +24.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `350728000` -> `351061000` | -52.0 KiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | -228.0 KiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20240806_01_RC02.phone_dynamic` -> `messages.android_20241029_00_RC01.phone_dynamic` | +3.39 MiB |
| apk | `com.google.android.apps.setupwizard.searchselector` | updated | `1.34.639843580` -> `1.35.686757925` | +674.5 KiB |
| apk | `com.google.android.contacts` | updated | `4.40.48.672619802` -> `4.40.48.672619802` | 0 B |
| apk | `com.mi.global.bbs` | updated | `5.3.33` -> `5.4.12` | -4.87 MiB |
| apk | `com.mi.global.shop` | updated | `4.9.28` -> `4.13.0` | -2.99 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.24.6` -> `13.33.10` | -3.66 MiB |
| apk | `com.miui.euicc` | updated | `3.0.4` -> `3.0.8` | +56 B |
| apk | `com.miui.huanji` | updated | `4.4.0.8-OS2` -> `4.4.1.6` | -1.08 MiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.6` -> `3.6.7.9` | +591.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.68` -> `2.3.82` | +8.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `32.6.8.0` -> `36.0.1.2` | -3.81 MiB |
| apk | `com.android.camera` | updated | `5.3.000690.0` -> `5.3.001100.0` | +648.3 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.chrome` | updated | `128.0.6613.127` -> `130.0.6723.86` | +1.06 MiB |
| apk | `com.android.deskclock` | updated | `16.18.0` -> `16.24.0` | +57.1 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | -33.0 KiB |
| apk | `com.android.providers.downloads.ui` | updated | `24.09.06.104` -> `24.09.06.106` | +8.0 KiB |
| apk | `com.android.soundrecorder` | updated | `6.1.2` -> `6.1.2.3` | -591.6 KiB |
| apk | `com.android.thememanager` | updated | `2.7.0.24-global` -> `2.7.3.38-global` | +18.30 MiB |
| apk | `com.android.updater` | updated | `8.8.0` -> `8.8.4` | +1.18 MiB |
| apk | `com.android.vending` | updated | `42.4.22-31 [0] [PR] 663941805` -> `43.5.26-31 [0] [PR] 693462648` | +2.62 MiB |
| apk | `com.bsp.catchlog` | updated | `1.1.9` -> `1.2.1` | +24.0 KiB |
| apk | `com.facebook.appmanager` | updated | `108.0.21` -> `113.0.31` | +95.1 KiB |
| apk | `com.facebook.services` | updated | `108.0.21` -> `113.0.31` | -164.6 KiB |
| apk | `com.facebook.system` | updated | `108.0.21` -> `113.0.31` | -8.0 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.40.34.28.arm64` -> `15.46.36.ve.arm64` | -22.91 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-07-01S+` -> `2024-10-01S+` | 0 B |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.541450-stub` -> `1.2.543610-stub` | -260.5 KiB |
| apk | `com.google.android.trichromelibrary` | updated | `128.0.6613.127` -> `130.0.6723.86` | -5.72 MiB |
| apk | `com.google.android.videos` | updated | `4.39.1453.597601570.6-release` -> `4.39.2590.678247678.4-release` | -104.2 KiB |
| apk | `com.google.android.webview` | updated | `128.0.6613.127` -> `130.0.6723.86` | +842.3 KiB |
| apk | `com.google.mainline.adservices` | updated | `2024-07-01T+` -> `2024-10-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2024-07-01S+` -> `2024-10-01S+` | 0 B |
| apk | `com.mi.globallayout` | updated | `3.1.0.20` -> `3.1.0.26` | +4.1 KiB |
| apk | `com.milink.service` | updated | `16.1.0.3.6b5f7bc.3103273` -> `16.1.1.1.2412251502` | +507.0 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.3.31` -> `3.9.1` | -3.25 MiB |
| apk | `com.miui.aod` | updated | `DEV-2215.2.0.1-11261454` -> `DEV-2220.3.0.1-01031708` | -732.5 KiB |
| apk | `com.miui.backup` | updated | `6.5.3.2-OS2` -> `6.5.3.7-OS2` | +36.0 KiB |
| apk | `com.miui.cit` | updated | `0.7.8` -> `0.8.9` | +39.9 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.23.0` -> `1.12.1.6.24.0` | +36.0 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.4.00` -> `1.12.0.4.15` | +44.0 KiB |
| apk | `com.miui.compass` | updated | `16.0.4.0` -> `16.0.6.0` | 0 B |
| apk | `com.miui.core` | updated | `1.20.2.5-1` -> `1.20.2.5-3` | +4.0 KiB |
| apk | `com.miui.gallery` | updated | `3.8.0.6-global` -> `3.8.0.10-global` | +2.3 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10242-11152113` -> `RELEASE-5.39.31.10615-01101650` | +144.9 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.20.1-global` -> `1.9.0.6-global` | +296.2 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024113004(MediaViewer-Global-ROM)` -> `v2024123003(MediaViewer-Global-ROM)` | +15.8 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.5` -> `1.12.0.1.15` | 0 B |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.3 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.2.4-ALPHA-11151622` -> `4.3.4-ALPHA-01110908` | +2.05 MiB |
| apk | `com.miui.phrase` | updated | `3.9.0` -> `3.9.9` | +32.1 KiB |
| apk | `com.miui.qr` | updated | `2024_10_30_07_01` -> `2024_12_25_16_22` | +12.1 KiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.1.5.0` -> `2.14.1.8.0` | 0 B |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.121-10111728` -> `RELEASE-1.4.2.128-12042055` | -123.6 KiB |
| apk | `com.miui.securitycenter` | updated | `10.2.5-241105.1.1` -> `10.4.1-241206.1.1` | +1.03 MiB |
| apk | `com.miui.securitycore` | updated | `2.1.6-2-241107` -> `2.2.1-2-241231` | +829.1 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.videoplayer` | updated | `2025022503(MiVideo-GROM)` -> `2025022506(MiVideo-GROM)` | +1.82 MiB |
| apk | `com.miui.weather2` | updated | `G-16.0.4.1` -> `G-16.0.4.4` | +24.2 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.05.28.16` -> `R-24.11.05.02` | +86.9 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.4` -> `2.0.6` | -10.8 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2024111417` -> `2.3.1-2025010621` | +14.17 MiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.1.120.10` -> `4.1.124.10` | -18.8 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.20` -> `global-16.00.24` | -67.7 KiB |
| apk | `com.xiaomi.misettings` | updated | `14.95.284.7176-phone` -> `14.96.147.4872-phone` | +4.0 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.24.0` -> `16.0.2.80.0` | +2.04 MiB |
| apk | `android` | updated | `15` -> `15` | -3.87 MiB |
| apk | `com.android.DeviceAsWebcam` | updated | `15` -> `15` | -60.0 KiB |
| apk | `com.android.apps.tag` | updated | `1.1` -> `1.1` | -28.0 KiB |
| apk | `com.android.avatarpicker` | updated | `15` -> `15` | -152.0 KiB |
| apk | `com.android.backupconfirm` | updated | `15` -> `15` | -44.0 KiB |
| apk | `com.android.bips` | updated | `15` -> `15` | -68.0 KiB |
| apk | `com.android.bluetoothmidiservice` | updated | `15` -> `15` | 0 B |
| apk | `com.android.bookmarkprovider` | updated | `15` -> `15` | 0 B |
| apk | `com.android.calllogbackup` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.cameraextensions` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.carrierdefaultapp` | updated | `15` -> `15` | -28.0 KiB |
| apk | `com.android.cellbroadcastreceiver` | updated | `R-initial` -> `R-initial` | -24.0 KiB |
| apk | `com.android.certinstaller` | updated | `15` -> `15` | -88.0 KiB |
| apk | `com.android.companiondevicemanager` | updated | `15` -> `15` | -124.0 KiB |
| apk | `com.android.credentialmanager` | updated | `15` -> `15` | -216.0 KiB |
| apk | `com.android.devicediagnostics` | updated | `15` -> `15` | -1.25 MiB |
| apk | `com.android.dreams.basic` | updated | `15` -> `15` | 0 B |
| apk | `com.android.dynsystem` | updated | `15` -> `15` | -20.0 KiB |
| apk | `com.android.egg` | updated | `1.0` -> `1.0` | -8.0 KiB |
| apk | `com.android.externalstorage` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | -128.0 KiB |
| apk | `com.android.inputdevices` | updated | `15` -> `15` | -36.0 KiB |
| apk | `com.android.keychain` | updated | `15` -> `15` | -108.0 KiB |
| apk | `com.android.location.fused` | updated | `15` -> `15` | 0 B |
| apk | `com.android.managedprovisioning` | updated | `15` -> `15` | -268.0 KiB |
| apk | `com.android.mtp` | updated | `15` -> `15` | -36.0 KiB |
| apk | `com.android.musicfx` | updated | `1.4` -> `1.4` | -16.0 KiB |
| apk | `com.android.pacprocessor` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | -4.63 MiB |
| apk | `com.android.providers.blockednumber` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.providers.calendar` | updated | `15.0.1.0` -> `15.0.1.0` | -28.0 KiB |
| apk | `com.android.providers.contactkeys` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.providers.contacts` | updated | `15` -> `15` | -28.0 KiB |
| apk | `com.android.providers.downloads` | updated | `24.04.12.102` -> `24.04.12.102` | -80.0 KiB |
| apk | `com.android.providers.media` | updated | `15` -> `15` | -24.0 KiB |
| apk | `com.android.providers.settings` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.providers.telephony` | updated | `15` -> `15` | -8.0 KiB |
| apk | `com.android.providers.userdictionary` | updated | `15` -> `15` | -4.0 KiB |
| apk | `com.android.proxyhandler` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | -308.0 KiB |
| apk | `com.android.shell` | updated | `15` -> `15` | -40.0 KiB |
| apk | `com.android.simappdialog` | updated | `15` -> `15` | -20.0 KiB |
| apk | `com.android.soundpicker` | updated | `15` -> `15` | -32.0 KiB |
| apk | `com.android.statementservice` | updated | `1.0` -> `1.0` | -24.0 KiB |
| apk | `com.android.stk (Stk.apk)` | updated | `15` -> `15` | -112.0 KiB |
| apk | `com.android.stk (Stk1.apk)` | updated | `15` -> `15` | -92.0 KiB |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | -240.0 KiB |
| apk | `com.android.wallpaper.livepicker` | updated | `15` -> `15` | -120.0 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| ... | `... and 62 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+8 / -0 / 3 DT_NEEDED changed, 88 rebuilt)</summary>

- Added `odm/bin/payjoyca` (aarch64)
- Added `odm/bin/payjoyca_test` (aarch64)
- Added `odm/lib/libmpayjoy.so` (arm)
- Added `odm/lib64/libmpayjoy.so` (aarch64)
- Added `system/system/lib64/libbyteorder.dylib.so` (aarch64)
- Added `system_ext/lib64/vendor.xiaomi.hardware.quickcamera-V1-ndk.so` (aarch64)
- Added `vendor/lib/vendor.xiaomi.hardware.mpayjoyca-V1-ndk.so` (arm)
- Added `vendor/lib64/vendor.xiaomi.hardware.mpayjoyca-V1-ndk.so` (aarch64)
- Dependencies changed `system_ext/lib64/libcameraopt.so`: +vendor.xiaomi.hardware.quickcamera-V1-ndk.so
- Dependencies changed `vendor/lib64/libcom.xiaomi.sensorpolicy.so`: +libmtkcam.atmseventmgr.so
- Dependencies changed `vendor/lib64/mt6897/libmgr3a.adapt.so`: +libmtkcam.atmseventmgr.so

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 4 | 12 | 251 | 0 |
| `odm` | 7 | 0 | 47 | 1016 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 61 | 63 | 179 | 1445 | 105 |
| `system` | 1 | 0 | 779 | 3231 | 633 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 2 | 0 | 394 | 1994 | 270 |
| `vendor` | 3 | 0 | 39 | 6000 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |

> Note: 1 diff hunk/table section(s) were truncated in Markdown/JSON (`packages:updated_md_table`).
