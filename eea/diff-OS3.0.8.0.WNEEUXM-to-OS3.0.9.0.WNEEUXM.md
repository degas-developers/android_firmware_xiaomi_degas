# Firmware Diff: `OS3.0.8.0.WNEEUXM` -> `OS3.0.9.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| Build Date | 2026-01-27 | 2026-02-04 |
| HyperOS | 3.0 | 3.0 |
| Android | 16.0 | 16.0 |
| Security Patch | 2025-12-01 | 2026-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 3 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=True, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~8 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~340 (16256 unchanged, 262 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
@@ -8,11 +8,11 @@
 ro.product.bootimage.model=missi
 ro.product.bootimage.name=missi
-ro.bootimage.build.date=Tue Jan 27 14:36:45 CST 2026
-ro.bootimage.build.date.utc=1769495805
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Wed Feb  4 12:21:24 CST 2026
+ro.bootimage.build.date.utc=1770178884
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.9.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.8.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.9.0.WNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `06f55318c033` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `de6a2887b7ac` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `f756b62b498a` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `17cdbe49ef67` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `c247f5a608c9` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `335a02c92ba0` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `7c7ca64fc251` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `fb16dc4193c0` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `63c7efdfbf2e` | - |
| `images/crclist.txt` | changed | 579 B | 578 B | -1 B | `89cb86906f90` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `8dea7d73cfc0` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `a792e0d559d4` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `0ad8e66b61a9` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `762d4e37ccb1` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `4f49eb4c9a6a` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `87646b7a51fa` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `deac55b06f51` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `6d43c7e98023` | `84c6ff760_202601270638` -> `84c6ff760_202602040423` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d68d5564b7b9` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `5cf944c4fceb` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `b3966ac3facd` | - |
| `images/modem.img` | changed | 87.31 MiB | 87.30 MiB | -11.3 KiB | `5109e0ff16ce` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `cc5a6c1d92be` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `48acd8bf53c4` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `ee722cc821f5` | `20260127-063815` -> `20260204-042316` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `115312440c0d` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `1230c0c8803a` | - |
| `images/sparsecrclist.txt` | changed | 853 B | 852 B | -1 B | `05cdefcfe1e7` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `7c30bc2f3409` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `5457be2e0ddc` | - |
| `images/super.img` | changed | 8.25 GiB | 8.25 GiB | 0 B | `3550273f9e69` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `504479c0203a` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `9c404c068de4` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `e9c38163180b` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `4b32d945ef6c` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `b5bda6ae411c` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `0893cd009b33` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `075de67908f8` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `a4c64ab783d9` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x645842e9
-init_boot_a 0xafb90851
-mcupm_a 0x1cbc7a75
-mcf_ota_a 0x631f0788
-gz_a 0x495adef9
-spmfw_a 0xef131a5e
-mvpu_algo_a 0xf87283d4
-pi_img_a 0x5186cbdd
-connsys_bt_a 0x8aa1a77e
-connsys_gnss_a 0xfa400d97
-vbmeta_vendor_a 0xe4351343
-connsys_wifi_a 0xe46a4be
-preloader2 0x641bb7a0
-dtbo_a 0xcb6cc178
-gpueb_a 0xcef7e6c2
-vbmeta_a 0x89f870a9
-scp_a 0x6a766a6c
-boot_a 0xeceea82a
-preloader1 0x641bb7a0
-lk_a 0x80956e1c
-ccu_a 0x991c072d
-vcp_a 0xe7e2ac6e
-apusys_a 0x9995744d
-dpm_a 0x382a200a
-sspm_a 0x39b3159e
-tee_a 0x13ff9a20
-vbmeta_system_a 0xef9c67b0
-logo_a 0xf317b90
+vendor_boot_a 0x8560d7c1
+init_boot_a 0x8d3d4150
+mcupm_a 0xf9190104
+mcf_ota_a 0x6c594c9f
+gz_a 0x5315f329
+spmfw_a 0x3d515e00
+mvpu_algo_a 0x24250be3
+pi_img_a 0xc1fb1620
+connsys_bt_a 0x66219bb1
+connsys_gnss_a 0x6306aedb
+vbmeta_vendor_a 0xcffa33c3
+connsys_wifi_a 0x72c4bf24
+preloader2 0x35ff3983
+dtbo_a 0x14e67fe
+gpueb_a 0x4c2ca532
+vbmeta_a 0x2ec57554
+scp_a 0x1e69575d
+boot_a 0x7cf6e4c
+preloader1 0x35ff3983
+lk_a 0x898c0504
+ccu_a 0xb5e38e6e
+vcp_a 0x8fad5fd5
+apusys_a 0xaee94d2a
+dpm_a 0xa12e20bf
+sspm_a 0x13b948b1
+tee_a 0x482c3d0
+vbmeta_system_a 0x75fce8d3
+logo_a 0x238b1ff8
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x3f75b2e0 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0xf5cf7e0f 0x53fbdffa 0xb2ab5d16 0xe583d862 0x29564f5f 0xcf27e938 0xa46a71dd 0x5aa9c807 0x65a388d5 0x7c48b395 0x296e9dde 0x74bfa3d8 0x1b3d1528 0xa072fca7 0xcf0a80c1 0x2d29eaad 0x97f25f0a 0x3675af5 0x99eca30c 0x10eeb873 0xf1251c82 0xa92cc4 0xc0c736f6 0x23c802e 0x9cc54dc8 0x3d14fceb 0xdff978ae 0xc6eea6dc 0x253b1067 0x14f95543 0xbebc6af7 0xaee11ba7 0x58f7f499 0x89e0a92d 0x9c15204f 0xe1b94ae0 0xf7cbeb6f 0x340ef18d 0xccc5531f 0x15b1c7c8 0x28521fc6 0xe2c23c2 0x5c9c7c21 0x23ef4b64 0x2f811cf5 0xbe1a0457 0x804094e2 0x503480dd 0x1d18daa1 0x4e7d236c 0xf9e15c5a 0xaa2e6f79 0x4b414f66 0x7337d75c 0x48387c5f 0xf9309388 0xb4b94f22 0x4c0b6b3f 0x9f21384 0xbc886c5c 0x198825c2
-userdata 8 0x8107c9a 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 67 0x99413473 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0x8b80af1e 0xb1c9c3e2 0xb2ab5d16 0xe583d862 0x29564f5f 0xcf27e938 0xa46a71dd 0x5aa9c807 0x65a388d5 0x7c48b395 0x296e9dde 0x74bfa3d8 0xa341f57b 0x576580d4 0xc474f68c 0x2d29eaad 0x97f25f0a 0x3675af5 0x99eca30c 0x10eeb873 0xf1251c82 0xa92cc4 0xc0c736f6 0x23c802e 0x9cc54dc8 0x3d14fceb 0x1ecd20c3 0x959784fa 0x253b1067 0xb348c835 0x9a248f8f 0x69d24d1b 0x50e6ef67 0xfd8a8c2 0x2b34f9df 0x2e1238b1 0x21786a50 0x33a1798 0xcfbb40d6 0x3a6bb4da 0xf4d6a687 0xa39b1070 0x8983d5b2 0x1984ba73 0xf8f919b0 0x75539c98 0x39b02072 0xf5eb333b 0x3a6ad956 0x4e7d236c 0xee79024 0xcb6c3082 0xfa377f0b 0xe7e5c46b 0x48387c5f 0xf9309388 0xb4b94f22 0x4c0b6b3f 0x9f21384 0xbc886c5c 0xf1aea3fc
+userdata 8 0x41570ec4 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 847.80 MiB | 847.80 MiB | 0 B | 350 -> 350 |
| `odm` | `main_a` | unchanged | 895.46 MiB | 895.46 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.27 GiB | 3.27 GiB | 0 B | 1846 -> 1846 |
| `system` | `main_a` | resized | 832.29 MiB | 832.29 MiB | +4.0 KiB | 4137 -> 4137 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.84 MiB | 880.83 MiB | -8.0 KiB | 2698 -> 2698 |
| `vendor` | `main_a` | unchanged | 1.60 GiB | 1.60 GiB | 0 B | 6055 -> 6055 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS3.0.6.0.WNEEUXM` | `OS3.0.8.0.WNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `18` | `19` |
| `system` | `ro.build.version.security_patch` | changed | `2025-12-01` | `2026-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-12-01` | `2026-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Jan 27 06:32:05 UTC 2026` | `Wed Feb  4 04:17:18 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1769495525` | `1770178638` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Jan 27 06:32:05 UTC 2026` | `Wed Feb  4 04:17:18 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1769495525` | `1770178638` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Tue Jan 27 14:37:02 CST 2026` | `Wed Feb  4 12:21:38 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1769495822` | `1770178898` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `system` | `ro.build.date` | `Tue Jan 27 14:36:45 CST 2026` | `Wed Feb  4 12:21:24 CST 2026` |
| `system` | `ro.build.date.utc` | `1769495805` | `1770178884` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.8.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.9.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-581523-b36gf-ldcnf-5qm32` | `pangu-build-component-system-454260-cccrb-c61b6-clm5g` |
| `system` | `ro.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Tue Jan 27 14:36:45 CST 2026` | `Wed Feb  4 12:21:24 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1769495805` | `1770178884` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Jan 27 06:32:05 UTC 2026` | `Wed Feb  4 04:17:18 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1769495525` | `1770178638` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Jan 27 14:36:45 CST 2026` | `Wed Feb  4 12:21:24 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1769495805` | `1770178884` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Jan 27 06:32:05 UTC 2026` | `Wed Feb  4 04:17:18 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1769495525` | `1770178638` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Jan 27 06:32:05 UTC 2026` | `Wed Feb  4 04:17:18 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1769495525` | `1770178638` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.8.0.WNEEUXM` | `OS3.0.9.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.8.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.9.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24445 -> 24445 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~9)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | -4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.system` | updated | `1.15.0.0` -> `1.15.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 4 symbol ABI changed, 20 rebuilt)</summary>

- Symbols changed `system_ext/lib/libaudiopolicymanagerimpl.so`: -exports (3): `_ZNKSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE4findIS6_EENS_21__hash_const_iteratorIPNS_11__hash_nodeIS6_PvEEEERKT_`, `_ZNSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE25__emplace_unique_key_argsIS6_JRKS6_EEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS6_PvEEEEbEERKT_DpOT0_`; +exports (6): `_ZN7android22AudioPolicyManagerImpl22isGameAccelerationNeedERNS_8String16Eb`, `_ZN7android23lowPowerGameAndCtsTableE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJOS7_EEENSN_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE25__emplace_unique_key_argsIS7_JRKNS_4pairIKS7_iEEEEENSK_INS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE4findIS7_EENS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEERKT_`
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (2): `_ZTVN7android17compositionengine4impl7planner16OutputLayerStateIbLNS2_15LayerStateFieldE4194304EEE`, `_ZTVNSt3__110__function6__funcIN7android17compositionengine4impl7planner10LayerState16mIsBlursDisabledMUlT_E_ENS_9allocatorIS9_EEFbPKNS3_11OutputLayerEEEE`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (2): `_ZTVN7android17compositionengine4impl7planner16OutputLayerStateIbLNS2_15LayerStateFieldE4194304EEE`, `_ZTVNSt3__110__function6__funcIN7android17compositionengine4impl7planner10LayerState16mIsBlursDisabledMUlT_E_ENS_9allocatorIS9_EEFbPKNS3_11OutputLayerEEEE`
- Symbols changed `system_ext/lib64/libaudiopolicymanagerimpl.so`: +exports (2): `_ZN7android22AudioPolicyManagerImpl22isGameAccelerationNeedERNS_8String16Eb`, `_ZN7android23lowPowerGameAndCtsTableE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 349 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 3 | 1843 | 1 |
| `system` | 0 | 0 | 221 | 3916 | 212 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 65 | 2633 | 49 |
| `vendor` | 0 | 0 | 26 | 6029 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
