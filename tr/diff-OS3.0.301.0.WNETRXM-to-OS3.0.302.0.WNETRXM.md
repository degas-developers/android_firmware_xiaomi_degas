# Firmware Diff: `OS3.0.301.0.WNETRXM` -> `OS3.0.302.0.WNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| Build Date | 2026-05-06 | 2026-06-12 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-04-01 | 2026-06-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (40 build-metadata props) |
| VINTF HAL changes | 1 |
| APKs added / removed / updated | +0 / -1 / ~127 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +23 / -13 / ~1587 (15146 unchanged, 1053 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~2 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~7 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 7 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/binder_prio.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/mtk_fpsgo.ko`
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
-ro.bootimage.build.date=Wed May  6 20:38:19 CST 2026
-ro.bootimage.build.date.utc=1778071099
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETRXM:user/release-keys
+ro.bootimage.build.date=Fri Jun 12 11:04:43 CST 2026
+ro.bootimage.build.date.utc=1781233483
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.301.0.WNETRXM
+ro.bootimage.build.version.incremental=OS3.0.302.0.WNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `5b9af7ee8bb5` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `4114fa433fc2` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `bdbd9032059f` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `2bb31fa387da` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `b686b0bbe1d3` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `823656dd4ef2` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `494778cdf46d` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `e1bbebd1d23e` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `4c366975ccff` | - |
| `images/crclist.txt` | changed | 578 B | 578 B | 0 B | `7fc1f6356e09` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `c7dc3db9a874` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `44f6dd5a8fc5` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `a2c8c7df458a` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `9fda2f9f651e` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `a73b70a224bd` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `648ef1b6a752` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `b8f15e20e31d` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `a78f35b72801` | `84c6ff760_202605061245` -> `84c6ff760_202606120306` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `081335c7b62a` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `ea3d2c631763` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `cf1b94eacbb6` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +1.2 KiB | `f31bb77a5060` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `bff7cfe6bcb2` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `0c12f3aea820` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `bfc8df461c72` | `20260506-124550` -> `20260612-030600` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -3 B | `c9a4a383277a` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `17c99a293cb9` | - |
| `images/sparsecrclist.txt` | changed | 846 B | 847 B | +1 B | `55e54882a9f4` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `a60798177df6` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `29fab1505b25` | - |
| `images/super.img` | changed | 8.16 GiB | 8.20 GiB | +32.44 MiB | `5dbfe2d184d4` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `aa1d271a04bc` | - |
| `images/userdata.img` | changed | 918.52 MiB | 918.52 MiB | 0 B | `c51102b640f6` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `db166203e488` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `ad82138cd807` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `232530f96df3` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `8778691a7342` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `af476b5f768f` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `9e03a93874d5` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x7332c505
-init_boot_a 0x78d5d4c3
-mcupm_a 0xd31c4efc
-mcf_ota_a 0x7d615bd1
-gz_a 0x6be7a536
-spmfw_a 0xb7ca34d2
-mvpu_algo_a 0x9adbcb1b
-pi_img_a 0xfb24a165
-connsys_bt_a 0x86190558
-connsys_gnss_a 0xa12eb8b7
-vbmeta_vendor_a 0x4301e87d
-connsys_wifi_a 0xcf2c1d57
-preloader2 0x8b04a4e0
-dtbo_a 0x2d93a2d4
-gpueb_a 0x39111d5
-vbmeta_a 0xad8a9b5
-scp_a 0x17710533
-boot_a 0xbd15e636
-preloader1 0x8b04a4e0
-lk_a 0x43f22921
-ccu_a 0xe07041f1
-vcp_a 0xe5321e94
-apusys_a 0x697dc79
-dpm_a 0xaf07be3e
-sspm_a 0x933ea649
-tee_a 0x66c5e882
-vbmeta_system_a 0xb1c270d0
-logo_a 0x4bdc4627
+vendor_boot_a 0xba76869d
+init_boot_a 0x626a5b0
+mcupm_a 0x7678a07f
+mcf_ota_a 0xfa7d4572
+gz_a 0x88b607d
+spmfw_a 0x24c5db6
+mvpu_algo_a 0x5af527bf
+pi_img_a 0x24597329
+connsys_bt_a 0x5ee4181a
+connsys_gnss_a 0x7b9dfb76
+vbmeta_vendor_a 0x53832dc6
+connsys_wifi_a 0x61dab289
+preloader2 0xd6960deb
+dtbo_a 0x6700d7bc
+gpueb_a 0x7c5fcadb
+vbmeta_a 0x776699d0
+scp_a 0xfc763a0f
+boot_a 0xe68b51e9
+preloader1 0xd6960deb
+lk_a 0xa0f18a52
+ccu_a 0x61cc3ae6
+vcp_a 0xf9363f14
+apusys_a 0x4bb2491e
+dpm_a 0x86bcb640
+sspm_a 0x246fb123
+tee_a 0x5e05526c
+vbmeta_system_a 0x14a59f2e
+logo_a 0x3388dcf3
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0xc5588455 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0x32a4e94f 0x2abb048 0x73e69516 0xf79ef9fb 0x32fe46f1 0xdce50a59 0xa50b774c 0x55a1e9f0 0xaf970b30 0x75fdbaa7 0xf876592e 0x6e868df4 0xc2f4bfde 0x38ffa801 0x3211536b 0xb3d85a93 0x5c31c92a 0x1ddcecd 0xed8ffd78 0xf3721877 0x40e3ec76 0x6579742a 0x391f4785 0x984e5594 0x49c7e03f 0xb9c187be 0x6b6fbf73 0xa36d8323 0xf9900315 0x72af6746 0x20037959 0x36cbaefe 0xd95820ae 0xc76dd1aa 0x8a02fff9 0x6b0931fa 0x13127cab 0x36051793 0x8a0f5812 0x567a33b5 0x23602a00 0xbfb701b9 0xdf7c9dac 0x340b55e5 0x9d1c8f45 0xfc69a82a 0xee029be4 0x579cdbe9 0x977b1d63 0x9585b83d 0x142a5b5c 0xacd92936 0x9251c3eb 0x978dc796 0x3af4db77 0x7562b375 0xe9b450b 0x2154735b 0xf05be1b6 0x259e0cea
-userdata 8 0x39dafd4c 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
+super 66 0x17a86cdf 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x7659b648 0x89d9706b 0xe91aa896 0x5a646471 0xa09beb74 0xbb881abb 0x7bd785b6 0x68fc6b96 0xd30c2024 0xdf7fe482 0xe163e554 0x23d621e1 0x9f910259 0x2f57feb7 0xf11c9444 0x3a174eda 0xaf257023 0x3b53c2dc 0x5028f6e 0xb94c0fa3 0x55038389 0xa27a2642 0x1ad06da9 0x7c9e53bf 0xa2ad05ea 0x2d33f4ca 0x1f202c51 0x1ce7af53 0xe0e13967 0x838d0f44 0x22089e6f 0xf9a91612 0x44f94d4e 0x6ce88697 0x75cbe708 0x6270802 0x3d74cf3c 0xa05aae41 0x89baea2a 0x6ae609f3 0x28150cc2 0x260efb17 0xafefac78 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0x73000579 0x59fc9b14 0x168813bd 0x4948e401 0xadf9e454 0x75d28484 0x6a2b81fa 0x7d97b546 0x3c74a2c6 0x517e1fd4 0xc56f032b 0x3de1f800 0xc6daeeeb
+userdata 8 0x3e78134c 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 845.43 MiB | 853.98 MiB | +8.55 MiB | 228 -> 226 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.48 MiB | +4.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.16 GiB | 3.18 GiB | +18.17 MiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 838.84 MiB | 839.62 MiB | +800.0 KiB | 4220 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 903.61 MiB | 908.62 MiB | +5.01 MiB | 2889 -> 2896 |
| `vendor` | `main_a` | unchanged | 1.60 GiB | 1.60 GiB | 0 B | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.beta` | added | - | `false` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `mi_ext` | `ro.mi.xms.version.incremental` | changed | `C07` | `C09` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202512` | `16_202603` |
| `system` | `ro.build.version.security_patch` | changed | `2026-04-01` | `2026-06-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed May  6 12:36:34 UTC 2026` | `Fri Jun 12 03:00:49 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1778070994` | `1781233249` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed May  6 12:36:34 UTC 2026` | `Fri Jun 12 03:00:49 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1778070994` | `1781233249` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `product` | `ro.product.build.date` | `Wed May  6 20:39:13 CST 2026` | `Fri Jun 12 11:05:34 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1778071153` | `1781233534` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `system` | `ro.build.date` | `Wed May  6 20:38:19 CST 2026` | `Fri Jun 12 11:04:43 CST 2026` |
| `system` | `ro.build.date.utc` | `1778071099` | `1781233483` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.301.0.WNETRXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-628171-s9s7q-225bt-56kmg` | `pangu-build-component-system-1160387-3dmgt-pqpr3-ktmzv` |
| `system` | `ro.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `system` | `ro.system.build.date` | `Wed May  6 20:38:19 CST 2026` | `Fri Jun 12 11:04:43 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1778071099` | `1781233483` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed May  6 12:36:34 UTC 2026` | `Fri Jun 12 03:00:49 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1778070994` | `1781233249` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed May  6 20:38:19 CST 2026` | `Fri Jun 12 11:04:43 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1778071099` | `1781233483` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Wed May  6 12:36:34 UTC 2026` | `Fri Jun 12 03:00:49 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1778070994` | `1781233249` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed May  6 12:36:34 UTC 2026` | `Fri Jun 12 03:00:49 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1778070994` | `1781233249` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.301.0.WNETRXM` | `OS3.0.302.0.WNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:com.google.android.moseyservice` (format=aidl;transport=;versions=;fqnames=)
- Init `.rc` & `fstab`: +1 / -0 / ~7 files
- SELinux policy: types +5/-0, attributes +5/-0, allow rules 24832 -> 24887 (+55), contexts +6/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~7)</summary>

- Added: `system_ext/etc/init/init.hybrid_control.rc`

**`system/system/etc/init/cameraserver.rc`**

```diff
--- a/system/system/etc/init/cameraserver.rc
+++ b/system/system/etc/init/cameraserver.rc
@@ -12,5 +12,7 @@
 # END Camera_PerformanceEnhance
     rlimit rtprio 10 10
-    capabilities SYS_NICE
+# MIUI MOD: Camera_MemoryEnhance
+    capabilities SYS_NICE FOWNER
+# END Camera_MemoryEnhance
     onrestart class_restart cameraWatchdog
     interface aidl android.frameworks.cameraservice.service.ICameraService/default
```

**`system/system/etc/init/hw/init.rc`**

```diff
--- a/system/system/etc/init/hw/init.rc
+++ b/system/system/etc/init/hw/init.rc
@@ -1758,4 +1758,6 @@
   write /sys/fs/erofs/${dev.mnt.dev.cust}/iostat_enable 1
   write /sys/devices/platform/${ro.boot.boot_devices}/ufs_monitor/monitor_enable 1
+  write /sys/devices/platform/soc/112b0000.ufshci/ufs_monitor/monitor_enable 1
+  write /sys/devices/platform/soc/16810000.ufshci/ufs_monitor/monitor_enable 1
 on property:persist.sys.stability.iostat=false
   write /sys/fs/f2fs/${dev.mnt.dev.data}/en_iostat_enable 0
@@ -1771,4 +1773,6 @@
   write /sys/fs/erofs/${dev.mnt.dev.cust}/iostat_enable 0
   write /sys/devices/platform/${ro.boot.boot_devices}/ufs_monitor/monitor_enable 0
+  write /sys/devices/platform/soc/112b0000.ufshci/ufs_monitor/monitor_enable 0
+  write /sys/devices/platform/soc/16810000.ufshci/ufs_monitor/monitor_enable 0
 
 on property:persist.sys.stability.fault_report=true
```

**`system/system/etc/init/perfetto.rc`**

```diff
--- a/system/system/etc/init/perfetto.rc
+++ b/system/system/etc/init/perfetto.rc
@@ -21,4 +21,13 @@
     group nobody
     task_profiles ProcessCapacityHigh
+
+service traced_lite /system/bin/traced
+    class late_start
+    disabled
+    socket traced_consumer stream 0666 root root
+    socket traced_producer stream 0666 root root
+    user nobody
+    group nobody
+    task_profiles CPUSET_SP_BACKGROUND
 
 # traced_relay relays its local producer's data to a central traced service
@@ -52,4 +61,19 @@
     shared_kallsyms
 
+service traced_probes_lite /system/bin/traced_probes
+    class late_start
+    disabled
+    user nobody
+    # Despite the "log" group below, traced_probes is allowed to read log
+    # only on userdebug/eng via selinux (see traced_probes.te).
+    group nobody readproc log readtracefs
+    task_profiles CPUSET_SP_BACKGROUND
+    # Clean up procfs configuration even if traced_probes crashes
+    # unexpectedly.
+    onrestart exec_background - nobody shell -- /system/bin/traced_probes --cleanup-after-crash
+    file /dev/kmsg w
+    capabilities DAC_READ_SEARCH
+    shared_kallsyms
+
 on property:persist.device_config.global_settings.sys_traced=1
     setprop persist.traced.enable 1
@@ -99,4 +123,10 @@
     start traced_relay
     start traced_probes
+
+on property:ro.config.low_ram.threshold_gb=99 && property:ro.config.low_ram.version=2 && property:persist.traced.taskprofile.background=true
+    stop traced
+    stop traced_probes
+    start traced_lite
+    start traced_probes_lite
 
 # Reset the Perfetto guard rail state on boot:
```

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

**`system_ext/etc/init/consyslogger.rc`**

```diff
--- a/system_ext/etc/init/consyslogger.rc
+++ b/system_ext/etc/init/consyslogger.rc
@@ -8,6 +8,9 @@
     disabled
 
-on property:vendor.connsys.driver.ready=yes && property:vendor.connsysfw.exit=
+# MIUI MOD: WIFI_LogEnhance
+# avoid start connsyslogger service if we expect the connsys log is off.
+on property:persist.vendor.connsysfw.enable=true && property:vendor.connsys.driver.ready=yes && property:vendor.connsysfw.exit=
     start connsyslogger
+# END WIFI_LogEnhance
 
 on property:persist.vendor.em.dy.debug=1
```

**`system_ext/etc/init/init.hyos_spawner.rc`**

```diff
--- a/system_ext/etc/init/init.hyos_spawner.rc
+++ b/system_ext/etc/init/init.hyos_spawner.rc
@@ -7,5 +7,5 @@
 
 on property:init.svc.zygote=running
-    setprop rust.runtime_version 1.3.0
+    setprop rust.runtime_version 1.5.0
 
 on property:init.svc.zygote=running && property:rust.runtime_active=1
```

**`vendor/etc/init/android.hardware.graphics.allocator-V2-service-mediatek.rc`**

```diff
--- a/vendor/etc/init/android.hardware.graphics.allocator-V2-service-mediatek.rc
+++ b/vendor/etc/init/android.hardware.graphics.allocator-V2-service-mediatek.rc
@@ -7,3 +7,4 @@
     onrestart restart vendor.hwcomposer-3-2
     onrestart restart camerahalserver
-    writepid /sys/kernel/reserve_pool/pid
+    writepid /sys/kernel/reserve_pool/pid /proc/sys/binder_prio/gallocator_pid
+
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -1 / ~129)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.payment` | removed | `1.15.0-global` | -15.39 MiB |
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | +12.0 KiB |
| apk | `com.android.mms` | updated | `17.0.1.46-gl` -> `17.0.2.32-gl` | -430.8 KiB |
| apk | `com.android.soundrecorder` | updated | `7.8.6` -> `7.8.9.3-bc34f3e22` | +356.9 KiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20250907_01_RC00.phone_dynamic` -> `messages.android_20260126_00_RC00.phone_dynamic` | -2.59 MiB |
| apk | `com.google.android.as` | updated | `B.9.playstore.oemminimal.791909054` -> `B.19.playstore.oemminimal.836618692` | +430.2 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.811839831` -> `1.0.release.836669443` | +6.32 MiB |
| apk | `com.google.android.contacts` | updated | `4.64.27.807337001` -> `4.70.28.852482159` | +356.3 KiB |
| apk | `com.google.android.dialer` | updated | `192.0.806919635` -> `204.0.852029473` | +1.34 MiB |
| apk | `com.mi.global.bbs` | updated | `5.4.23` -> `5.4.37` | +2.25 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.47.1.2-gn` -> `14.54.0.1-gn` | +27.18 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.47` -> `13.33.48` | +80.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.7.0` -> `16.2.8.0` | +16.0 KiB |
| apk | `com.miui.euicc` | updated | `4.0.7.1` -> `4.0.8.1` | 0 B |
| apk | `com.miui.huanji` | updated | `4.5.5.5` -> `4.5.6.2` | +393.3 KiB |
| apk | `com.miui.videoplayer` | updated | `2025060106(MiVideo-GROM)` -> `2025060109(MiVideo-GROM)` | -4.07 MiB |
| apk | `com.miui.yellowpage` | updated | `23.0.260309` -> `23.0.260506` | -163.8 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.1.4` -> `G-17.1.8` | +208.2 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.92` -> `2.5.03` | +8.0 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.47.09` -> `3.47.11` | -12 B |
| apk | `com.android.camera` | updated | `6.4.000420.1` -> `6.4.000470.0` | +1.24 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.chrome` | updated | `140.0.7339.207` -> `143.0.7499.192` | +5.09 MiB |
| apk | `com.android.deskclock` | updated | `17.45.0` -> `17.61.0` | +128.6 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | -6.4 KiB |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `3.0.4.32-global` -> `3.0.5.14-global` | +1.48 MiB |
| apk | `com.android.updater` | updated | `9.3.1` -> `9.3.5` | +42.7 KiB |
| apk | `com.android.vending` | updated | `48.9.30-31 [0] [PR] 834517506` -> `50.1.33-29 [0] [PR] 867780628` | +2.69 MiB |
| apk | `com.bsp.catchlog` | updated | `1.3.7` -> `1.4.7` | +210.9 KiB |
| apk | `com.google.android.apps.docs` | updated | `2.25.380.0.all.alldpi` -> `2.26.027.4.all.alldpi` | +2.01 MiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.802985534` -> `1.0.833807547` | +610.2 KiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2025.08.06.791860033.0-release_gms` -> `2026.01.08.855751933.1-release_gms` | +1.87 MiB |
| apk | `com.google.android.apps.tachyon` | updated | `326.0.810633361.duo.android_20250922.02_p1` -> `342.0.855104646.duo.android_20260112.01_p0` | +3.49 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.32.800272665 (762847)` -> `1.36.834316632 (787857)` | +221.2 KiB |
| apk | `com.google.android.apps.youtube.music` | updated | `8.38.52` -> `9.03.52` | +1.22 MiB |
| apk | `com.google.android.configupdater` | updated | `16-13928101` -> `16-14848146` | -189.4 KiB |
| apk | `com.google.android.gm` | updated | `2025.09.22.811856720.Release` -> `2025.12.29.855765709.Release` | +881.9 KiB |
| apk | `com.google.android.gms` | updated | `25.38.30 (260400-807569344)` -> `26.04.38 (260400-867839860)` | +16.63 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `16.41.36.ve.arm64` -> `17.5.42.ve.arm64` | +1.48 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `16.0.5.804347959-release-arm64-v8a` -> `16.5.2.838613058-release-arm64-v8a` | -217.6 KiB |
| apk | `com.google.android.onetimeinitializer` | updated | `16-13928101` -> `16-14848146` | -12.5 KiB |
| apk | `com.google.android.trichromelibrary` | updated | `140.0.7339.207` -> `143.0.7499.192` | +4.08 MiB |
| apk | `com.google.android.videos` | updated | `4.39.3507.800854208.8-release` -> `4.39.3896.837424156.1-release` | +932.3 KiB |
| apk | `com.google.android.webview` | updated | `140.0.7339.207` -> `143.0.7499.192` | +628.3 KiB |
| apk | `com.google.android.youtube` | updated | `20.38.37` -> `21.03.36` | +2.15 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250221` -> `V1-250228` | +329.0 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.70` -> `3.1.0.74` | 0 B |
| apk | `com.milink.service` | updated | `17.2.0.3.2602061927-global` -> `17.2.2.1.2604211938-global` | +448.6 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.99.6` -> `4.7.1` | -3.99 MiB |
| apk | `com.miui.aod` | updated | `DEV-2328.0.0.1-03112240` -> `DEV-2338.0.0.1-05221956` | +39.7 KiB |
| apk | `com.miui.backup` | updated | `7.0.0.9-OS3` -> `7.1.0.6-OS3` | +238.0 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.7.10` -> `17.0.7.30` | -2.52 MiB |
| apk | `com.miui.calculator` | updated | `16.2.2` -> `16.2.8` | 0 B |
| apk | `com.miui.cit` | updated | `1.6.6` -> `1.7.8` | -258.3 KiB |
| apk | `com.miui.cleaner` | updated | `1025.1.260302.release` -> `1034.1.260507.release` | -193.4 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.42.6` -> `1.12.1.6.42.9` | +268.0 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.6.90` -> `1.12.0.8.72` | +853.6 KiB |
| apk | `com.miui.gallery` | updated | `4.3.1.9-global` -> `4.3.1.11-global` | +4.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.05.2258-03201802` -> `RELEASE-6.01.05.2412-06021643` | +92.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `2.3.0.5-global` -> `2.3.0.8.3-global` | +19.6 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2103260204(MediaViewer-Global-ROM)` -> `v2103260403(MediaViewer-Global-ROM)` | -3.4 KiB |
| apk | `com.miui.miservice` | updated | `17.0.0.0.gb` -> `17.0.0.2.gb` | +24.0 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `4.13.2.global` -> `4.13.7.global` | +72.2 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20260312` -> `15-3.2-3-20260527` | +1020.1 KiB |
| apk | `com.miui.miwallpaper` | updated | `5.4.5-ALPHA-02251931` -> `5.5.4-ALPHA-05181757` | -6.62 MiB |
| apk | `com.miui.msa.global` | updated | `2026.03.13.00-release` -> `2026.03.25.00-release` | +28.0 KiB |
| apk | `com.miui.notes` | updated | `2.3.5.1` -> `2.4.0.9` | -1.73 MiB |
| apk | `com.miui.notification` | updated | `2.1.0.68.0` -> `2.1.1.54.0` | 0 B |
| apk | `com.miui.phrase` | updated | `4.7.4` -> `4.7.8` | +24.0 KiB |
| apk | `com.miui.player` | updated | `9.28.02.111719i` -> `9.37.04.052118i` | +3.74 MiB |
| apk | `com.miui.qr` | updated | `2026_03_20_12_30` -> `2026_03_25_11_11` | +4.0 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.6.2.11-02251424` -> `RELEASE-1.6.2.30-04281457` | -1.14 MiB |
| apk | `com.miui.securitycenter` | updated | `12.4.5-260310.1.1` -> `12.6.1-260422.1.1` | +34.3 KiB |
| apk | `com.miui.securitycore` | updated | `3.2.9-3-260224` -> `3.3.9-3-260514` | +348.8 KiB |
| apk | `com.miui.thirdappassistant` | updated | `5.6-global` -> `5.8-global` | -570.7 KiB |
| apk | `com.miui.touchassistant` | updated | `16.0.1.8.0` -> `16.0.1.9.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-17.0.3.19` -> `G-17.0.3.25` | +40.3 KiB |
| apk | `com.xiaomi.account` | updated | `R-25.10.23.03` -> `R-26.01.30.03` | +1.09 MiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.11.2.60` -> `5.12.6.60` | +674.6 KiB |
| apk | `com.xiaomi.aicr` | updated | `3.16.8` -> `3.17.3` | -35.57 MiB |
| apk | `com.xiaomi.aiservice` | updated | `3.11.2_0b06116_260228_exp` -> `3.12.2_dd2be79_260427_exp` | +259.1 KiB |
| apk | `com.xiaomi.discover` | updated | `25.3.2.863` -> `26.05.19.872` | +166.9 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `5.1.143.10` -> `5.1.209.10` | +422.0 KiB |
| apk | `com.xiaomi.mirror` | updated | `17.01.13-02.28.global` -> `17.01.22-04.13.global` | +206.7 KiB |
| apk | `com.xiaomi.misettings` | updated | `16.3.260227.00` -> `16.3.260508.00` | +172.2 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `26.01.20-R` -> `26.03.13-R` | -1.88 MiB |
| apk | `com.xiaomi.xmsf` | updated | `6.2.1-G` -> `6.2.42-G` | +1.15 MiB |
| apk | `com.xiaomi.xmsfkeeper` | updated | `1.0.7` -> `1.0.8` | +8 B |
| apk | `miui.systemui.plugin` | updated | `17.1.4.22.0` -> `17.1.5.4.0` | +477.1 KiB |
| apk | `android` | updated | `16` -> `16` | 0 B |
| apk | `com.android.certinstaller` | updated | `16` -> `16` | 0 B |
| apk | `com.android.htmlviewer` | updated | `16` -> `16` | 0 B |
| apk | `com.android.keychain` | updated | `16` -> `16` | 0 B |
| apk | `com.android.phone` | updated | `16` -> `16` | +100.1 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.downloads` | updated | `25.11.20.101` -> `25.11.20.102` | -16.0 KiB |
| apk | `com.android.providers.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | +24.1 KiB |
| apk | `com.android.stk` | updated | `16` -> `16` | 0 B |
| apk | `com.google.android.ext.shared` | updated | `1` -> `1` | 0 B |
| apk | `com.google.android.packageinstaller` | updated | `16-14547281` -> `16-14848146` | -399.2 KiB |
| apk | `com.google.android.printservice.recommendation` | updated | `1.3.0` -> `1.3.0` | -4.0 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.printspooler` | updated | `16` -> `16` | +48.1 KiB |
| apk | `com.android.provision` | updated | `16` -> `16` | +8.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | +1022.6 KiB |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | +40.6 KiB |
| apk | `com.debug.loggerui` | updated | `6.2.0` -> `6.2.0` | 0 B |
| apk | `com.google.android.feedback` | updated | `16-13928101` -> `16-14848146` | -12.0 KiB |
| apk | `com.google.android.gsf` | updated | `16-13928101` -> `16-14848146` | +3.12 MiB |
| apk | `com.google.android.setupwizard` | updated | `236.827749626` -> `236.871377611` | +1.79 MiB |
| apk | `com.lbe.security.miui` | updated | `1.9.2` -> `1.9.2` | 0 B |
| apk | `com.mediatek.ims` | updated | `16` -> `16` | 0 B |
| apk | `com.mediatek.lbs.em2.ui` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.audiomonitor` | updated | `16.3.2` -> `16.3.2` | 0 B |
| apk | `com.miui.daemon` | updated | `2.2.2` -> `2.2.2` | -4.0 KiB |
| apk | `com.miui.misightservice` | updated | `0.9.5` -> `0.9.5` | +3.9 KiB |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | +166.4 KiB |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | +24.1 KiB |
| apk | `com.xiaomi.bluetooth` | updated | `16` -> `16` | +20.0 KiB |
| apk | `com.xiaomi.cameramind` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.xiaomi.finddevice` | updated | `20.0.5` -> `20.0.6` | 0 B |
| apk | `com.xiaomi.hypercomm` | updated | `15.0.0` -> `15.0.0` | +79 B |
| apk | `com.xiaomi.phone` | updated | `15.0.2` -> `15.0.2` | 0 B |
| apk | `com.xiaomi.touchservice` | updated | `16` -> `16` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+12 / -3 / 34 DT_NEEDED changed, 254 rebuilt)</summary>

- Added `system/system/lib/android.hardware.thermal-V2-ndk.so` (arm)
- Added `system/system/lib64/android.hardware.thermal-V2-ndk.so` (aarch64)
- Added `system/system/lib64/libhex.dylib.so` (aarch64)
- Added `system_ext/bin/hybrid_control` (aarch64)
- Added `system_ext/lib64/libhyper_os_bluetooth_private.dylib.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_bluetooth_public.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_dfp_public.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_dfx_public.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_prediction_private.dylib.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_prediction_public.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_toggle_private.dylib.so` (aarch64)
- Added `system_ext/lib64/libhyper_os_toggle_public.so` (aarch64)
- Removed `system_ext/lib64/libhyper_os_binder.dylib.so` (aarch64)
- Removed `system_ext/lib64/libhyper_os_schema.dylib.so` (aarch64)
- Removed `system_ext/lib64/libhyper_os_std.dylib.so` (aarch64)
- Dependencies changed `system_ext/lib/libcameradngimpl.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib/libmisurfaceflinger.so`: +android.hardware.thermal-V2-ndk.so
- Dependencies changed `system_ext/lib64/libcameradngimpl.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libhyper_os_accessibility_private.dylib.so`: +libhyper_os_media_private.dylib.so; -libhyper_os_network_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_account_private.dylib.so`: +libhyper_os_resources_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_aidl.dylib.so`: +libbytemuck.dylib.so,libhex.dylib.so,liblock_api.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_app_public.so`: +libbinder_ndk_sys.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_appwidget_private.dylib.so`: -libhyper_os_media_store_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_appwidget_public.so`: -libhyper_os_schema.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_background_tasks_private.dylib.so`: +libhyper_os_media_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_backup_private.dylib.so`: +libhyper_os_media_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_core_data_public.so`: +libparking_lot.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_file_access_private.dylib.so`: -libhyper_os_app_private.dylib.so,libhyper_os_foundation_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_foundation_private.dylib.so`: +libhyper_os_service_manager.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_intent_private.dylib.so`: +libhyper_os_media_store_private.dylib.so,libparking_lot.dylib.so; -libhyper_os_broadcast_private.dylib.so,libhyper_os_system_private.dylib.so,libsysinfo.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_keyguard_manager_private.dylib.so`: +libhyper_os_foundation_private.dylib.so; -libhyper_os_app_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_media_private.dylib.so`: +libhyper_os_user_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_media_store_private.dylib.so`: +libparking_lot.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_network_private.dylib.so`: +libhyper_os_media_private.dylib.so,libhyper_os_media_store_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_network_public.so`: +libhyper_os_media_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_role_private.dylib.so`: +libabi_stable.dylib.so,libbinder_ndk.so,libhyper_os_aidl.dylib.so,libstd.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_role_public.so`: +libhyper_os_sys.dylib.so,liblog_rust.dylib.so,libstd.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_schema_private.dylib.so`: +libparking_lot.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_security_private.dylib.so`: +libhyper_os_media_store_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_security_public.so`: -libhyper_os_system_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_storage_private.dylib.so`: +libhyper_os_foundation_private.dylib.so,libhyper_os_media_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_storage_public.so`: +libhyper_os_core_system_private.dylib.so,libhyper_os_media_private.dylib.so; -libhyper_os_media_store_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_system_private.dylib.so`: +libanyhow.dylib.so,libhyper_os_media_private.dylib.so,libhyper_os_media_store_private.dylib.so,libhyper_os_notification_private.dylib.so,libhyper_os_resources_private.dylib.so,libryu.dylib.so,libserde_json.dylib.so; -libhyper_os_foundation_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_telephony_private.dylib.so`: +libhyper_os_core_data_private.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_text_classifier_private.dylib.so`: +libparking_lot.dylib.so
- Dependencies changed `system_ext/lib64/libhyper_os_ui_private.dylib.so`: +libhyper_os_media_private.dylib.so,libnix.dylib.so; -libhyper_os_network_private.dylib.so
- Dependencies changed `system_ext/lib64/libhypermedia.so`: -libmedia_jni.so
- Dependencies changed `system_ext/lib64/libmisurfaceflinger.so`: +android.hardware.thermal-V2-ndk.so
- Dependencies changed `system_ext/xbin/miuibooster`: -libprotobuf-cpp-full.so

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 4 | 24 | 200 | 0 |
| `odm` | 0 | 0 | 21 | 1160 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 6 | 173 | 1664 | 99 |
| `system` | 5 | 0 | 770 | 3450 | 595 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 10 | 3 | 567 | 2319 | 359 |
| `vendor` | 0 | 0 | 22 | 6034 | 0 |
| `vendor_dlkm` | 0 | 0 | 8 | 245 | 0 |
