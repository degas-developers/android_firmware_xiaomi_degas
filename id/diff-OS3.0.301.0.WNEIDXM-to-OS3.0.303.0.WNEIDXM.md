# Firmware Diff: `OS3.0.301.0.WNEIDXM` -> `OS3.0.303.0.WNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| Build Date | 2026-04-22 | 2026-05-20 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-03-01 | 2026-05-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 3 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 2 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~7 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +0 / -0 / ~981 (15773 unchanged, 839 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
@@ -9,11 +9,11 @@
 ro.product.bootimage.name=missi
 ro.product.exaid.supported=false
-ro.bootimage.build.date=Tue Apr 21 23:18:30 CST 2026
-ro.bootimage.build.date.utc=1776784710
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEIDXM:user/release-keys
+ro.bootimage.build.date=Wed May 20 15:13:29 CST 2026
+ro.bootimage.build.date.utc=1779261209
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEIDXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.301.0.WNEIDXM
+ro.bootimage.build.version.incremental=OS3.0.303.0.WNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `c7902740497b` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b21217db44d0` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `ee4a6af5d80c` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `6c9818414b49` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `efa4c6282e75` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `7b0216c70f82` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `17b06e2c15c9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `e56442c92f84` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `7f0c75b39d49` | - |
| `images/crclist.txt` | changed | 580 B | 579 B | -1 B | `6d6dd3847205` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `35ce5c448784` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `4a68b8f7196c` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `7ce1c23c4762` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `6088426f69fa` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `f2310fad6e84` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `e31c44d18224` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `fe9b2e2b8ed2` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `f01e2f8da636` | `84c6ff760_202604211517` -> `84c6ff760_202605200711` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `1768d59316ed` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `9cfc60006299` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `b6c41681670a` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +2.8 KiB | `a4f111e4f126` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `fcb82fba67a2` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2b64a9d41c86` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `686fd70bd825` | `20260421-151722` -> `20260520-071129` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -4 B | `97edb45bf575` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `ee2cb4c1a135` | - |
| `images/sparsecrclist.txt` | changed | 848 B | 844 B | -4 B | `a5d43f774a46` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `4930d4fa5251` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `6a451372535a` | - |
| `images/super.img` | changed | 8.22 GiB | 8.22 GiB | +4.0 KiB | `0079c56bd7f4` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `e2a583a51764` | - |
| `images/userdata.img` | changed | 916.51 MiB | 916.51 MiB | 0 B | `9251ecc3b44c` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `c7c4b1f9ac83` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `547b77dc8e1f` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f6ddd3696124` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `ebc2c837cb51` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `5cb6151c605e` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `73d06cfe3e0b` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x1252dad8
-init_boot_a 0x5defaaa8
-mcupm_a 0x27180b60
-mcf_ota_a 0x74a805ac
-gz_a 0xbf614159
-spmfw_a 0x879169ab
-mvpu_algo_a 0xf5a34ace
-pi_img_a 0xae85359c
-connsys_bt_a 0x72971f25
-connsys_gnss_a 0xb6ee935e
-vbmeta_vendor_a 0x627eb534
-connsys_wifi_a 0x480bb91c
-preloader2 0x4a580b5c
-dtbo_a 0x6eef8c58
-gpueb_a 0x485c9147
-vbmeta_a 0xae3050a0
-scp_a 0x78734f59
-boot_a 0xcd5dfef2
-preloader1 0x4a580b5c
-lk_a 0x3c094ae3
-ccu_a 0x66c22c53
-vcp_a 0x62e0252b
-apusys_a 0x106e166b
-dpm_a 0xed14052d
-sspm_a 0x986cc238
-tee_a 0x93c15f90
-vbmeta_system_a 0x280a943
-logo_a 0xa73a0b1c
+vendor_boot_a 0x9c0b27c1
+init_boot_a 0x7b703ede
+mcupm_a 0x74054dde
+mcf_ota_a 0xde5464e
+gz_a 0x666b9766
+spmfw_a 0x85bd2fdc
+mvpu_algo_a 0xe3205b86
+pi_img_a 0xbcf1c24c
+connsys_bt_a 0xea4efdd6
+connsys_gnss_a 0xcbc0121
+vbmeta_vendor_a 0x17b9a9ad
+connsys_wifi_a 0x97f20da6
+preloader2 0xc0bc77ee
+dtbo_a 0x26b52584
+gpueb_a 0x4d96d6e6
+vbmeta_a 0x182d3aca
+scp_a 0x7f20dad0
+boot_a 0xd54a86c8
+preloader1 0xc0bc77ee
+lk_a 0xda80fb9a
+ccu_a 0x79815726
+vcp_a 0xb5b83331
+apusys_a 0xb7f19785
+dpm_a 0xd19bfb65
+sspm_a 0x5b59f170
+tee_a 0xfcdaaa28
+vbmeta_system_a 0x9020d4bb
+logo_a 0x41a9ed18
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x14f532a0 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0xc066660a 0xf6b4fd44 0xfaef751a 0x4b498fee 0x12f346e0 0xc2b0ca43 0x1a1bed72 0x908f779c 0x940decea 0x55e1389f 0x31479189 0xcc7a1169 0xbcb1d08b 0xe3054bb4 0xe92a436d 0x10c27e29 0x12d30020 0xdd2a0b8a 0x427c69ae 0x8943fb3c 0xab45be12 0xd164c5b0 0xd0afbb98 0xb7fb8560 0xdf559685 0xf277a5c6 0xb76ebf79 0x464fd485 0x3ed579c0 0xc6777d3b 0xf3d2bd03 0x6cd13323 0xca2860cc 0x2c817f9c 0x4e2f288e 0x1793798d 0x95a06db7 0x2a4a71bb 0x3e7b215 0x4a835487 0x7532c0b2 0x22239016 0xf9d4f511 0x208ebf7d 0x8f97db92 0x1e9cc18c 0xd674cb03 0xa1cc5609 0x37c81e45 0x224ea6fa 0x423e84ab 0xbe9d2cde 0x828b0f6c 0x6df3ed57 0xeb54ca64 0xd055f058 0x7cb8509b 0xbdb1b750 0xae5e67dc 0x285a8ed6
-userdata 8 0x8adeddfd 0x48fce8d9 0x39f33cce 0xc0aaeea0 0xf79ca94c 0xf9b87176 0xfb6c291d 0x116472b7
+super 66 0xc01a2b0 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0x96fc57dc 0x8dde34dd 0x458a71b7 0x90fedf56 0xd375553a 0x4bca652a 0x9e0f2c4d 0x849969b 0x940decea 0x7b04a8d0 0x31479189 0xcc7a1169 0xbcb1d08b 0xe698c6ce 0xe92a436d 0x97022882 0xe1869dad 0xdd2a0b8a 0x569e05e7 0xe3611b55 0xf1892249 0x9e74924b 0xd0afbb98 0x701ec404 0xb253891e 0xf436a60e 0x6a99595b 0x369dc963 0xef63dcc6 0x504984eb 0x1d607bb7 0xf4963ad0 0x888c7fc 0x4220d72 0xf425cfb3 0x364dacf8 0xaa939648 0xd12656b5 0xfac1d6db 0x8d04653c 0x3f5c107 0x577dc016 0x78b4e6f9 0x6b336f6f 0x4066e7a1 0xe6a72e5f 0xc2e9c1a2 0xf7a04a17 0x38129321 0xfaa125bd 0x6914fcf8 0xd0593085 0xc1c03316 0xd5f35514 0x1699c794 0xc8f546c7 0xa1993536 0x23483fc0 0x5a5bb541 0x5f884c0a
+userdata 8 0xc1d8c235 0x48fce8d9 0x39f33cce 0xc0aaeea0 0xf79ca94c 0xf9b87176 0xfb6c291d 0x116472b7
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 897.62 MiB | 897.62 MiB | 0 B | 236 -> 236 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.16 GiB | 3.16 GiB | 0 B | 1843 -> 1843 |
| `system` | `main_a` | resized | 838.84 MiB | 838.84 MiB | +4.0 KiB | 4220 -> 4220 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 903.61 MiB | 903.62 MiB | +4.0 KiB | 2889 -> 2889 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `system` | `ro.build.version.security_patch` | changed | `2026-03-01` | `2026-05-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Apr 21 15:10:56 UTC 2026` | `Wed May 20 07:06:26 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1776784256` | `1779260786` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Apr 21 15:10:56 UTC 2026` | `Wed May 20 07:06:26 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1776784256` | `1779260786` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `product` | `ro.product.build.date` | `Tue Apr 21 23:19:24 CST 2026` | `Wed May 20 15:14:23 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1776784764` | `1779261263` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `system` | `ro.build.date` | `Tue Apr 21 23:18:30 CST 2026` | `Wed May 20 15:13:29 CST 2026` |
| `system` | `ro.build.date.utc` | `1776784710` | `1779261209` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.301.0.WNEIDXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1073698-k1mfh-56flr-mxwfz` | `pangu-build-component-system-1117258-83sf8-k6nj1-vqgr1` |
| `system` | `ro.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `system` | `ro.system.build.date` | `Tue Apr 21 23:18:30 CST 2026` | `Wed May 20 15:13:29 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1776784710` | `1779261209` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Apr 21 15:10:56 UTC 2026` | `Wed May 20 07:06:26 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1776784256` | `1779260786` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Apr 21 23:18:30 CST 2026` | `Wed May 20 15:13:29 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1776784710` | `1779261209` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Apr 21 15:10:56 UTC 2026` | `Wed May 20 07:06:26 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1776784256` | `1779260786` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Apr 21 15:10:56 UTC 2026` | `Wed May 20 07:06:26 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1776784256` | `1779260786` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.301.0.WNEIDXM` | `OS3.0.303.0.WNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEIDXM:user/release-keys` |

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
<summary>APK & APEX changes (+0 / -0 / ~9)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | 0 B |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | -2.7 KiB |
| apk | `android` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 2 symbol ABI changed, 75 rebuilt)</summary>

- Symbols changed `system/system/lib/android_location_flags_c_lib.so`: +exports (2): `android_location_flags_cache_emergency_callback_mode`, `android_location_flags_check_bypass_permission_before_emergency_mode`
- Symbols changed `system/system/lib64/android_location_flags_c_lib.so`: +exports (2): `android_location_flags_cache_emergency_callback_mode`, `android_location_flags_check_bypass_permission_before_emergency_mode`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 235 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 71 | 1772 | 67 |
| `system` | 0 | 0 | 491 | 3729 | 469 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 367 | 2522 | 303 |
| `vendor` | 0 | 0 | 24 | 6032 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
