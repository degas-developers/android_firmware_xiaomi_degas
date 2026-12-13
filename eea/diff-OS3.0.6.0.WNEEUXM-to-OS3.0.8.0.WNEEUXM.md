# Firmware Diff: `OS3.0.6.0.WNEEUXM` -> `OS3.0.8.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| Build Date | 2026-01-04 | 2026-01-27 |
| HyperOS | 3.0 | 3.0 |
| Android | 16.0 | 16.0 |
| Security Patch | 2025-12-01 | 2025-12-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 2 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~0 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~247 (16349 unchanged, 191 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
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
@@ -8,11 +8,11 @@
 ro.product.bootimage.model=missi
 ro.product.bootimage.name=missi
-ro.bootimage.build.date=Sun Jan  4 17:18:12 CST 2026
-ro.bootimage.build.date.utc=1767518292
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Tue Jan 27 14:36:45 CST 2026
+ro.bootimage.build.date.utc=1769495805
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.6.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.8.0.WNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `5c04d03cdef6` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `d14346752538` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `7208b177234f` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `870e536c6660` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `98517e45fafe` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `f85561da58d8` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `9c185873c214` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `0544fa25c06d` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `78b0a3c97b2d` | - |
| `images/crclist.txt` | changed | 578 B | 579 B | +1 B | `b5029f5bdf99` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `b48d446c6e25` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1bd7c1c937fe` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `15fcc370341f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `a74359004710` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `11fd91536360` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `179ef2363843` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c1af3073229f` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `48b64345dda3` | `84c6ff760_202601040917` -> `84c6ff760_202601270638` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `6c8cd9662c90` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `9aa5b0ede8fe` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `2472e3327b2b` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.31 MiB | +10.7 KiB | `be5ccbe07971` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `bfc14d6396a9` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `5576b0808802` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `24346a7f6689` | `20260104-091757` -> `20260127-063815` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `8cadd86364ee` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `b48aaf902924` | - |
| `images/sparsecrclist.txt` | changed | 855 B | 853 B | -2 B | `6dd1e3dcdc5a` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `c3dbdd39186a` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `98be3f117434` | - |
| `images/super.img` | changed | 8.25 GiB | 8.25 GiB | +4.0 KiB | `2b01800f94de` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `8fb122d89803` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `8232b46d5b91` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `bebe21011883` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `012a5e48db68` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `94ab7d7a3b6a` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `905e04866b81` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1fdf36b85247` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `d2691af7d7aa` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xd65ec7a7
-init_boot_a 0xe5735484
-mcupm_a 0xab7ef10b
-mcf_ota_a 0xac41ff0
-gz_a 0x2b2c872c
-spmfw_a 0xc8eac37f
-mvpu_algo_a 0x73576bed
-pi_img_a 0x13fc3c52
-connsys_bt_a 0xf4cc695f
-connsys_gnss_a 0x66a8d7f
-vbmeta_vendor_a 0x9b09e090
-connsys_wifi_a 0x6d729c93
-preloader2 0xd7e754d4
-dtbo_a 0xfc3edbb4
-gpueb_a 0x1ffaf28b
-vbmeta_a 0x1962984
-scp_a 0xc420c707
-boot_a 0xd09061cd
-preloader1 0xd7e754d4
-lk_a 0x21d466b5
-ccu_a 0xee27c0d5
-vcp_a 0x29f45db0
-apusys_a 0x676386ce
-dpm_a 0xe8a8ef8f
-sspm_a 0x73ece984
-tee_a 0x81d966e2
-vbmeta_system_a 0xa6247f9a
-logo_a 0x82efff7d
+vendor_boot_a 0x645842e9
+init_boot_a 0xafb90851
+mcupm_a 0x1cbc7a75
+mcf_ota_a 0x631f0788
+gz_a 0x495adef9
+spmfw_a 0xef131a5e
+mvpu_algo_a 0xf87283d4
+pi_img_a 0x5186cbdd
+connsys_bt_a 0x8aa1a77e
+connsys_gnss_a 0xfa400d97
+vbmeta_vendor_a 0xe4351343
+connsys_wifi_a 0xe46a4be
+preloader2 0x641bb7a0
+dtbo_a 0xcb6cc178
+gpueb_a 0xcef7e6c2
+vbmeta_a 0x89f870a9
+scp_a 0x6a766a6c
+boot_a 0xeceea82a
+preloader1 0x641bb7a0
+lk_a 0x80956e1c
+ccu_a 0x991c072d
+vcp_a 0xe7e2ac6e
+apusys_a 0x9995744d
+dpm_a 0x382a200a
+sspm_a 0x39b3159e
+tee_a 0x13ff9a20
+vbmeta_system_a 0xef9c67b0
+logo_a 0xf317b90
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x8854233a 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0x19415cce 0xaf5cdefa 0xb2ab5d16 0xe583d862 0x29564f5f 0xcf27e938 0xa46a71dd 0x5aa9c807 0x65a388d5 0x7c48b395 0x296e9dde 0x74bfa3d8 0x1b3d1528 0x69fb5969 0x3b746c31 0x2d29eaad 0x97f25f0a 0x3675af5 0x99eca30c 0x10eeb873 0xf1251c82 0xa92cc4 0xc0c736f6 0x23c802e 0x9cc54dc8 0x3d14fceb 0x80cf626f 0x1d83b7ef 0x253b1067 0xf6a7eeca 0xbebc6af7 0x1dc06e55 0x58f7f499 0x26b07923 0x9c15204f 0x7a23d1a7 0x5da4e1ef 0x340ef18d 0xccc5531f 0x15b1c7c8 0x928a3f8b 0x2f56156e 0xd082695c 0x23ef4b64 0x2f811cf5 0xbe1a0457 0x804094e2 0xc619f207 0x8ef54848 0xd44d6d89 0x3cb286d4 0x8163a27e 0xc27bde49 0x58589b71 0xeaa408b7 0xb848b523 0x9d607f64 0x4c0b6b3f 0x9f21384 0x29f1b60c 0xf32c442c
-userdata 8 0xad8fb887 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 67 0x3f75b2e0 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0xf5cf7e0f 0x53fbdffa 0xb2ab5d16 0xe583d862 0x29564f5f 0xcf27e938 0xa46a71dd 0x5aa9c807 0x65a388d5 0x7c48b395 0x296e9dde 0x74bfa3d8 0x1b3d1528 0xa072fca7 0xcf0a80c1 0x2d29eaad 0x97f25f0a 0x3675af5 0x99eca30c 0x10eeb873 0xf1251c82 0xa92cc4 0xc0c736f6 0x23c802e 0x9cc54dc8 0x3d14fceb 0xdff978ae 0xc6eea6dc 0x253b1067 0x14f95543 0xbebc6af7 0xaee11ba7 0x58f7f499 0x89e0a92d 0x9c15204f 0xe1b94ae0 0xf7cbeb6f 0x340ef18d 0xccc5531f 0x15b1c7c8 0x28521fc6 0xe2c23c2 0x5c9c7c21 0x23ef4b64 0x2f811cf5 0xbe1a0457 0x804094e2 0x503480dd 0x1d18daa1 0x4e7d236c 0xf9e15c5a 0xaa2e6f79 0x4b414f66 0x7337d75c 0x48387c5f 0xf9309388 0xb4b94f22 0x4c0b6b3f 0x9f21384 0xbc886c5c 0x198825c2
+userdata 8 0x8107c9a 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 847.80 MiB | 847.80 MiB | 0 B | 350 -> 350 |
| `odm` | `main_a` | unchanged | 895.46 MiB | 895.46 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.27 GiB | 3.27 GiB | 0 B | 1846 -> 1846 |
| `system` | `main_a` | unchanged | 832.29 MiB | 832.29 MiB | 0 B | 4137 -> 4137 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 880.84 MiB | 880.84 MiB | 0 B | 2698 -> 2698 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +8.0 KiB | 6055 -> 6055 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | -4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.6.0.WNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `17` | `18` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Sun Jan  4 09:12:53 UTC 2026` | `Tue Jan 27 06:32:05 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1767517973` | `1769495525` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Sun Jan  4 09:12:53 UTC 2026` | `Tue Jan 27 06:32:05 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1767517973` | `1769495525` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Sun Jan  4 17:18:28 CST 2026` | `Tue Jan 27 14:37:02 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1767518308` | `1769495822` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `system` | `ro.build.date` | `Sun Jan  4 17:18:12 CST 2026` | `Tue Jan 27 14:36:45 CST 2026` |
| `system` | `ro.build.date.utc` | `1767518292` | `1769495805` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.6.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.8.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-925723-3d0t1-5fwc5-ghv6v` | `pangu-build-component-system-581523-b36gf-ldcnf-5qm32` |
| `system` | `ro.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Sun Jan  4 17:18:12 CST 2026` | `Tue Jan 27 14:36:45 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1767518292` | `1769495805` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Sun Jan  4 09:12:53 UTC 2026` | `Tue Jan 27 06:32:05 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1767517973` | `1769495525` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Sun Jan  4 17:18:12 CST 2026` | `Tue Jan 27 14:36:45 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1767518292` | `1769495805` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Sun Jan  4 09:12:53 UTC 2026` | `Tue Jan 27 06:32:05 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1767517973` | `1769495525` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Sun Jan  4 09:12:53 UTC 2026` | `Tue Jan 27 06:32:05 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1767517973` | `1769495525` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24445 -> 24445 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~1)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 10 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 6 | 344 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 2 | 1844 | 1 |
| `system` | 0 | 0 | 158 | 3979 | 156 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 36 | 2662 | 34 |
| `vendor` | 0 | 0 | 18 | 6037 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
