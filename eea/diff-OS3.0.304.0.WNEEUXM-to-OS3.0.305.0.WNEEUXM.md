# Firmware Diff: `OS3.0.304.0.WNEEUXM` -> `OS3.0.305.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| Build Date | 2026-07-10 | 2026-07-28 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-07-01 | 2026-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 2 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~4 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~385 (16533 unchanged, 253 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~3 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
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
-ro.bootimage.build.date=Fri Jul 10 10:29:05 CST 2026
-ro.bootimage.build.date.utc=1783650545
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Tue Jul 28 15:31:48 CST 2026
+ro.bootimage.build.date.utc=1785223908
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.304.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.305.0.WNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `fef89521a0ab` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `02c4d462683a` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `e03486f92353` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `0fd8dbd8e57a` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `55e97d39578f` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `a1cec5ce1b47` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `b99860096157` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `c81caab64a1e` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `36417f547b44` | - |
| `images/crclist.txt` | changed | 576 B | 580 B | +4 B | `dc0d6e2457d4` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `cd4f4606f9bb` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `42334311fd1f` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `e74b7880d479` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `b8fcd3fe4b83` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `04bab23e1db6` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `899d4f27e0ff` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `285f99b23ecc` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `a6532fcb61d1` | `84c6ff760_202607100223` -> `84c6ff760_202607280738` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `13eebc10b59b` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `de1399e2e0b5` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `eaf83e3b8c3e` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.35 MiB | +51.8 KiB | `be7a88e41355` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35_2026` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39_2026` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `cf363c584c1a` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `d00e26cbad41` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `a23fe27b18eb` | `20260710-022335` -> `20260728-073856` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +4 B | `fd5b4db818ff` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `24a768aa0b3d` | - |
| `images/sparsecrclist.txt` | changed | 856 B | 858 B | +2 B | `fb621d2c6d2c` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `5b1709bae640` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `273cb9a95222` | - |
| `images/super.img` | changed | 8.33 GiB | 8.33 GiB | -8.0 KiB | `ca687a048b1e` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `e1c2236e2f10` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `10b007d72077` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `cf06074d99c6` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `b5d41d49ba28` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `5ebb86e36487` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `9ecf9166476a` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `408e68ef709c` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `36cffd60da17` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x118c712
-init_boot_a 0x641d6d62
-mcupm_a 0x4677e28f
-mcf_ota_a 0x92e0ef59
-gz_a 0xc1c49a02
-spmfw_a 0xd3ebec32
-mvpu_algo_a 0x9e26791
-pi_img_a 0xe0bcb68
-connsys_bt_a 0xa5b0e10e
-connsys_gnss_a 0xb01d4d98
-vbmeta_vendor_a 0xe2781663
-connsys_wifi_a 0x53ccb81c
-preloader2 0x98c38202
-dtbo_a 0xc337edb8
-gpueb_a 0xbde5e3cc
-vbmeta_a 0x4c9cf966
-scp_a 0x177c3d1d
-boot_a 0x4655f910
-preloader1 0x98c38202
-lk_a 0xf754079
-ccu_a 0x7c2e5af1
-vcp_a 0xbd34095e
-apusys_a 0x837e098b
-dpm_a 0x59407ce
-sspm_a 0x59394bef
-tee_a 0xf6e00212
-vbmeta_system_a 0x960ce556
-logo_a 0x847592e2
+vendor_boot_a 0xdb4bc2d8
+init_boot_a 0x711fbb97
+mcupm_a 0xb08dcd57
+mcf_ota_a 0xd4ab67fc
+gz_a 0xabe661d5
+spmfw_a 0x6783931d
+mvpu_algo_a 0x1deab5f2
+pi_img_a 0x4b3d416b
+connsys_bt_a 0x6f2ba87f
+connsys_gnss_a 0x7bf09f5d
+vbmeta_vendor_a 0xa4804e52
+connsys_wifi_a 0xb63e460e
+preloader2 0xb2a62b25
+dtbo_a 0xd320d89c
+gpueb_a 0x42e4ef39
+vbmeta_a 0x2c8b8594
+scp_a 0x624ed69d
+boot_a 0x9da1e26f
+preloader1 0xb2a62b25
+lk_a 0xa6dbc6ef
+ccu_a 0x8fa366c
+vcp_a 0x9855c5b3
+apusys_a 0x3b6a18bd
+dpm_a 0x8400332c
+sspm_a 0x5f2ac033
+tee_a 0x4746fa82
+vbmeta_system_a 0xa7a0818b
+logo_a 0xcd356efb
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x3fc33cdc 0x80471780 0x12e95cd6 0x7f6af5c5 0x40b78aa9 0x84e805d1 0x9f28f5bd 0x707c0d2c 0xd8954768 0x98dad28a 0x2e58e5a0 0x89083dc7 0xd57eb07e 0x5399db83 0x5cde8e29 0x88c256dd 0xe5da8111 0x8d18383d 0x4637b698 0x1fd7da3c 0x2f1e168d 0xc64f4a40 0xf7f51132 0x9f69408b 0x1ba0566e 0x6702978b 0x50227fa6 0xd8b45822 0x8ca44d57 0xb81ec024 0x9d531bf6 0xad155bad 0x234e6993 0xb9eb65f9 0x7ae5b407 0x1e9f37f7 0x4af0fb0 0xd851df4 0xb816f698 0x45581215 0x109a3363 0x8387be52 0x8618c964 0x7d683c7c 0x1508dd7e 0x4afa0028 0xbaeba765 0x7a8ab448 0x26571f18 0x23a05dad 0x9fbab3c1 0xc291f0cd 0xccd26fd8 0xfa091b8f 0xf1e9aa63 0x438bfe0c 0x371c6c40 0x2234ea7 0x7c92be45 0xa71a3c1b 0xb4b41458 0x6f933a4d 0x1087188a 0x3935fa9e 0x2809f371 0x2f78ab96 0x51a7de0
-userdata 8 0x7f5b3449 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 67 0x6504b8ff 0x80471780 0x12e95cd6 0x6531fc0 0x40b78aa9 0x84e805d1 0x7c96cf9a 0x92a40fa5 0xd8954768 0x98dad28a 0x2e58e5a0 0x89083dc7 0xd57eb07e 0x5399db83 0x5cde8e29 0x88c256dd 0xe5da8111 0x8d18383d 0xd5cbd3a1 0xf1fca848 0x2f1e168d 0xc64f4a40 0xf7f51132 0x9f69408b 0x1ba0566e 0x6702978b 0x50227fa6 0xd8b45822 0x8ca44d57 0xb81ec024 0x9d531bf6 0xad155bad 0x8942ddd7 0xd7a57fa8 0x8a2d4373 0xb30d8779 0xa576ec68 0x4a1bcd80 0xe05e313c 0xb7bc6fd6 0xfd24bc53 0x77b5e608 0x77fb85a6 0x51d602bc 0x25644eaf 0xf2b98a53 0x2847ead5 0x64b6eaf1 0x81ab819b 0x37679988 0xbcc5a654 0xd4bb89d7 0x633253f6 0x9909ad38 0x68ea3fca 0x634ef7f8 0xfb9bd56d 0x529af15c 0x55580dc 0xeb49d5e7 0xeba51f83 0x23365263 0x609ef0b9 0x597d939e 0x7b221679 0x4d6bde2f 0x75a92a99
+userdata 8 0xc57468e9 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 889.23 MiB | 889.23 MiB | 0 B | 380 -> 380 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.28 GiB | 3.28 GiB | 0 B | 1851 -> 1851 |
| `system` | `main_a` | unchanged | 839.62 MiB | 839.62 MiB | 0 B | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.13 MiB | 7.13 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.63 MiB | 908.62 MiB | -12.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `22` | `23` |
| `system` | `ro.build.version.security_patch` | changed | `2026-07-01` | `2026-08-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-02-01` | `2026-08-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Jul 10 02:19:58 UTC 2026` | `Tue Jul 28 07:29:15 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1783649998` | `1785223755` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Jul 10 02:19:58 UTC 2026` | `Tue Jul 28 07:29:15 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1783649998` | `1785223755` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Fri Jul 10 10:30:02 CST 2026` | `Tue Jul 28 15:32:32 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1783650602` | `1785223952` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `system` | `ro.build.date` | `Fri Jul 10 10:29:05 CST 2026` | `Tue Jul 28 15:31:48 CST 2026` |
| `system` | `ro.build.date.utc` | `1783650545` | `1785223908` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.304.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.305.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1200650-s34bl-v0pkz-91xhh` | `pangu-build-component-system-715039-m20ns-kblcn-10ldr` |
| `system` | `ro.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Fri Jul 10 10:29:05 CST 2026` | `Tue Jul 28 15:31:48 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1783650545` | `1785223908` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Jul 10 02:19:58 UTC 2026` | `Tue Jul 28 07:29:15 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1783649998` | `1785223755` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Jul 10 10:29:05 CST 2026` | `Tue Jul 28 15:31:48 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1783650545` | `1785223908` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Jul 10 02:19:58 UTC 2026` | `Tue Jul 28 07:29:15 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1783649998` | `1785223755` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Jul 10 02:19:58 UTC 2026` | `Tue Jul 28 07:29:15 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1783649998` | `1785223755` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.304.0.WNEEUXM` | `OS3.0.305.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24888 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~5)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 1 symbol ABI changed, 70 rebuilt)</summary>

- Symbols changed `system/system/bin/dumpsys`: +imports (2): `__write_chk`, `fcntl`; -imports (1): `_ZN7android4base10WriteFullyENS0_11borrowed_fdEPKvm`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 5 | 375 | 0 |
| `odm` | 0 | 0 | 20 | 1161 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 4 | 1847 | 0 |
| `system` | 0 | 0 | 217 | 4008 | 208 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 107 | 2789 | 45 |
| `vendor` | 0 | 0 | 24 | 6032 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
