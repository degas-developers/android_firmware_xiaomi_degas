# Firmware Diff: `OS2.0.205.0.VNERUXM` -> `OS2.0.206.0.VNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| Build Date | 2025-10-15 | 2025-11-17 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-10-01 | 2025-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~20 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +1 / -0 / ~296 (15458 unchanged, 214 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64`)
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
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Tue Oct 14 19:04:58 UTC 2025
-ro.bootimage.build.date.utc=1760468698
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys
+ro.bootimage.build.date=Mon Nov 17 06:36:37 UTC 2025
+ro.bootimage.build.date.utc=1763361397
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.205.0.VNERUXM
+ro.bootimage.build.version.incremental=OS2.0.206.0.VNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `12eb300db1fe` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `555f9156835c` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `5a8b7486dcdf` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8dd4d59b6fa7` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `5aeac67a84e3` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `461d85812012` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `a71caf871479` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `f1d3dcf60a17` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `27812d7cec3e` | - |
| `images/crclist.txt` | changed | 579 B | 579 B | 0 B | `78c43e46370f` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `bb9b12c2b990` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `a0ef943abdca` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `2027d399feee` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `43654aa3512c` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `ebb38507e988` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `cbee9ad13dd4` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `6dace7d42f12` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `e893a41952bf` | `54beb40f6_202510141910` -> `54beb40f6_202511170641` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `5aa932919f81` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `40bc8447dbf5` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `44b5b98b6a56` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | -2.9 KiB | `223b15d9c25b` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `8cbb2fba9529` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `ad1eaecd85dd` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `af2f1d8ead4a` | `20251014-191051` -> `20251117-064122` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `9aa9f0873c41` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `71fee56f990d` | - |
| `images/sparsecrclist.txt` | changed | 854 B | 861 B | +7 B | `11a907c366c0` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `96948fc32d1f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `9ad1e6a50ca9` | - |
| `images/super.img` | changed | 7.57 GiB | 7.56 GiB | -1.34 MiB | `be4675102fa9` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `99e09a33dd2b` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `f844934c1ac9` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `a35e05955031` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `50ffbba88182` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c32edb79f0d7` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `ab48a451c650` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8c761736df08` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `91e4b845319b` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xe38a9c9c
-init_boot_a 0x79d25a88
-mcupm_a 0xda62a192
-mcf_ota_a 0x603a6d23
-gz_a 0xb7326f1
-spmfw_a 0xe5e9fa5a
-mvpu_algo_a 0x44a44ee4
-pi_img_a 0x2215fd95
-connsys_bt_a 0xac9a7a2a
-connsys_gnss_a 0xa3fe3f28
-vbmeta_vendor_a 0xa2a3365c
-connsys_wifi_a 0x32dcb35a
-preloader2 0xfbe98542
-dtbo_a 0x54cdeeaf
-gpueb_a 0xd2cf8c5c
-vbmeta_a 0x4845a8f0
-scp_a 0x96cf692e
-boot_a 0xb8a4a197
-preloader1 0xfbe98542
-lk_a 0xe3c77d25
-ccu_a 0x1bd40d4c
-vcp_a 0xc8c89ed4
-apusys_a 0x5aec2326
-dpm_a 0x55caddb5
-sspm_a 0x7be6bfec
-tee_a 0xdc7f0eae
-vbmeta_system_a 0x3d465430
-logo_a 0xcc66114
+vendor_boot_a 0xd5c55a9b
+init_boot_a 0xe0f5de4b
+mcupm_a 0xcb1a4fcf
+mcf_ota_a 0xe31cb348
+gz_a 0xf4bc2437
+spmfw_a 0xebe8a816
+mvpu_algo_a 0x335bc5e5
+pi_img_a 0xcd472d09
+connsys_bt_a 0x8d18efa4
+connsys_gnss_a 0x151e58a1
+vbmeta_vendor_a 0xc22a5dfd
+connsys_wifi_a 0x908285f4
+preloader2 0xa50d246
+dtbo_a 0x90505d0c
+gpueb_a 0x23ebb86c
+vbmeta_a 0xdfd34132
+scp_a 0xa30eb306
+boot_a 0x6e673077
+preloader1 0xa50d246
+lk_a 0xf480ace1
+ccu_a 0x15779b0e
+vcp_a 0x3c768a76
+apusys_a 0x633eb039
+dpm_a 0x7e0cdc26
+sspm_a 0x26189d93
+tee_a 0xb277d0e0
+vbmeta_system_a 0x15c85504
+logo_a 0x7a9193f0
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0x93fbb32d 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0xbb701f75 0xca1e6cb8 0x866d1a4e 0x32da749e 0x5acf4e01 0xaad70a21 0x614956df 0xfac68d8f 0xdd01bc9d 0x46cc7399 0xd9b2e33 0x45c62f5b 0x87e2bb8c 0x8fbe2ced 0x4faeadf8 0xd118fe42 0x87f30b97 0x1644e56 0xcb108f5f 0x48f92d5f 0xd91fdf41 0x463f7116 0xe488683 0xe6aa1d06 0x97bd2e94 0xff7626d5 0x3ae5b024 0xc2b1b6af 0xf00a5fa9 0x19af01c9 0x41a1bf43 0x754c61f5 0xd7b3f7e6 0x416960b3 0xdc63d870 0xdd2ec65b 0x17a36b8a 0x3eedfd8 0x9ac1c6d5 0xb05072c5 0x7e6726e4 0xccfcd41d 0x92ac4ca8 0x875c66db 0xf59d650 0x74779dc2 0x9f7e4d87 0x67244d41 0xc8192ee3 0xaa84f2b3 0x431ffa8a 0xc090ff 0x92c62872 0xca471e0a 0xce399725
-userdata 14 0xa9a9abac 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
+super 61 0xc9601130 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x4a2f0f2d 0x505f6965 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x2dd99c5f 0x71a66a3e 0x361a0de3 0xdc6e649d 0x7687b7b2 0xb04e4049 0x4b15febb 0x46a61cfe 0x3d2468b2 0x623d52d0 0x17159107 0xc18ea3e5 0xf118e5d9 0xba9d79d0 0x82e1d8cb 0xb685382e 0xd94f177f 0x6d6dba39 0x4155d658 0x7aa4533a 0x716d76d5 0xbf719cbd 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0xc35e6b7a 0xbb51aace 0x27a4c44b 0xb1d401d7 0x9259679d 0x1bfae2e7 0x6cc6cfc4
+userdata 14 0x8b8e09e1 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 688.43 MiB | 687.61 MiB | -844.0 KiB | 121 -> 122 |
| `odm` | `main_a` | unchanged | 887.49 MiB | 887.49 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 2.99 GiB | -520.0 KiB | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.15 MiB | 782.14 MiB | -8.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 697.09 MiB | 697.09 MiB | +4.0 KiB | 2408 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -12.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.16 MiB | 17.16 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.204.0.VNERUXM` | `OS2.0.205.0.VNERUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `11` | `12` |
| `system` | `ro.build.version.security_patch` | changed | `2025-10-01` | `2025-11-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-10-01` | `2025-11-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Oct 14 19:04:58 UTC 2025` | `Mon Nov 17 06:36:37 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1760468698` | `1763361397` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Oct 14 19:04:58 UTC 2025` | `Mon Nov 17 06:36:37 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1760468698` | `1763361397` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `product` | `ro.product.build.date` | `Wed Oct 15 03:07:12 CST 2025` | `Mon Nov 17 14:39:31 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1760468832` | `1763361571` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `system` | `ro.build.date` | `Wed Oct 15 03:06:56 CST 2025` | `Mon Nov 17 14:39:11 CST 2025` |
| `system` | `ro.build.date.utc` | `1760468816` | `1763361551` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNERUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-820700-b5mk4-qx4zm-4rlml` | `pangu-build-component-system-866055-tfl2w-wr290-509f3` |
| `system` | `ro.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `system` | `ro.system.build.date` | `Wed Oct 15 03:06:56 CST 2025` | `Mon Nov 17 14:39:11 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1760468816` | `1763361551` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Oct 14 19:04:58 UTC 2025` | `Mon Nov 17 06:36:37 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1760468698` | `1763361397` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Oct 15 03:06:56 CST 2025` | `Mon Nov 17 14:39:11 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1760468816` | `1763361551` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Oct 14 19:04:58 UTC 2025` | `Mon Nov 17 06:36:37 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1760468698` | `1763361397` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Oct 14 19:04:58 UTC 2025` | `Mon Nov 17 06:36:37 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1760468698` | `1763361397` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.205.0.VNERUXM` | `OS2.0.206.0.VNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNERUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~22)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | -8.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.3-gn` -> `14.39.0.6-gn` | -12.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.1` -> `16.14.2` | +52.1 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.45.50` -> `3.46.08` | -1.54 MiB |
| apk | `com.android.thememanager` | updated | `2.7.8.31-global` -> `2.7.9.15-global` | +3.92 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.56` -> `3.1.0.60` | -15.5 KiB |
| apk | `com.milink.service` | updated | `16.1.6.9.2508221852` -> `16.1.7.0.2509111903-global` | +49.4 KiB |
| apk | `com.miui.accessibility` | updated | `V0.6.6.GL` -> `V0.6.7.GL` | +4.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11735-10030227` -> `RELEASE-5.39.40.11770-11031659` | +12.0 KiB |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250821` -> `15-3.0-2-20251027` | +10.0 KiB |
| apk | `com.miui.msa.global` | updated | `2024.01.02.00-release` -> `2025.09.19.00-release` | +78.1 KiB |
| apk | `com.miui.notes` | updated | `1.3.1.3` -> `1.3.2.7` | +2.37 MiB |
| apk | `com.miui.player` | updated | `9.24.05.091817i` -> `9.27.02.103122i` | -6.71 MiB |
| apk | `com.miui.securitycore` | updated | `2.4.1-2-250826` -> `2.4.4-2-251014` | +50.6 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.6.0` -> `G-16.0.6.1` | +73.2 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.6.1.60` -> `5.8.1.60` | +2.00 MiB |
| apk | `com.xiaomi.barrage` | updated | `1.1.9` -> `1.1.12` | -93.2 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.2.146.10` -> `4.2.203.10` | +69.1 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.5.18.0` -> `16.0.5.44.0` | -1.8 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | -12.0 KiB |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 16 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 5 | 116 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 37 | 1634 | 20 |
| `system` | 0 | 0 | 163 | 3849 | 158 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 40 | 2368 | 36 |
| `vendor` | 0 | 0 | 24 | 6017 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
