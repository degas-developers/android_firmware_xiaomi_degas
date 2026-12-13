# Firmware Diff: `OS3.0.305.0.WNEEUXM` -> `OS3.0.306.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| Build Date | 2026-07-28 | 2026-09-16 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-08-01 | 2026-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~13 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +0 / -0 / ~1085 (15833 unchanged, 915 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.157-android14-11-g817c5bb85e20 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

</details>

<details>
<summary>Ramdisk config diffs (1 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -9,11 +9,11 @@
 ro.product.bootimage.name=missi
 ro.product.exaid.supported=false
-ro.bootimage.build.date=Tue Jul 28 15:31:48 CST 2026
-ro.bootimage.build.date.utc=1785223908
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Wed Sep 16 21:41:44 CST 2026
+ro.bootimage.build.date.utc=1789566104
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.305.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.306.0.WNEEUXM
 ro.bootimage.build.version.release=16
 ro.bootimage.build.version.release_or_codename=16
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `9a50db3f0f5e` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `34d5602d3110` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `c2e6952e72ee` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8c976dc2204c` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `da6b267d2794` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `934b05ca9714` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `c6cc62b1444d` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `95512317e85d` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `06cdbfa99769` | - |
| `images/crclist.txt` | changed | 580 B | 580 B | 0 B | `9518a36f3e7f` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `5a2961b80c98` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `70c684f584a5` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `5630f0cd6044` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `dd46fa7e1e38` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d09bbb3b95f1` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `3cddd3b3062b` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `35dc620e761f` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `8826d0a278b7` | `84c6ff760_202607280738` -> `84c6ff760_202609161344` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `039f784c174a` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `765f0a34fbed` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `558258142360` | - |
| `images/modem.img` | changed | 87.35 MiB | 87.35 MiB | -848 B | `7e9ba3514d08` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `e0e8ba4a7d07` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7dd12d8762f2` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `9e39d4ec1c68` | `20260728-073856` -> `20260916-134459` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `6eb33c423c76` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `62659421ddbe` | - |
| `images/sparsecrclist.txt` | changed | 858 B | 856 B | -2 B | `48715bbd817a` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `645600a47129` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `6418967fbccb` | - |
| `images/super.img` | changed | 8.33 GiB | 8.33 GiB | +5.14 MiB | `6908a910fcd0` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `154d37cd875e` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `7cd7017bfcff` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `3c75c8152fe3` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c81e64e55802` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `be8dd6e8316c` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `1437ee952291` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `c9b60486ad30` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `f44ee27911e6` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xdb4bc2d8
-init_boot_a 0x711fbb97
-mcupm_a 0xb08dcd57
-mcf_ota_a 0xd4ab67fc
-gz_a 0xabe661d5
-spmfw_a 0x6783931d
-mvpu_algo_a 0x1deab5f2
-pi_img_a 0x4b3d416b
-connsys_bt_a 0x6f2ba87f
-connsys_gnss_a 0x7bf09f5d
-vbmeta_vendor_a 0xa4804e52
-connsys_wifi_a 0xb63e460e
-preloader2 0xb2a62b25
-dtbo_a 0xd320d89c
-gpueb_a 0x42e4ef39
-vbmeta_a 0x2c8b8594
-scp_a 0x624ed69d
-boot_a 0x9da1e26f
-preloader1 0xb2a62b25
-lk_a 0xa6dbc6ef
-ccu_a 0x8fa366c
-vcp_a 0x9855c5b3
-apusys_a 0x3b6a18bd
-dpm_a 0x8400332c
-sspm_a 0x5f2ac033
-tee_a 0x4746fa82
-vbmeta_system_a 0xa7a0818b
-logo_a 0xcd356efb
+vendor_boot_a 0xd4418c70
+init_boot_a 0x79a031dd
+mcupm_a 0xb9845e6f
+mcf_ota_a 0x79eb8fcd
+gz_a 0x64244295
+spmfw_a 0x271059f
+mvpu_algo_a 0x5465d749
+pi_img_a 0x36e553eb
+connsys_bt_a 0x2925cb57
+connsys_gnss_a 0x8315b7d2
+vbmeta_vendor_a 0xd1503092
+connsys_wifi_a 0x945615f3
+preloader2 0x5c5c2101
+dtbo_a 0x5ebde3bd
+gpueb_a 0x45027be7
+vbmeta_a 0x1b6ea1c7
+scp_a 0x77f54cd6
+boot_a 0x46a51747
+preloader1 0x5c5c2101
+lk_a 0x37a27fa7
+ccu_a 0x7e69c0bb
+vcp_a 0xfdf7e87e
+apusys_a 0x568a8045
+dpm_a 0xc4f10d2f
+sspm_a 0x25855796
+tee_a 0x30e961c1
+vbmeta_system_a 0xff7b8c07
+logo_a 0xf5f0c42e
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x6504b8ff 0x80471780 0x12e95cd6 0x6531fc0 0x40b78aa9 0x84e805d1 0x7c96cf9a 0x92a40fa5 0xd8954768 0x98dad28a 0x2e58e5a0 0x89083dc7 0xd57eb07e 0x5399db83 0x5cde8e29 0x88c256dd 0xe5da8111 0x8d18383d 0xd5cbd3a1 0xf1fca848 0x2f1e168d 0xc64f4a40 0xf7f51132 0x9f69408b 0x1ba0566e 0x6702978b 0x50227fa6 0xd8b45822 0x8ca44d57 0xb81ec024 0x9d531bf6 0xad155bad 0x8942ddd7 0xd7a57fa8 0x8a2d4373 0xb30d8779 0xa576ec68 0x4a1bcd80 0xe05e313c 0xb7bc6fd6 0xfd24bc53 0x77b5e608 0x77fb85a6 0x51d602bc 0x25644eaf 0xf2b98a53 0x2847ead5 0x64b6eaf1 0x81ab819b 0x37679988 0xbcc5a654 0xd4bb89d7 0x633253f6 0x9909ad38 0x68ea3fca 0x634ef7f8 0xfb9bd56d 0x529af15c 0x55580dc 0xeb49d5e7 0xeba51f83 0x23365263 0x609ef0b9 0x597d939e 0x7b221679 0x4d6bde2f 0x75a92a99
-userdata 8 0xc57468e9 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 67 0x19f44714 0x80471780 0x12e95cd6 0x6531fc0 0x40b78aa9 0x84e805d1 0xb8c48c41 0x2b287cc6 0x4773bfb6 0xeefe6843 0xa3cfb56c 0x45127610 0xfd3e43d4 0x6e3f141d 0x7b9df96 0xde0c35d0 0xa4319052 0x159a66dd 0x6baae409 0xc6c79e28 0x380adfd4 0x95b60572 0xd90a712e 0x3953a7aa 0x62a4d68 0x9ad17471 0x3f6b46d3 0xe5a1bb26 0x2da860b6 0x1bd47251 0x7f520d9a 0xce145017 0x9ee126eb 0x5446e99f 0xf88813be 0x2d0bf2d3 0x6b7fb0d2 0xcb68fc9c 0x45a24d4a 0xe4e33cc5 0x191d46d2 0x24e418e6 0x14197972 0xd3a36bf4 0x77909435 0x23f38349 0x67c2b4c5 0x6ff1dc2a 0x489b1b4a 0x77c99bce 0xe0632096 0x4ca0e5bc 0x26ed1f63 0x9c83c6e7 0x59823361 0x56f085b9 0xa7fc226 0x6bdfabfd 0xf09250a1 0xa5b587f6 0x496289b3 0xbd603454 0x472d0d17 0x8e44213a 0x4bc87f96 0x95df8de1 0x77db81fb
+userdata 8 0xb93b61e6 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 889.23 MiB | 889.23 MiB | 0 B | 380 -> 380 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.28 GiB | 3.28 GiB | +5.17 MiB | 1851 -> 1851 |
| `system` | `main_a` | resized | 839.62 MiB | 839.61 MiB | -4.0 KiB | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.13 MiB | 7.13 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | +4.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -8.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.305.0.WNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `23` | `24` |
| `system` | `ro.build.version.security_patch` | changed | `2026-08-01` | `2026-09-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Jul 28 07:29:15 UTC 2026` | `Wed Sep 16 13:39:24 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1785223755` | `1789565964` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Jul 28 07:29:15 UTC 2026` | `Wed Sep 16 13:39:24 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1785223755` | `1789565964` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Tue Jul 28 15:32:32 CST 2026` | `Wed Sep 16 21:42:30 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1785223952` | `1789566150` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `system` | `ro.build.date` | `Tue Jul 28 15:31:48 CST 2026` | `Wed Sep 16 21:41:44 CST 2026` |
| `system` | `ro.build.date.utc` | `1785223908` | `1789566104` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.305.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.306.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-715039-m20ns-kblcn-10ldr` | `pangu-build-component-system-702529-p8782-g65f5-wdgzw` |
| `system` | `ro.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Tue Jul 28 15:31:48 CST 2026` | `Wed Sep 16 21:41:44 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1785223908` | `1789566104` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Jul 28 07:29:15 UTC 2026` | `Wed Sep 16 13:39:24 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1785223755` | `1789565964` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Jul 28 15:31:48 CST 2026` | `Wed Sep 16 21:41:44 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1785223908` | `1789566104` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Jul 28 07:29:15 UTC 2026` | `Wed Sep 16 13:39:24 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1785223755` | `1789565964` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Jul 28 07:29:15 UTC 2026` | `Wed Sep 16 13:39:24 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1785223755` | `1789565964` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.305.0.WNEEUXM` | `OS3.0.306.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24888 -> 24888 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~16)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | -8.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | -8.0 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | -876 B |
| apk | `com.xiaomi.aicr` | updated | `3.17.3` -> `3.63.2` | +7.40 MiB |
| apk | `miui.systemui.plugin` | updated | `17.1.5.4.0` -> `17.1.5.51.0` | -1.6 KiB |
| apk | `com.android.phone` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.telephony` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 2 symbol ABI changed, 95 rebuilt)</summary>

- Symbols changed `system_ext/lib64/libhyper_os_aidl.dylib.so`: -exports (25): `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE14reserve_rehashNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE7reserveNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_8DebugMap7entriesRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlERINtNtB18_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtNtCs9ayzTb0J3Pg_3std11collections4hash3map4IterB13_B1J_EEB2d_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner13drop_elementsTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1f_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2j_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner16drop_inner_tableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1i_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENtNtB1i_5alloc6GlobalEB2m_`, `_RINvMsi_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_12RawIterRangeTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB10_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE9next_implKb0_EB24_`, `_RINvYNtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateNtNtCsfFOaid8y7no_4core4hash11BuildHasher8hash_oneRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEECs1i9ydcgvz0_13hyper_os_aidl`, `_RNvMNtCskdRUI4vCKvA_9hashbrown11rustc_entryINtNtB4_3map7HashMapTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB14_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoENtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE11rustc_entryB28_` (+17 more in diff JSON); +exports (43): `_RINvMs5_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel5writeRINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2n_`, `_RINvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_9DebugList7entriesRINtNtCsbT0JEzhv6Ol_5alloc4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtBa_5slice4iter4IterB14_EEB1O_`, `_RINvMs8_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel4readINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2l_`, `_RINvMs_NtCsbT0JEzhv6Ol_5alloc3vecINtB5_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE11resize_withNvYBF_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEB1t_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters3map3MapINtNtNtBL_5slice4iter4IterINtNtB8_4sync3ArcB1i_EENCNvMs7_NtNtNtNtB1s_3ext7android6widget16remote_views_extNtB4C_20ApplicationInfoCache15write_to_parcel0EEB1u_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters4take4TakeINtNtNtB3g_7sources11repeat_with10RepeatWithNvYBG_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEEEB1u_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect13needs_reallocINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtB6_4sync3ArcB1D_EEB1P_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect18from_iter_in_placeINtNtNtNtCsfFOaid8y7no_4core4iter8adapters10filter_map9FilterMapINtNtB4_9into_iter8IntoIterINtNtB1f_6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENCNvMs7_NtNtNtNtB36_3ext7android6widget16remote_views_extNtB4F_20ApplicationInfoCache16read_from_parcels_0EINtNtB6_4sync3ArcB2W_EEB38_` (+35 more in diff JSON)
- Symbols changed `system_ext/lib64/libhyper_os_appwidget_private.dylib.so`: +imports (1): `_RNvMs7_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache17update_and_get_id`; -imports (1): `_RNvMs8_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache3put`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 379 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 77 | 1774 | 69 |
| `system` | 0 | 0 | 578 | 3647 | 540 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 378 | 2518 | 306 |
| `vendor` | 0 | 0 | 24 | 6032 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
