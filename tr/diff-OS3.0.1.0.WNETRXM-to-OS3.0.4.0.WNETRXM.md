# Firmware Diff: `OS3.0.1.0.WNETRXM` -> `OS3.0.4.0.WNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| Build Date | 2026-01-08 | 2026-03-21 |
| HyperOS | 3.0 | 3.0 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-01-01 | 2026-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=True, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 9 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~75 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +36 / -6 / ~460 (15976 unchanged, 310 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Jan  8 17:49:09 CST 2026
-ro.bootimage.build.date.utc=1767865749
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.1.0.WNETRXM:user/release-keys
+ro.bootimage.build.date=Sat Mar 21 00:11:33 CST 2026
+ro.bootimage.build.date.utc=1774023093
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETRXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.1.0.WNETRXM
+ro.bootimage.build.version.incremental=OS3.0.4.0.WNETRXM
 ro.bootimage.build.version.release=16
 ro.bootimage.build.version.release_or_codename=16
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: changed (390.8 KiB -> 390.8 KiB; +0 / -0 nodes, 1 property delta; subsystems: general)

<details>
<summary>DTS unified diff for vendor_boot_dtb_0</summary>

```diff
--- a/vendor_boot_dtb_0.dts
+++ b/vendor_boot_dtb_0.dts
@@ -13304,5 +13304,5 @@
 			throughput-normal-max = "%1|";
 			throughput-op-rate-thresh = <0x78>;
-			throughput-table = <0x34363248 0x03 0x572 0x572 0xee6b280 0x34 0x34363248 0x04 0x3e4 0x3e4 0xee6b280 0x4d 0x34363248 0x05 0x37b 0x37b 0xee6b280 0x56 0x34363248 0x0c 0x1dd 0x1dd 0xee6b280 0xa1 0x34363248 0x10 0x19e 0x19e 0x1b4c8680 0x99 0x34363248 0x11 0x1d8 0x1d8 0x25317c00 0x12c 0x34363248 0x12 0x118f 0x118f 0xee6b280 0x34 0x34363248 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x34363248 0x14 0x749 0x749 0xee6b280 0x56 0x43564548 0x01 0x572 0x118f 0xee6b280 0x64 0x43564548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x43564548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x43564548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x43564548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x43564548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x43564548 0x0c 0x118f 0x118f 0xee6b280 0x34 0x43564548 0x0d 0x7ce 0x7ce 0xee6b280 0x4d 0x43564548 0x0e 0x749 0x749 0xee6b280 0x56 0x35363248 0x01 0x572 0x118f 0xee6b280 0x64 0x35363248 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x35363248 0x04 0x37b 0x3e4 0xee6b280 0x89 0x35363248 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x35363248 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x35363248 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x35363248 0x0c 0x118f 0x118f 0xee6b280 0x34 0x35363248 0x0d 0x7ce 0x7ce 0xee6b280 0x4d 0x35363248 0x0e 0x749 0x749 0xee6b280 0x56 0x46494548 0x01 0x572 0x118f 0xee6b280 0x64 0x46494548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x46494548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x46494548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x46494548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x46494548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x46494548 0x0c 0x118f 0x118f 0xee6b280 0x34 0x46494548 0x0d 0x7ce 0x7ce 0xee6b280 0x4d 0x46494548 0x0e 0x749 0x749 0xee6b280 0x56>;
+			throughput-table = <0x34363248 0x03 0x572 0x572 0xee6b280 0x34 0x34363248 0x04 0x3e4 0x3e4 0xee6b280 0x4d 0x34363248 0x05 0x37b 0x37b 0xee6b280 0x56 0x34363248 0x0c 0x1dd 0x1dd 0xee6b280 0xa1 0x34363248 0x10 0x19e 0x19e 0x1b4c8680 0x99 0x34363248 0x11 0x1d8 0x1d8 0x25317c00 0x12c 0x34363248 0x12 0x118f 0x118f 0xee6b280 0x34 0x34363248 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x34363248 0x14 0x749 0x749 0xee6b280 0x56 0x43564548 0x01 0x572 0x118f 0xee6b280 0x64 0x43564548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x43564548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x43564548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x43564548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x43564548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x43564548 0x12 0x118f 0x118f 0xee6b280 0x34 0x43564548 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x43564548 0x14 0x749 0x749 0xee6b280 0x56 0x35363248 0x01 0x572 0x118f 0xee6b280 0x64 0x35363248 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x35363248 0x04 0x37b 0x3e4 0xee6b280 0x89 0x35363248 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x35363248 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x35363248 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x35363248 0x12 0x118f 0x118f 0xee6b280 0x34 0x35363248 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x35363248 0x14 0x749 0x749 0xee6b280 0x56 0x46494548 0x01 0x572 0x118f 0xee6b280 0x64 0x46494548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x46494548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x46494548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x46494548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x46494548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x46494548 0x12 0x118f 0x118f 0xee6b280 0x34 0x46494548 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x46494548 0x14 0x749 0x749 0xee6b280 0x56>;
 			venc-mmdvfs-in-adaptive = <0x01>;
 			venc-mmdvfs-in-vcp = <0x00>;
```

</details>

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `2c7fcc284843` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `21d6e5639d9c` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `3565ddda021a` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `6a2ece611bda` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `d46cdc150534` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `330863a9bf67` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `a5ae45380f8e` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `76804ffc60d3` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `ee699522794d` | - |
| `images/crclist.txt` | changed | 579 B | 580 B | +1 B | `4f7b4890b3fd` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `ee57801ed156` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `edecbf27e935` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c6f127156010` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `c6c61535f15f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `022d15e081dc` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `26478d745f8c` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `d7d535bc16c4` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `198488d6b0cc` | `84c6ff760_202601080949` -> `84c6ff760_202603201610` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `29db09e041ea` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `4468297c274b` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `fc58f61aa600` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -1.2 KiB | `1ac3c9e86aff` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `611dc9d55a9d` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7330c2f244e1` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `8a90e2420bf4` | `20260108-094959` -> `20260320-161027` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `dcc5c0b1fbee` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `1da570cb9bd1` | - |
| `images/sparsecrclist.txt` | changed | 847 B | 846 B | -1 B | `cf60c3446a64` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `618a9aed5e7f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `08dfa080fce6` | - |
| `images/super.img` | changed | 8.12 GiB | 8.12 GiB | -6.11 MiB | `38aa9a9695c4` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `8ae7cc0c2788` | - |
| `images/userdata.img` | changed | 918.52 MiB | 918.52 MiB | 0 B | `cac5a7adf645` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `ef31d32652a6` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `5d0b19f0ea6c` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e6822c18ac52` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `345e79e5cc53` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `3dde5b51ccf9` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `f40fde7fe76d` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x8569e9e5
-init_boot_a 0x90ed9513
-mcupm_a 0x22f6c1d3
-mcf_ota_a 0xba39cc3
-gz_a 0x1031a06c
-spmfw_a 0x4c435578
-mvpu_algo_a 0x6a5f07e5
-pi_img_a 0x19d67978
-connsys_bt_a 0x6d564ea2
-connsys_gnss_a 0xdb3eb813
-vbmeta_vendor_a 0x408641b1
-connsys_wifi_a 0x881dea4c
-preloader2 0x17794055
-dtbo_a 0x44ea3197
-gpueb_a 0x9e9040b4
-vbmeta_a 0x614133a8
-scp_a 0x2893d6f8
-boot_a 0x397e0040
-preloader1 0x17794055
-lk_a 0xc120ab3f
-ccu_a 0x694ab182
-vcp_a 0x81e9c1af
-apusys_a 0x74bddbd4
-dpm_a 0x3ec7977
-sspm_a 0xfb657672
-tee_a 0x241fbca9
-vbmeta_system_a 0x443191cd
-logo_a 0xd46b005d
+vendor_boot_a 0x9104c042
+init_boot_a 0xe64d356e
+mcupm_a 0xc684770d
+mcf_ota_a 0x1f621573
+gz_a 0x10d426ce
+spmfw_a 0x7a0c815
+mvpu_algo_a 0x4c1b02ea
+pi_img_a 0x9e98cb1f
+connsys_bt_a 0xca6df25c
+connsys_gnss_a 0xc75391fc
+vbmeta_vendor_a 0xe7361d6d
+connsys_wifi_a 0x264ea289
+preloader2 0x3dc08f82
+dtbo_a 0x2551bf84
+gpueb_a 0xc921b515
+vbmeta_a 0xe6fa8bad
+scp_a 0x4b59f3c6
+boot_a 0x224faf24
+preloader1 0x3dc08f82
+lk_a 0xd0215ae0
+ccu_a 0xbec8e34c
+vcp_a 0xfe745c92
+apusys_a 0x6c987744
+dpm_a 0xd973c0c0
+sspm_a 0x9e55b99b
+tee_a 0xa41c32f6
+vbmeta_system_a 0x8214deb5
+logo_a 0x561aeb40
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x2aee7d31 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0x1abefda6 0x85a44625 0x7601c1ba 0xa4d485e5 0xe7b1f0e9 0xa9a78539 0x6a001bfd 0xfee93a1b 0xf82aadb8 0x6dd26028 0x4f106c66 0xd9a5a577 0x4ca3f75a 0x18ed4e61 0x5f8fe4aa 0xf6aa6e62 0xa4baa723 0xf8240e8f 0x18002139 0x15908179 0x8dc041fb 0x3ab55210 0x99b2ed79 0x33dadcc9 0xcdf83a6d 0x5e82c3c8 0x3c4fa065 0x334f7136 0x54eb76ea 0x48c20bfb 0x5eb8244c 0x91320837 0x6eec4abf 0x4ce96885 0x1df13b60 0xdebc9298 0x5488378d 0x703f87be 0xf72f92e8 0xa2570f16 0x5885d31c 0xc1c267d8 0xb69ef521 0x16676f71 0x85df7147 0x37fa54c1 0x2bf8898 0x81f6add 0x75350c86 0x65f95e3e 0x5e9a50ea 0x2d8accd8 0xcc871c7b 0xffcea4ab 0xf5622583 0xd8d8a88f 0xe3f49b90 0x5b6c21c1 0x3776cc6e 0x7bdc383c
-userdata 8 0x3191354f 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
+super 66 0xc10e2a0b 0x10ad5a47 0x1a17e858 0xa2720832 0xefa94e06 0xa981c9e6 0x4caf7c8d 0xb9b5f7b9 0x6ab06726 0xfe4d8415 0xa29ae234 0xd0d006dd 0xd348fb39 0xdbc0a3c9 0x9c2d3d28 0xca5b7e9b 0x2b958c5a 0xc7d5a89b 0xd078c4a 0xa0f0412f 0x99e4c823 0xf45a4fd1 0x324e6d25 0x8f7f5a5f 0x81af6589 0xa71b8ec7 0xea44418 0x173a2863 0xdeedf37a 0xb3c57c7a 0xd010d403 0xedb9fae1 0x78bc55ac 0xd4519822 0xcc3f706a 0xc93ff6a1 0xa12a92c3 0x64d1dc37 0x4c36db7e 0xc2d677c2 0xcf38d3b4 0x354da5a9 0x6d4a823a 0x8a34f721 0xd6933c94 0x74fbd7b9 0xaed1596 0xc50cf587 0x614d044c 0xa5b344c1 0x3d58070f 0xcd1b49b0 0x46f22121 0xb817360f 0xd4e93135 0x317a6bba 0x5a904ecf 0xefb64614 0x7ddf30fb 0x9fec2fd4 0xa38224f0 0x99a344b9 0x60bc25e4 0x80aadce0 0x51fc7448 0xb93c2ba0
+userdata 8 0x4775ab3c 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 820.16 MiB | 842.50 MiB | +22.34 MiB | 204 -> 228 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.46 MiB | +4.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.17 GiB | 3.15 GiB | -28.56 MiB | 1838 -> 1844 |
| `system` | `main_a` | resized | 832.29 MiB | 832.29 MiB | +4.0 KiB | 4137 -> 4137 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.83 MiB | 880.84 MiB | +8.0 KiB | 2698 -> 2698 |
| `vendor` | `main_a` | unchanged | 1.60 GiB | 1.60 GiB | 0 B | 6055 -> 6055 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | added | - | `3` |
| `mi_ext` | `ro.ai.os.version.name` | added | - | `OS3.0` |
| `mi_ext` | `ro.ai.transparent.sandbox.enabled` | added | - | `true` |
| `mi_ext` | `ro.chg.lcd_backlight` | added | - | `true` |
| `mi_ext` | `ro.chg.usleep` | added | - | `5500` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `mi_ext` | `ro.video.micodecconfig.device` | added | - | `m23p_gl` |
| `system` | `ro.build.version.security_patch` | changed | `2026-01-01` | `2026-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-01-01` | `2026-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Jan  8 09:45:11 UTC 2026` | `Fri Mar 20 16:05:39 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1767865511` | `1774022739` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Jan  8 09:45:11 UTC 2026` | `Fri Mar 20 16:05:39 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1767865511` | `1774022739` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `product` | `ro.product.build.date` | `Thu Jan  8 17:49:26 CST 2026` | `Sat Mar 21 00:11:53 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1767865766` | `1774023113` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `system` | `ro.build.date` | `Thu Jan  8 17:49:09 CST 2026` | `Sat Mar 21 00:11:33 CST 2026` |
| `system` | `ro.build.date.utc` | `1767865749` | `1774023093` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.1.0.WNETRXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.4.0.WNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-419350-m3dz1-445q4-tlwdh` | `pangu-build-component-system-609587-gmjmq-df6w4-ztshx` |
| `system` | `ro.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `system` | `ro.system.build.date` | `Thu Jan  8 17:49:09 CST 2026` | `Sat Mar 21 00:11:33 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1767865749` | `1774023093` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Jan  8 09:45:11 UTC 2026` | `Fri Mar 20 16:05:39 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1767865511` | `1774022739` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Jan  8 17:49:09 CST 2026` | `Sat Mar 21 00:11:33 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1767865749` | `1774023093` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Jan  8 09:45:11 UTC 2026` | `Fri Mar 20 16:05:39 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1767865511` | `1774022739` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Jan  8 09:45:11 UTC 2026` | `Fri Mar 20 16:05:39 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1767865511` | `1774022739` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.1.0.WNETRXM` | `OS3.0.4.0.WNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.1.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24445 -> 24445 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~76)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.aiservice` | added | `3.11.2_0b06116_260228_exp` | +9.05 MiB |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.mms` | updated | `17.0.1.16-gl` -> `17.0.1.46-gl` | +301.0 KiB |
| apk | `com.android.soundrecorder` | updated | `7.7.5.3` -> `7.8.3` | +506.3 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `7.1.5R` -> `7.2.2R` | -4.73 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20250716_01_RC06.phone_dynamic` -> `messages.android_20250907_01_RC00.phone_dynamic` | +2.87 MiB |
| apk | `com.mi.appfinder` | updated | `1.5.8` -> `1.5.9` | -60.8 KiB |
| apk | `com.mi.global.shop` | updated | `4.24.1` -> `4.29.0` | -3.23 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.6-gn` -> `14.47.1.2-gn` | -3.20 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.45` -> `13.33.47` | +4.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.4.0` -> `16.2.7.0` | +12.0 KiB |
| apk | `com.miui.euicc` | updated | `4.0.5.1` -> `4.0.7.1` | +4.0 KiB |
| apk | `com.miui.huanji` | updated | `4.5.4.6` -> `4.5.5.5` | -2.62 MiB |
| apk | `com.miui.videoplayer` | updated | `2025060105(MiVideo-GROM)` -> `2025060106(MiVideo-GROM)` | +172.0 KiB |
| apk | `com.miui.yellowpage` | updated | `23.0.251030` -> `23.0.260309` | +324.2 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.0.10` -> `G-17.1.4` | +244.0 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.22` -> `3.6.7.23` | +88.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.77` -> `2.4.90` | +3.4 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.47.03` -> `3.47.09` | +1.20 MiB |
| apk | `com.xiaomi.mipicks` | updated | `39.8.5.0` -> `602-11.2.3.1` | +1.10 MiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.21` -> `13.2204.25` | -1.47 MiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.838` -> `9.10.842` | -2.91 MiB |
| apk | `com.android.camera` | updated | `6.2.000800.1` -> `6.4.000320.1` | +6.29 MiB |
| apk | `com.android.deskclock` | updated | `17.30.0` -> `17.45.0` | +160.0 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | +376 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.10.21.101` -> `25.10.21.103` | +104.3 KiB |
| apk | `com.android.thememanager` | updated | `3.0.2.25-global` -> `3.0.4.32-global` | +315.4 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250022` -> `V1-250221` | -310.6 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.61` -> `3.1.0.69` | +93.5 KiB |
| apk | `com.milink.service` | updated | `17.1.1.2.2511131848-global` -> `17.1.3.1.2602042107-global` | +3.46 MiB |
| apk | `com.miui.accessibility` | updated | `V0.6.7.GL` -> `V0.7.5.GL` | +40.0 KiB |
| apk | `com.miui.aod` | updated | `DEV-2314.0.0.1-11251855` -> `DEV-2327.0.0.1-03022115` | +496.7 KiB |
| apk | `com.miui.backup` | updated | `7.0.0.8-OS3` -> `7.0.0.9-OS3` | +780.0 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.2.3` -> `17.0.7.3` | +414.1 KiB |
| apk | `com.miui.calculator` | updated | `16.1.2` -> `16.2.2` | +136.6 KiB |
| apk | `com.miui.cit` | updated | `1.5.4` -> `1.6.2` | +16.1 KiB |
| apk | `com.miui.cleaner` | updated | `1017.1.251107.release` -> `1025.1.260302.release` | -6.60 MiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.42.1` -> `1.12.1.6.42.6` | +90.4 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.6.83` -> `1.12.0.6.90` | +1.37 MiB |
| apk | `com.miui.extraphoto` | updated | `2.1.0.1.0-global` -> `2.1.4.3.0-global` | +9.79 MiB |
| apk | `com.miui.gallery` | updated | `4.3.0.45-global` -> `4.3.1.6-global` | +490.8 KiB |
| apk | `com.miui.guardprovider` | updated | `2.1.1-20250604.1` -> `2.5.5-20251030.1` | +2.79 MiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.02.1877-12031011` -> `RELEASE-6.01.05.2258-03201802` | +368.8 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2103251106(MediaViewer-Global-ROM)` -> `v2103260204(MediaViewer-Global-ROM)` | +264.7 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.35` -> `1.12.0.1.40` | 0 B |
| apk | `com.miui.mishare.connectivity` | updated | `4.0.3.global` -> `4.11.2.global` | +641.8 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20251117` -> `15-3.2-3-20260312` | +220.7 KiB |
| apk | `com.miui.miwallpaper` | updated | `5.3.4-ALPHA-12021949` -> `5.4.5-ALPHA-02251931` | +50.9 KiB |
| apk | `com.miui.msa.global` | updated | `2025.11.12.00-release` -> `2026.02.26.00-release` | +286.3 KiB |
| apk | `com.miui.notes` | updated | `2.3.2.7` -> `2.3.5.1` | +496.2 KiB |
| apk | `com.miui.notification` | updated | `1.1.8.62` -> `2.1.0.35.0` | +12.0 KiB |
| apk | `com.miui.phrase` | updated | `4.7.0` -> `4.7.4` | +20.0 KiB |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.3.0` -> `4.15.2.10.0` | +16.1 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.3.49-11252158` -> `RELEASE-1.6.2.11-02251424` | +1.46 MiB |
| apk | `com.miui.securityadd` | updated | `9.12.03-250829.1.1` -> `9.12.04-260121.1.1` | +40.0 KiB |
| apk | `com.miui.securitycenter` | updated | `12.0.6-251121.1.1` -> `12.4.1-260309.1.1` | +3.20 MiB |
| apk | `com.miui.securitycore` | updated | `3.1.9-3-251112` -> `3.2.9-3-260224` | -444.1 KiB |
| apk | `com.miui.touchassistant` | updated | `16.0.1.2.0` -> `16.0.1.8.0` | +56.4 KiB |
| apk | `com.miui.weather2` | updated | `G-17.0.3.13` -> `G-17.0.3.19` | +76.0 KiB |
| apk | `com.xiaomi.account` | updated | `R-25.10.23.00` -> `R-25.10.23.03` | -2.4 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.8.1.60` -> `5.10.1.60` | +347.1 KiB |
| apk | `com.xiaomi.aicr` | updated | `3.0.8` -> `3.16.6` | -70.32 MiB |
| apk | `com.xiaomi.discover` | updated | `25.07.21.846` -> `25.3.2.863` | +8.35 MiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `5.0.456.10` -> `5.1.143.10` | +639.7 KiB |
| apk | `com.xiaomi.mirror` | updated | `17.00.71-25.11.18.global` -> `17.00.72-25.12.04.global` | +4.0 KiB |
| apk | `com.xiaomi.misettings` | updated | `15.03.1103.10-phone` -> `16.3.260227.00` | +3.59 MiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.08.01-R` -> `26.01.20-R` | +3.28 MiB |
| apk | `miui.systemui.plugin` | updated | `17.0.3.2.7` -> `17.0.3.80.0` | +196.2 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.providers.partnerbookmarks` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `20250121.0` -> `20250121.0` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.system` | updated | `1.15.0.0` -> `1.15.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 25 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 24 | 0 | 27 | 177 | 0 |
| `odm` | 0 | 0 | 24 | 1157 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 12 | 6 | 100 | 1732 | 57 |
| `system` | 0 | 0 | 212 | 3925 | 204 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 61 | 2637 | 49 |
| `vendor` | 0 | 0 | 28 | 6027 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
