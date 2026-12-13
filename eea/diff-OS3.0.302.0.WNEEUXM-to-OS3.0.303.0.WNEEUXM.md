# Firmware Diff: `OS3.0.302.0.WNEEUXM` -> `OS3.0.303.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| Build Date | 2026-04-16 | 2026-05-20 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-03-01 | 2026-05-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +0 / -0 / ~987 (15915 unchanged, 843 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~2 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 2 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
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
-ro.bootimage.build.date=Thu Apr 16 16:32:42 CST 2026
-ro.bootimage.build.date.utc=1776328362
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Wed May 20 19:15:14 CST 2026
+ro.bootimage.build.date.utc=1779275714
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.302.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.303.0.WNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `e9ce98d902f5` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b21217db44d0` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `ee4a6af5d80c` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `fa01819342dd` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `0e0f9a657561` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `7b0216c70f82` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `17b06e2c15c9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `e56442c92f84` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `b72faafb0579` | - |
| `images/crclist.txt` | changed | 578 B | 580 B | +2 B | `acadaa192f09` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `99eab24aa902` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `4a68b8f7196c` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `7c7c8262e482` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `6088426f69fa` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `f2310fad6e84` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `e31c44d18224` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `35fd2909d08f` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `92e0432da31a` | `84c6ff760_202604160835` -> `84c6ff760_202605201117` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `1768d59316ed` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `6b3980ecef63` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `b6c41681670a` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +1.9 KiB | `bcf9a77e93d3` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `f0b24bf108d6` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2b64a9d41c86` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `f3ba79420d19` | `20260416-083555` -> `20260520-111731` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -4 B | `6ad9fcc5630f` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `6fb898dafa08` | - |
| `images/sparsecrclist.txt` | changed | 857 B | 856 B | -1 B | `ae5ebb33a214` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `4930d4fa5251` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `6a451372535a` | - |
| `images/super.img` | changed | 8.29 GiB | 8.29 GiB | -28.0 KiB | `700c437218a7` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `724b44a56e17` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `3bfb721a1040` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `26a152684506` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `1ba5818ab5e1` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `21a126047be0` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `ebc2c837cb51` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `c72d3d722adf` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `edb86150658f` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x594bca86
-init_boot_a 0x2d914240
-mcupm_a 0xa581c0ab
-mcf_ota_a 0x5835c5aa
-gz_a 0x8a8ff670
-spmfw_a 0x870699e6
-mvpu_algo_a 0x90e639df
-pi_img_a 0x4271ae81
-connsys_bt_a 0x90e2ed88
-connsys_gnss_a 0x5299fcbf
-vbmeta_vendor_a 0xb8668c14
-connsys_wifi_a 0x5d1c526
-preloader2 0x68ffab5
-dtbo_a 0xc9a1fbc5
-gpueb_a 0x75470431
-vbmeta_a 0x352d0e3d
-scp_a 0xbcb403ac
-boot_a 0x7e58247f
-preloader1 0x68ffab5
-lk_a 0x7819b82c
-ccu_a 0xb192d8b0
-vcp_a 0xb149f45c
-apusys_a 0x68bd96d7
-dpm_a 0x8400f19d
-sspm_a 0xae5d353b
-tee_a 0xf91dbf35
-vbmeta_system_a 0x98f2bd93
-logo_a 0x1d35f717
+vendor_boot_a 0xed70fab1
+init_boot_a 0xca6ba7e2
+mcupm_a 0x74054dde
+mcf_ota_a 0x945057c5
+gz_a 0x666b9766
+spmfw_a 0x85bd2fdc
+mvpu_algo_a 0xdf90e88d
+pi_img_a 0xbcf1c24c
+connsys_bt_a 0xea4efdd6
+connsys_gnss_a 0xcbc0121
+vbmeta_vendor_a 0x7ec22c4b
+connsys_wifi_a 0x97f20da6
+preloader2 0xee4bd0d4
+dtbo_a 0xa4d9fa59
+gpueb_a 0x4d96d6e6
+vbmeta_a 0xe4461a98
+scp_a 0xe8900c36
+boot_a 0x48414294
+preloader1 0xee4bd0d4
+lk_a 0xae33aba9
+ccu_a 0x32db5786
+vcp_a 0xb5b83331
+apusys_a 0xb7f19785
+dpm_a 0xd19bfb65
+sspm_a 0x5b59f170
+tee_a 0xbc3dfba4
+vbmeta_system_a 0xc535de2e
+logo_a 0x41a9ed18
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0xbe9a8b7c 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0x91401993 0x64222767 0xaa5edaa6 0xcc3c2c9e 0x46198d15 0xe166258a 0x933492aa 0x4ac14b74 0x6daecd1 0x84ef1082 0xe40a8e1b 0x87d44114 0xe3f70bdc 0xfc443e03 0x674a4773 0xd86dc80d 0xc7ec521a 0x836c33c9 0x5d02ab78 0x5a4cdc9d 0x21fa697f 0x201db7a0 0xcc9a900e 0x5e0e60f2 0xf5401dbc 0x4d6d4c8d 0x22d82604 0xf3f97cb 0xa00aec8a 0xfc172fbf 0x3afe0613 0x92829344 0x5be6de06 0x83dabeab 0xc76dd1aa 0x5c681155 0xfb89810b 0xb2968290 0x7ca26545 0x663e9c6e 0xcf2777dd 0x23602a00 0x8872700d 0x74c44b8a 0x340b55e5 0x9d1c8f45 0xfc69a82a 0xee029be4 0x61e4e8d2 0x5601ba0c 0xb8002a9 0xf13ed614 0xef1f4061 0x8a2d1d78 0xa5dcef97 0xb3818fcb 0xb7574a87 0x3a8803d8 0xa3cc309a 0xd89ecceb 0x4907c9d5
-userdata 8 0x8b7a042e 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 67 0x8753cbe4 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0xb9491b96 0x99c49f29 0x1bfd3ce7 0x82ccf5df 0xe92a7f07 0x4ff18429 0x87657e39 0xd5d5d34e 0xdd8dfa14 0x1a970c83 0x3c36e58f 0x77e3457c 0xcb221404 0xd0d6d07d 0xd9864b50 0xcb2b1266 0xb6080866 0x8383bcb1 0xfb5e904c 0xcdac5167 0x38e875e4 0xf5c87302 0x68d571be 0x6aeb919e 0x7d4a387e 0xfefa6d1 0x40d79992 0x8db589c9 0x8222293a 0x25d8d153 0x7ec5cc5c 0xfbd2a3d 0xed8a153f 0x602d1a64 0xb97361f2 0x4a2682d 0x93960558 0x4b7b583e 0xb400b132 0x27083df2 0xf5e14c03 0x68a30d19 0xe5de8655 0x2156cdb8 0x30909190 0x65fed2f3 0x438d2b90 0x3a90df58 0x80ae3930 0x245e9442 0xc741724b 0xe71558a0 0xd091105 0x746ec768 0x63a3c0aa 0x3b234a0d 0x1883821e 0xeca04960 0xf8f8a034 0xa956d5d3 0x856f02ac
+userdata 8 0xdde67463 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 873.68 MiB | 873.68 MiB | 0 B | 376 -> 376 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.26 GiB | 3.26 GiB | -48.0 KiB | 1851 -> 1851 |
| `system` | `main_a` | resized | 838.84 MiB | 838.84 MiB | +4.0 KiB | 4220 -> 4220 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 903.61 MiB | 903.62 MiB | +4.0 KiB | 2889 -> 2889 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `20` | `21` |
| `system` | `ro.build.version.security_patch` | changed | `2026-03-01` | `2026-05-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Apr 16 08:29:52 UTC 2026` | `Wed May 20 11:11:10 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1776328192` | `1779275470` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Apr 16 08:29:52 UTC 2026` | `Wed May 20 11:11:10 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1776328192` | `1779275470` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Thu Apr 16 16:33:30 CST 2026` | `Wed May 20 19:16:15 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1776328410` | `1779275775` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `system` | `ro.build.date` | `Thu Apr 16 16:32:42 CST 2026` | `Wed May 20 19:15:14 CST 2026` |
| `system` | `ro.build.date.utc` | `1776328362` | `1779275714` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1064941-p10dp-xxnk4-mmlq6` | `pangu-build-component-system-639881-q6vw9-m1k0j-pzl0m` |
| `system` | `ro.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Thu Apr 16 16:32:42 CST 2026` | `Wed May 20 19:15:14 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1776328362` | `1779275714` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Apr 16 08:29:52 UTC 2026` | `Wed May 20 11:11:10 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1776328192` | `1779275470` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Apr 16 16:32:42 CST 2026` | `Wed May 20 19:15:14 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1776328362` | `1779275714` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Apr 16 08:29:52 UTC 2026` | `Wed May 20 11:11:10 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1776328192` | `1779275470` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Apr 16 08:29:52 UTC 2026` | `Wed May 20 11:11:10 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1776328192` | `1779275470` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.302.0.WNEEUXM` | `OS3.0.303.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~1 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24832 -> 24832 (+0), contexts +0/-0

<details>
<summary>Init `.rc` & `fstab` details (+0 / -0 / ~1)</summary>


**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -11,9 +11,6 @@
     task_profiles DisplayPerformance
     # END Performance_PerformanceEnhance
-    # MIUI ADD: Performance_UnfairMem
-    writepid /proc/mi_mem_engine/sf_pid
-    # END Performance_UnfairMem
     # MIUI ADD: Performance_TurboSched
-    writepid /sys/module/metis/parameters/common_persist_vip_task
+    writepid /sys/module/metis/parameters/common_persist_vip_task /proc/mi_mem_engine/sf_pid
     # END Performance_TurboSched
 
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~13)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | 0 B |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.camera` | updated | `6.4.000380.0` -> `6.4.000420.1` | +6.4 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | -2.7 KiB |
| apk | `com.android.updater` | updated | `9.3.1` -> `9.3.2` | +31.7 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.7.3` -> `17.0.7.10` | +3.8 KiB |
| apk | `com.miui.securitycenter` | updated | `12.4.5-260310.1.1` -> `12.6.1-260422.1.1` | +34.3 KiB |
| apk | `android` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 2 symbol ABI changed, 76 rebuilt)</summary>

- Symbols changed `system/system/lib/android_location_flags_c_lib.so`: +exports (2): `android_location_flags_cache_emergency_callback_mode`, `android_location_flags_check_bypass_permission_before_emergency_mode`
- Symbols changed `system/system/lib64/android_location_flags_c_lib.so`: +exports (2): `android_location_flags_cache_emergency_callback_mode`, `android_location_flags_check_bypass_permission_before_emergency_mode`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 375 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 79 | 1772 | 71 |
| `system` | 0 | 0 | 492 | 3728 | 469 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 367 | 2522 | 303 |
| `vendor` | 0 | 0 | 24 | 6032 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
