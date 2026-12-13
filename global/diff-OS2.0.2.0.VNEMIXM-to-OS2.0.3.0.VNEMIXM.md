# Firmware Diff: `OS2.0.2.0.VNEMIXM` -> `OS2.0.3.0.VNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| Build Date | 2024-12-19 | 2025-01-23 |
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
| APKs added / removed / updated | +0 / -1 / ~107 |
| APEX modules added / removed / updated | +0 / -0 / ~27 |
| Partition filesystem entries | +73 / -65 / ~1362 (14222 unchanged, 1000 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Wed Dec 18 15:07:34 UTC 2024
-ro.bootimage.build.date.utc=1734534454
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys
+ro.bootimage.build.date=Thu Jan 23 14:03:11 UTC 2025
+ro.bootimage.build.date.utc=1737640991
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.2.0.VNEMIXM
+ro.bootimage.build.version.incremental=OS2.0.3.0.VNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `2cb111e7685e` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `0773b49fbcc3` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `fc18fde82d7c` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `99e2d3271f83` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `09cefbe4809d` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `d0b44f331f54` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `b27d73b75ebe` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `2f7c76834f4f` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `f35f4f6a98c4` | - |
| `images/crclist.txt` | changed | 580 B | 581 B | +1 B | `ee9db837ecd2` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `a8710a2629ae` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `b1ab61c5a954` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `7055ad6f0906` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `8c160c70eac7` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `b9cf46b55d39` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `af381c0493ca` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `87a468678b90` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `3f87d5f29bdf` | `b2e4d4181_202412181512` -> `b2e4d41_202501231407` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `8866604be040` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `6a125c53e27d` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `52a6ec5c44f0` | - |
| `images/modem.img` | changed | 87.24 MiB | 87.23 MiB | -9.8 KiB | `1967afba47dc` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `0741e35dacd2` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `c0cd4b9fcdb1` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `f3f8e4db76b9` | `20241218-151209` -> `20250123-140757` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `167dc9b0f4f5` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `2146bcdf53b6` | - |
| `images/sparsecrclist.txt` | changed | 834 B | 882 B | +48 B | `b7c02e0992fe` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `d221324cc758` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2c4704abe56b` | - |
| `images/super.img` | changed | 7.61 GiB | 7.62 GiB | +5.14 MiB | `10fc6869c781` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2410dba62714` | - |
| `images/userdata.img` | changed | 1.34 GiB | 1.83 GiB | +501.47 MiB | `7d546ac8d397` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `ac5a963b453e` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `d18c2906ecee` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `1eb1149076f8` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `2dd3ff819c67` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1aa971a6784d` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `143f5a995001` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x7dffe3a3
-init_boot_a 0xa4e053df
-mcupm_a 0x5b454b92
-mcf_ota_a 0x99f16993
-gz_a 0x294effa4
-spmfw_a 0x50b62c80
-mvpu_algo_a 0x48b4c67e
-pi_img_a 0x801632c
-connsys_bt_a 0xdd8dfad5
-connsys_gnss_a 0x20ac6d7c
-vbmeta_vendor_a 0xcfa42ee7
-connsys_wifi_a 0xaadefeee
-preloader2 0x90171e85
-dtbo_a 0xf0fb0ac9
-gpueb_a 0x4d5304f8
-vbmeta_a 0x5abf9029
-scp_a 0xbe5ba230
-boot_a 0xe5b06e43
-preloader1 0x90171e85
-lk_a 0x4d88b0be
-ccu_a 0x9f1cae78
-vcp_a 0x8e837032
-apusys_a 0xdb6a1499
-dpm_a 0x3eda4db5
-sspm_a 0xdfdd5adf
-tee_a 0x89710522
-vbmeta_system_a 0x25e84436
-logo_a 0x68116857
+vendor_boot_a 0x16cbef78
+init_boot_a 0x93a90f4d
+mcupm_a 0xbc975afa
+mcf_ota_a 0x6c6df401
+gz_a 0x4e5d3dc0
+spmfw_a 0xf66bb40b
+mvpu_algo_a 0x7f6f8517
+pi_img_a 0x4f6d01a1
+connsys_bt_a 0x13236667
+connsys_gnss_a 0x9e25979b
+vbmeta_vendor_a 0x7851e877
+connsys_wifi_a 0xac34eafd
+preloader2 0x98055040
+dtbo_a 0x4fbbc76d
+gpueb_a 0x555b4c51
+vbmeta_a 0x25abb777
+scp_a 0xffb2eebb
+boot_a 0x27fc1a03
+preloader1 0x98055040
+lk_a 0x45aa6e22
+ccu_a 0xee631afe
+vcp_a 0x32f7c445
+apusys_a 0xd501e6be
+dpm_a 0x2c6ff237
+sspm_a 0x181f8f03
+tee_a 0x227278b9
+vbmeta_system_a 0xdc21c969
+logo_a 0xbab2679b
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x1c8e312e 0xbebe898e 0xe15951a0 0x7e00ae1 0xeb1ca10b 0xccafee9e 0x7f70b9a1 0x1a5b5af5 0x4f78f405 0x6a71a9a0 0x59cb21a2 0x702e4a08 0x59e446c5 0xf9dc18b9 0x952932cf 0xf68ec209 0x44676857 0x114ed846 0x7764363a 0xf8af4307 0xc434d0ad 0xc5756c54 0x9744b462 0x2f12e4a3 0x40851c6d 0x245af842 0x49ea76aa 0x41d0245 0x6aab62bc 0x3373d025 0xfe18e9ed 0x20a6f36c 0x744eea42 0x6265a2ae 0x997a48 0xbdfcda74 0xfcd636bb 0xa2ad0686 0xd7425009 0xd83cb6f0 0x14964312 0xe42da77e 0x293031d9 0xe5367710 0x9576a01c 0x194d3fcc 0x2aa61ce2 0x8fc412c4 0x83b9aedf 0xa005a173 0xcfdc6abe 0x832609cc 0x27568fc1 0xb247f6ab 0xa9ef9ac7 0x4ae0670d 0x875f6bef 0xffd44251 0x2cff3959 0xcf7ac280 0x1399aeb3 0x6fec6885
-userdata 11 0xabe8235d 0xd7c31a85 0x711d6457 0x91fe097e 0x143e2d59 0xfc59c43 0x614913fb 0x5adc38a7 0xd2e6cdc9 0x50824284 0x36b01063
+super 62 0xb1cb6dc2 0x5dfa17c1 0x9991ba9b 0x14852a71 0x3a5c2a39 0x259d0ae8 0x72c79bda 0xb8e10f4a 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8deff440 0x4f587313 0xe51c1a65 0x1bbc5e6b 0x3398ce27 0x9296389f 0xd51336a0 0x268ff889 0xd2bd01d1 0x5d65b420 0x69195ec5 0xfb000326 0xd8b3b053 0x7a909d54 0xf41cac3 0x8cccf594 0x41fb77ce 0x5b64c150 0x2a161f04 0x45e63f71 0x1ee7f7a7 0xc3830629 0x37c9d2b9 0x79684e89 0xa7607191 0xc7f43591 0x8af45b5c 0xac417854 0xf94aacbf 0xf6ca705c 0x8d7f3750 0x40ba4d52 0x1aa3365a 0x9ec8f4c7 0x7983da49 0xe22e0770 0x21e7d573 0x2dbd2432
+userdata 15 0x3dbea9aa 0x78c00bd8 0x9bea6453 0xed089cc2 0x95ceb2eb 0x3d8e4e33 0xc9eba84f 0xa0816d4c 0x96cae1c5 0xcee7452e 0x88df00d1 0x259821eb 0x3900b11e 0xeff5cbdd 0x12b2ad11
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 768.06 MiB | 759.57 MiB | -8.50 MiB | 152 -> 152 |
| `odm` | `main_a` | resized | 890.92 MiB | 890.95 MiB | +36.0 KiB | 1063 -> 1070 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.96 GiB | 2.97 GiB | +10.17 MiB | 1684 -> 1679 |
| `system` | `main_a` | resized | 780.01 MiB | 782.78 MiB | +2.77 MiB | 4010 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.31 MiB | 692.88 MiB | +576.0 KiB | 2375 -> 2377 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +148.0 KiB | 6039 -> 6042 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `06` | `07` |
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
| `odm` | `ro.odm.build.date` | `Wed Dec 18 15:07:34 UTC 2024` | `Thu Jan 23 14:03:11 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1734534454` | `1737640991` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Dec 18 15:07:34 UTC 2024` | `Thu Jan 23 14:03:11 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1734534454` | `1737640991` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `product` | `ro.product.build.date` | `Wed Dec 18 23:10:04 CST 2024` | `Thu Jan 23 22:01:33 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1734534604` | `1737640893` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `system` | `ro.build.date` | `Wed Dec 18 23:09:49 CST 2024` | `Thu Jan 23 22:01:17 CST 2025` |
| `system` | `ro.build.date.utc` | `1734534589` | `1737640877` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.2.0.VNEMIXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.3.0.VNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-391978-99fch-h4n4b-thp9g` | `pangu-build-component-system-457067-66rc1-2t1gc-2xbw7` |
| `system` | `ro.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `system` | `ro.system.build.date` | `Wed Dec 18 23:09:49 CST 2024` | `Thu Jan 23 22:01:17 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1734534589` | `1737640877` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Dec 18 15:07:34 UTC 2024` | `Thu Jan 23 14:03:11 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1734534454` | `1737640991` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Dec 18 23:09:49 CST 2024` | `Thu Jan 23 22:01:17 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1734534589` | `1737640877` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Dec 18 15:07:34 UTC 2024` | `Thu Jan 23 14:03:11 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1734534454` | `1737640991` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Dec 18 15:07:34 UTC 2024` | `Thu Jan 23 14:03:11 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1734534454` | `1737640991` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.2.0.VNEMIXM` | `OS2.0.3.0.VNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.3.0.VNEMIXM:user/release-keys` |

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
<summary>APK & APEX changes (+0 / -1 / ~134)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.google.android.apps.turbo` | removed | `1.27.0.633116649.android` | -8.77 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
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
| apk | `com.android.incallui` | updated | `4.0.1.128` -> `4.0.1.131` | +12.0 KiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20240806_01_RC02.phone_dynamic` -> `messages.android_20241029_00_RC01.phone_dynamic` | +3.39 MiB |
| apk | `com.google.android.contacts` | updated | `4.40.48.672619802` -> `4.40.48.672619802` | 0 B |
| apk | `com.mi.global.bbs` | updated | `5.3.33` -> `5.4.12` | -4.87 MiB |
| apk | `com.mi.global.shop` | updated | `4.11.0` -> `4.13.0` | -21.1 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.24.6` -> `13.33.10` | -3.66 MiB |
| apk | `com.miui.euicc` | updated | `3.0.4` -> `3.0.8` | +56 B |
| apk | `com.miui.videoplayer` | updated | `2025022504(MiVideo-GROM)` -> `2025022506(MiVideo-GROM)` | +8.1 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.2.6` -> `16.4.0` | +378.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.80` -> `2.3.92` | +20.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `32.6.8.0` -> `36.0.2.0` | -3.85 MiB |
| apk | `com.android.camera` | updated | `5.3.000790.0` -> `5.3.001120.2` | +135.6 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.chrome` | updated | `128.0.6613.127` -> `130.0.6723.86` | +1.06 MiB |
| apk | `com.android.deskclock` | updated | `16.19.0` -> `16.24.0` | +97.1 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | -32.5 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.thememanager` | updated | `2.7.0.24-global` -> `2.7.3.39-global` | +18.28 MiB |
| apk | `com.android.updater` | updated | `8.8.3` -> `8.8.4` | +1.15 MiB |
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
| apk | `com.miui.miwallpaper` | updated | `4.2.6-ALPHA-11271601` -> `4.3.6-ALPHA-01211513` | +2.24 MiB |
| apk | `com.miui.notes` | updated | `1.1.4.8` -> `1.1.5.3` | +44.1 KiB |
| apk | `com.miui.phrase` | updated | `3.9.3` -> `3.9.9` | +115 B |
| apk | `com.miui.qr` | updated | `2024_11_29_10_01` -> `2024_12_25_16_22` | +8.1 KiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.1.5.0` -> `2.14.1.8.0` | 0 B |
| apk | `com.miui.securitycenter` | updated | `10.2.5-241105.1.1` -> `10.4.1-241206.1.1` | +1.03 MiB |
| apk | `com.miui.securitycore` | updated | `2.1.7-2-241118` -> `2.2.1-2-241231` | +829.2 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-16.0.4.2` -> `G-16.0.4.5` | +32.2 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.05.28.17` -> `R-24.11.05.02` | +78.9 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2024111417` -> `2.3.1-2025010621` | +14.17 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.95.299.2984-phone` -> `14.96.147.4872-phone` | +4.0 KiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241023` -> `1.2.241025` | +485.5 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.53.0` -> `16.0.2.89.0` | +2.08 MiB |
| apk | `android` | updated | `15` -> `15` | 0 B |
| apk | `com.android.bips` | updated | `15` -> `15` | 0 B |
| apk | `com.android.cameraextensions` | updated | `15` -> `15` | 0 B |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | +28.0 KiB |
| apk | `com.android.providers.contacts` | updated | `15` -> `15` | +8.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `350820380` -> `351010020` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `15` -> `15` | +73.4 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `350820440` -> `351012120` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `15` -> `15` | -239.3 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `350820380` -> `351010000` | +32.0 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `15` -> `15` | +12.1 KiB |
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
<summary>Native ELF binaries & shared libraries (+8 / -0 / 3 DT_NEEDED changed, 89 rebuilt)</summary>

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
| `mi_ext` | 2 | 2 | 12 | 138 | 0 |
| `odm` | 7 | 0 | 47 | 1016 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 58 | 63 | 162 | 1459 | 100 |
| `system` | 1 | 0 | 736 | 3274 | 633 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 2 | 0 | 360 | 2015 | 267 |
| `vendor` | 3 | 0 | 40 | 5999 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
