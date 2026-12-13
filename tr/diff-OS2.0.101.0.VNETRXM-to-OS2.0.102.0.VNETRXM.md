# Firmware Diff: `OS2.0.101.0.VNETRXM` -> `OS2.0.102.0.VNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| Build Date | 2025-03-26 | 2025-05-06 |
| HyperOS | 2.1 | 2.1 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-02-01 | 2025-04-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~103 |
| APEX modules added / removed / updated | +0 / -0 / ~27 |
| Partition filesystem entries | +59 / -44 / ~1354 (14322 unchanged, 1013 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~9 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 9 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/flashlight.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/lm3644.ko`
- Changed: `vendor_dlkm/lib/modules/metis.ko`
- Changed: `vendor_dlkm/lib/modules/mi_schedule.ko`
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
-ro.bootimage.build.date=Wed Mar 26 09:34:31 UTC 2025
-ro.bootimage.build.date.utc=1742981671
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys
+ro.bootimage.build.date=Tue May  6 06:57:42 UTC 2025
+ro.bootimage.build.date.utc=1746514662
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.101.0.VNETRXM
+ro.bootimage.build.version.incremental=OS2.0.102.0.VNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `7d1c706dddba` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `f041885bba8d` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | -5.0 KiB | `d4e7d44e0c04` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `967cb64d3c8d` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `5e82997c16d9` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `9da4ffbc2090` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `9962dad64b6d` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `f1ee851213ae` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `002c2dc3887b` | - |
| `images/crclist.txt` | changed | 581 B | 580 B | -1 B | `be8ea6d004f1` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `c7089225b90c` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `e7f2f9e03a83` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `757d2f67d43e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `4294706ea61f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0b4f62121620` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `40e60b8dc6e0` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `277ace921e6a` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `c984067b66d7` | `b2e4d4181_202503260939` -> `b2e4d4181_202505060702` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `f82570857efe` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `6fa9b0cc56de` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `5db2479a7c2f` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.24 MiB | +7.6 KiB | `6fbfc5f126b2` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `800ff156b076` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `fee3e011c963` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `d7f96ab85b43` | `20250326-093922` -> `20250506-070222` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `1141d579648d` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `63bd77d0612f` | - |
| `images/sparsecrclist.txt` | changed | 800 B | 802 B | +2 B | `2175dd7b492d` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `02cc39ac66f3` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `6f8592a79ab9` | - |
| `images/super.img` | changed | 7.61 GiB | 7.62 GiB | +18.07 MiB | `7de85dddd284` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2fe2fb54e18e` | - |
| `images/userdata.img` | changed | 1022.82 MiB | 946.60 MiB | -76.22 MiB | `c8836cd90a58` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `598c07137d5a` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `7994301ba615` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f4647d82ad86` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `d75c830f9110` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `d6dbc415209c` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `116515778b3c` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x609078ec
-init_boot_a 0xf1dec065
-mcupm_a 0xfe789b0d
-mcf_ota_a 0x4176af89
-gz_a 0x1b5441e6
-spmfw_a 0x3c8578f6
-mvpu_algo_a 0xd914cc2d
-pi_img_a 0x4dc5bcbc
-connsys_bt_a 0xf11d1284
-connsys_gnss_a 0x104ed5c7
-vbmeta_vendor_a 0x94aa8acc
-connsys_wifi_a 0xb9a73e09
-preloader2 0xbc982c73
-dtbo_a 0xc17f91a1
-gpueb_a 0x32589a00
-vbmeta_a 0x99553402
-scp_a 0x8a2f8ea3
-boot_a 0x2e22d0e1
-preloader1 0xbc982c73
-lk_a 0x5095753e
-ccu_a 0x802a51fa
-vcp_a 0x8a2aa200
-apusys_a 0xb3687ebc
-dpm_a 0x10c57552
-sspm_a 0x2eea83f4
-tee_a 0xb0064474
-vbmeta_system_a 0x7a55270d
-logo_a 0xf8a19863
+vendor_boot_a 0xb758c3d3
+init_boot_a 0x7f4092ce
+mcupm_a 0xcb3c0309
+mcf_ota_a 0x952e9f3f
+gz_a 0x7b35eada
+spmfw_a 0xc4bfd021
+mvpu_algo_a 0xdad46362
+pi_img_a 0x77a669b5
+connsys_bt_a 0xa5a8ee4
+connsys_gnss_a 0x35c03d51
+vbmeta_vendor_a 0x82b62b42
+connsys_wifi_a 0x6efab040
+preloader2 0x3f198500
+dtbo_a 0x8a616c48
+gpueb_a 0xade611e1
+vbmeta_a 0x1782c0c2
+scp_a 0xa2d399a6
+boot_a 0x4fa01a47
+preloader1 0x3f198500
+lk_a 0xaf2fab61
+ccu_a 0x7abd18e3
+vcp_a 0x57016b22
+apusys_a 0xcb118857
+dpm_a 0x985a4f22
+sspm_a 0xaffb30be
+tee_a 0x836c7f38
+vbmeta_system_a 0xba4236e8
+logo_a 0x4fe3c8d7
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0xd0b3587f 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0xaff411c1 0x14d228cd 0xc97cee40 0x744cb895 0xfd023f83 0x92ae7b0a 0x95741560 0x90ee5433 0xd422d88 0x2a0a4e4e 0x45d5756b 0x212f557b 0x94ed9783 0x10f117b4 0x720ab5f7 0x775bb3e 0xfe540b0c 0x67738188 0x2fa3018d 0x56566233 0x51f4f8fd 0x922fa045 0x91369b7 0xf2758506 0x7fbd964f 0x9a699750 0x2a2ba63c 0x64b85eef 0x2af30d50 0xfd9ce8cc 0x159350cf 0x512ec560 0x461c73a5 0xd76973a3 0xdd90c08 0x2f459c5 0x25fb33af 0xae3f15ef 0x68e703a1 0x2f653045 0x154bd67b 0x9d1995b5 0x502a3614 0xa69c3e9d 0xb20ae510 0x83e92290 0xd17cff1e 0x610604f4 0x6487ac4d 0x9d6a2fa1 0x1aafba97 0x84012d7a 0x9024bbb6 0x1a2fd126 0x8f8f53ff 0xdcee9282 0xfd0f1e1d
-userdata 8 0xdcde386a 0x50a91cf3 0x137e4477 0x3af83238 0x64b489e5 0xcede1b87 0x41043dcb 0x16c7e234
+super 62 0x5c5db42d 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0x1e81d96f 0xbb37cf7c 0xab72c4e3 0xd01a4d8c 0x900ac47e 0xd78cf4f5 0xecb5758e 0xe194fd57 0xacaf83a8 0x8be8be76 0xa2cd6795 0xd5a6c64a 0x412a1ca3 0x1e1141e5 0x2cd6e36c 0x83691e24 0x8737f8f7 0x86570af5 0xc64a30bf 0xc9829a85 0x14482a24 0xe790b3ca 0xffba84c8 0xd319fe38 0x933d8347 0x5ee7edfd 0x6e9e1cca 0x15e03650 0xe7007b 0x5ad03f1a 0xac0968e8 0x84719c43 0xd8b4088f 0x6471f775 0x16e904f6 0x434b6e6a 0x8b2df071 0xb1813585 0xb70f3b53 0x215f9ef8 0xf37abfee 0x3a9838c5 0x66fd5877 0x34419a93 0xab020890 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0x986fb72a 0xaf0c6000 0xbeffa064 0xdb56f9f5 0xd071ceb4 0x30f32b22 0xa08cbac8 0x5bcdde1b
+userdata 8 0x64abf32a 0x2e9d2eb0 0x641b26f0 0xf9a94c59 0x4f43ecf7 0x50fdd503 0xfaa960ac 0x4d406ea4
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 818.26 MiB | 820.12 MiB | +1.86 MiB | 131 -> 133 |
| `odm` | `main_a` | unchanged | 885.24 MiB | 885.24 MiB | 0 B | 1166 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.91 GiB | 2.92 GiB | +12.55 MiB | 1668 -> 1668 |
| `system` | `main_a` | resized | 782.84 MiB | 785.55 MiB | +2.71 MiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.87 MiB | 693.85 MiB | +1004.0 KiB | 2377 -> 2390 |
| `vendor` | `main_a` | unchanged | 1.59 GiB | 1.59 GiB | 0 B | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.13 MiB | 17.14 MiB | +8.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202411` | `15_202501` |
| `system` | `ro.build.version.security_patch` | changed | `2025-02-01` | `2025-04-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-02-01` | `2025-04-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Mar 26 09:34:31 UTC 2025` | `Tue May  6 06:57:42 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1742981671` | `1746514662` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Mar 26 09:34:31 UTC 2025` | `Tue May  6 06:57:42 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1742981671` | `1746514662` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `product` | `ro.product.build.date` | `Wed Mar 26 17:36:29 CST 2025` | `Tue May  6 14:59:43 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1742981789` | `1746514783` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `system` | `ro.build.date` | `Wed Mar 26 17:36:10 CST 2025` | `Tue May  6 14:59:28 CST 2025` |
| `system` | `ro.build.date.utc` | `1742981770` | `1746514768` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.101.0.VNETRXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.102.0.VNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-547293-8b5hv-gvphl-hmc10` | `pangu-build-component-system-77782-4ngpr-z78nb-frdmw` |
| `system` | `ro.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `system` | `ro.system.build.date` | `Wed Mar 26 17:36:10 CST 2025` | `Tue May  6 14:59:28 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1742981770` | `1746514768` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Mar 26 09:34:31 UTC 2025` | `Tue May  6 06:57:42 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1742981671` | `1746514662` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Mar 26 17:36:10 CST 2025` | `Tue May  6 14:59:28 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1742981770` | `1746514768` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Mar 26 09:34:31 UTC 2025` | `Tue May  6 06:57:42 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1742981671` | `1746514662` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Mar 26 09:34:31 UTC 2025` | `Tue May  6 06:57:42 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1742981671` | `1746514662` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.101.0.VNETRXM` | `OS2.0.102.0.VNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.102.0.VNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~1 files
- SELinux policy: types +1/-0, attributes +0/-0, allow rules 23995 -> 23995 (+0), contexts +5/-1

<details>
<summary>Init `.rc` & `fstab` details (+0 / -0 / ~1)</summary>


**`system_ext/etc/init/init.miui.cameraopt.rc`**

```diff
--- a/system_ext/etc/init/init.miui.cameraopt.rc
+++ b/system_ext/etc/init/init.miui.cameraopt.rc
@@ -87,6 +87,4 @@
     chmod 0666 /dev/memcg/memory.reclaim_once
 
-    chmod 0666 /dev/memcg/memory.reclaim_once
-
 on late-init
     write /dev/cpuset/camera-daemon/limit-level0/cpus 0-1
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~130)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miui.thirdappassistant` | added | `5.5-global` | +6.72 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | +8.0 KiB |
| apex | `com.android.uwb` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.adbd` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.adservices` | updated | `351017080` -> `351312060` | +264.0 KiB |
| apex | `com.google.android.appsearch` | updated | `351010000` -> `351311040` | +16.0 KiB |
| apex | `com.google.android.art` | updated | `351011240` -> `351310060` | +52.0 KiB |
| apex | `com.google.android.cellbroadcast` | updated | `351011020` -> `351310040` | +52.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `351010000` -> `351110000` | +52.0 KiB |
| apex | `com.google.android.extservices` | updated | `350912023` -> `351312063` | +8.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `351016140` -> `351314220` | +208.0 KiB |
| apex | `com.google.android.ipsec` | updated | `351010000` -> `351310000` | +24.0 KiB |
| apex | `com.google.android.media` | updated | `350914000` -> `351311020` | -68.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `350914020` -> `351311020` | +20.0 KiB |
| apex | `com.google.android.mediaprovider` | updated | `351013100` -> `351311140` | +1.18 MiB |
| apex | `com.google.android.neuralnetworks` | updated | `351010000` -> `351010040` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `351020000` -> `351313000` | +32.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `350911020` -> `351311000` | -244.0 KiB |
| apex | `com.google.android.permission` | updated | `351014000` -> `351310020` | +324.0 KiB |
| apex | `com.google.android.resolv` | updated | `351011000` -> `351111040` | +8.0 KiB |
| apex | `com.google.android.scheduling` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `350910000` -> `351110000` | -36.0 KiB |
| apex | `com.google.android.tethering` | updated | `351010220` -> `351314160` | -32.0 KiB |
| apex | `com.google.android.tzdata6` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.wifi` | updated | `351010040` -> `351310060` | +392.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `351061000` -> `351165000` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.1.43` -> `6.2.9` | +213.7 KiB |
| apk | `com.mi.global.shop` | updated | `4.15.2` -> `4.18.1` | -3.68 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.14` -> `13.33.17` | -2.12 MiB |
| apk | `com.miui.yellowpage` | updated | `16.202503170` -> `16.202504090` | +121.3 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.6.0` -> `16.8.0` | +40.2 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.92` -> `2.4.20` | +3.31 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.chrome` | updated | `130.0.6723.86` -> `131.0.6778.260` | +368.2 KiB |
| apk | `com.android.imsserviceentitlement` | updated | `15` -> `15` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.overlay.gmssettingprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.104` -> `25.01.20.107` | +48.0 KiB |
| apk | `com.android.server.telecom.overlay.miui` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.thememanager` | updated | `2.7.3.54-global` -> `2.7.4.7-global` | -1.70 MiB |
| apk | `com.android.updater` | updated | `8.8.8` -> `8.9.2` | -115.0 KiB |
| apk | `com.android.vending` | updated | `43.5.26-31 [0] [PR] 693462648` -> `44.5.23-31 [0] [PR] 715840561` | +2.47 MiB |
| apk | `com.google.android.apps.docs` | updated | `2.24.337.1.all.alldpi` -> `2.25.007.3.all.alldpi` | +1002.1 KiB |
| apk | `com.google.android.apps.photos` | updated | `7.11.0.705590205` -> `7.13.0.716414472` | +217.3 KiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.655144737` -> `1.0.695429499` | +643.6 KiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2024.06.27.647248839.release_gms` -> `2024.11.28.700966009.0-release_gms` | -2.51 MiB |
| apk | `com.google.android.apps.tachyon` | updated | `259.0.664552474.duo.android_20240818.16_p0` -> `283.0.713749631.duo.android_20241208.16_p6` | +4.04 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.15.657317133 (643127)` -> `1.20.694338799 (674697)` | +1.24 MiB |
| apk | `com.google.android.gm` | updated | `2024.08.18.666993204.Release` -> `2025.01.05.715468168.Release` | +8.81 MiB |
| apk | `com.google.android.gms` | updated | `24.33.33 (260400-666381490)` -> `24.50.34 (260400-713002902)` | +8.04 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `14.4.07.646482735-release-arm64-v8a` -> `14.8.05.686567880-release-arm64-v8a` | -2.32 MiB |
| apk | `com.google.android.marvin.talkback` | updated | `15.0.0.639625893` -> `15.1.0.693631415` | +4.24 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-10-01S+` -> `2025-01-01S+` | 0 B |
| apk | `com.google.android.trichromelibrary` | updated | `130.0.6723.86` -> `131.0.6778.260` | -4.68 MiB |
| apk | `com.google.android.videos` | updated | `4.39.2590.678247678.4-release` -> `4.39.2835.701168117.6-release` | +534.2 KiB |
| apk | `com.google.android.webview` | updated | `130.0.6723.86` -> `131.0.6778.260` | +319.6 KiB |
| apk | `com.google.android.youtube` | updated | `19.20.33` -> `20.02.40` | -1.41 MiB |
| apk | `com.google.mainline.adservices` | updated | `2024-10-01T+` -> `2025-01-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2024-10-01S+` -> `2025-01-01S+` | 0 B |
| apk | `com.mi.globallayout` | updated | `3.1.0.35` -> `3.1.0.43` | +12.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.21.0` -> `1.0.22.0` | +12.0 KiB |
| apk | `com.miui.accessibility` | updated | `V0.4.6.GL` -> `V0.5.3.GL` | +56.9 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2226.0.0.0-03141620` -> `RELEASE-2232.0.0.0-04242032` | +757.7 KiB |
| apk | `com.miui.calculator` | updated | `15.2.13` -> `15.3.5` | +53.5 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.4.59` -> `1.12.0.5.05` | +140.4 KiB |
| apk | `com.miui.compass` | updated | `16.0.6.0` -> `16.1.2.0` | -725.7 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.35.10824-03172144` -> `RELEASE-5.39.35.11057-04291033` | +232.3 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.9.0.6-global` -> `1.10.0.5-global` | -11.35 MiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.15` -> `1.12.0.1.20` | 0 B |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +123.8 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.4.4-ALPHA-03171014` -> `4.5.2-ALPHA-04281421` | +333.4 KiB |
| apk | `com.miui.player` | updated | `9.05.1.072611i` -> `9.15.03.033110i` | +8.67 MiB |
| apk | `com.miui.qr` | updated | `2024_12_25_16_22` -> `2025_03_12_17_10` | +72.0 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.91-250312.1.1` -> `9.11.93-250418.1.1` | +84.4 KiB |
| apk | `com.miui.securitycenter` | updated | `10.7.0-250314.1.1` -> `10.7.9-250422.1.1` | +831.2 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.5-2-250225` -> `2.2.9-2-250408` | +414.8 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.2.2.0.0` -> `15.2.6.0.0` | +4.2 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.0` -> `G-16.0.5.6` | +64.1 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.1.1` -> `5.4.1.60` | +3.13 MiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2025010621` -> `2.3.2-2025040814` | -4.01 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.234.37.1480-phone` -> `14.235.447.8176-phone` | +48.8 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.3.44.0` -> `16.0.3.84.1` | +165.7 KiB |
| apk | `com.android.devicediagnostics` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +12.1 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | +169.8 KiB |
| apk | `com.android.providers.contacts` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.downloads` | updated | `24.04.12.102` -> `24.04.12.103` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `15` -> `15` | +52.0 KiB |
| apk | `com.android.providers.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `15` -> `15` | +4.8 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `15` -> `15` | -91.3 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `351010000` -> `351310100` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `15` -> `15` | +48.0 KiB |
| apk | `com.google.android.packageinstaller` | updated | `15-12154782` -> `15-12973341` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +4.1 KiB |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.printspooler` | updated | `15` -> `15` | +149.4 KiB |
| apk | `com.android.provision` | updated | `15` -> `15` | +153.5 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | +832.4 KiB |
| apk | `com.android.storagemanager` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | +333.7 KiB |
| apk | `com.android.systemui.accessibility.accessibilitymenu` | updated | `15` -> `15` | 0 B |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.5` | +44.3 KiB |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.miuix.editor` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 10 symbol ABI changed, 98 rebuilt)</summary>

- Dependencies changed `system_ext/lib64/libcameraopt_jni.so`: +libcutils.so,libmeminfo.so
- Symbols changed `system_ext/lib64/libcameraopt_jni.so`: +imports (31): `_ZN7android4base10LogMessage6streamEv`, `_ZN7android4base10LogMessageC1EPKcjNS0_11LogSeverityES3_i`, `_ZN7android4base10LogMessageD1Ev`, `_ZN7android4base12StringPrintfEPKcz`, `_ZN7android4base17WriteStringToFileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_b`, `_ZN7android4base9ShouldLogENS0_11LogSeverityEPKc`, `_ZN7android7meminfo11ProcMemInfo10ForEachVmaERKNSt3__18functionIFbRNS0_3VmaEEEEb`, `_ZN7android7meminfo11ProcMemInfoC1Eibmm` (+23 more in diff JSON); +exports (4): `_Z12consumeBytesR8VmaBatchm`, `_Z20madviseVmasFromBatchRN7android4base14unique_fd_implINS0_13DefaultCloserEEER8VmaBatchiPm`, `_Z42register_camopt_booster_CachedAppOptimizerP7_JNIEnv`, `_ZTVNSt3__110__function6__funcIPFiRKN7android7meminfo3VmaEENS_9allocatorIS8_EES7_EE`
- Symbols changed `vendor/lib64/APUWareApusysAidlServer.so`: -exports (4): `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys15handleAidlDeathEi`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipient10BinderDiedEi`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipient11serviceDiedEPv`, `_ZTVN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipientE`; +imports (2): `AIBinder_getCallingUid`, `_ZNSt3__112__next_primeEm`; +exports (8): `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys18isRegisteredLockedEPK8AIBinder`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys18onClientBinderDiedEPv`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys23handleClientBinderDeathEPK8AIBinder`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys14lookupCallbackERKNSt3__16vectorINS4_12CallbackInfoENS5_9allocatorIS7_EEEEPK8AIBinder`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE25__emplace_unique_key_argsIS4_JRKNS_21piecewise_construct_tENS_5tupleIJRKS4_EEENSX_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISH_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE6removeENS_21__hash_const_iteratorIPNS_11__hash_nodeISH_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE8__rehashEm`, `_ZNSt3__16vectorIN4aidl6vendor8mediatek8hardware7apuware6apusys12CallbackInfoENS_9allocatorIS7_EEE24__emplace_back_slow_pathIJRN3ndk10SpAIBinderERiEEEvDpOT_`; -imports (10): `AIBinder_unlinkToDeath`, `_ZN7android14sp_report_raceEv`, `_ZN7android7RefBase10onFirstRefEv`, `_ZN7android7RefBase13onLastWeakRefEPKv`, `_ZN7android7RefBase15onLastStrongRefEPKv`, `_ZN7android7RefBase20onIncStrongAttemptedEjPKv`, `_ZN7android7RefBaseC2Ev`, `_ZN7android7RefBaseD2Ev` (+2 more in diff JSON)
- Symbols changed `system_ext/lib/libaudioflingerimpl.so`: -exports (2): `_ZN7android16AudioFlingerImpl20downmixInputToStereoE20audio_channel_mask_tPKvRNS_19AudioBufferProvider6BufferE14audio_format_tj`, `_ZTVN7android11audio_utils8channels10ChannelMixIL20audio_channel_mask_t3EEE`; -imports (22): `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb1EEEbPKfPfj` (+14 more in diff JSON)
- Symbols changed `system_ext/lib64/libaudioflingerimpl.so`: -exports (2): `_ZN7android16AudioFlingerImpl20downmixInputToStereoE20audio_channel_mask_tPKvRNS_19AudioBufferProvider6BufferE14audio_format_tm`, `_ZTVN7android11audio_utils8channels10ChannelMixIL20audio_channel_mask_t3EEE`; -imports (22): `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb1EEEbPKfPfm` (+14 more in diff JSON)
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (2): `_ZN7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`, `_ZThn32_N7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`; +exports (4): `_ZN7android14SurfaceFlinger15checkLayerLeaksEv`, `_ZN7android14SurfaceFlinger21onCommitNotCompositedEv`, `_ZNK7android14surfaceflinger8frontend18TransactionHandler26getPendingTransactionCountEv`, `_ZThn32_N7android14SurfaceFlinger21onCommitNotCompositedEv`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (2): `_ZN7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`, `_ZThn64_N7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`; +exports (4): `_ZN7android14SurfaceFlinger15checkLayerLeaksEv`, `_ZN7android14SurfaceFlinger21onCommitNotCompositedEv`, `_ZNK7android14surfaceflinger8frontend18TransactionHandler26getPendingTransactionCountEv`, `_ZThn64_N7android14SurfaceFlinger21onCommitNotCompositedEv`
- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `system/system/bin/servicemanager`: +imports (1): `_ZN7android7BBinder16setRequestingSidEb`
- Symbols changed `vendor/lib64/mt6897/libcam.halsensor.so`: +imports (1): `property_get_int32`
- Symbols changed `vendor/lib64/mt6897/libcam.hal3a.v3.strobe.so`: +exports (8): `_ZN12StrobeDrvLed14getHwFlashInfoEPi`, `_ZN12StrobeDrvLed15setcust_currentEi`, `_ZN13StrobeDrvV4l214getHwFlashInfoEPi`, `_ZN13StrobeDrvV4l215setcust_currentEi`, `_ZN19StrobeDrvFlashlight14getHwFlashInfoEPi`, `_ZN19StrobeDrvFlashlight15setcust_currentEi`, `_ZN9StrobeHal18cust_remap_currentEi`, `_ZN9StrobeHal21NeedDisableTorchCheckEi`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 0 | 9 | 122 | 0 |
| `odm` | 0 | 0 | 39 | 1127 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 38 | 38 | 177 | 1453 | 85 |
| `system` | 6 | 6 | 744 | 3261 | 657 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 13 | 0 | 309 | 2068 | 271 |
| `vendor` | 0 | 0 | 64 | 5977 | 0 |
| `vendor_dlkm` | 0 | 0 | 10 | 240 | 0 |
