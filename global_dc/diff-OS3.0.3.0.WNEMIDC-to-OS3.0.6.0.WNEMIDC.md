# Firmware Diff: `OS3.0.3.0.WNEMIDC` -> `OS3.0.6.0.WNEMIDC`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global DC (`global_dc`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| Build Date | 2026-01-07 | 2026-03-21 |
| HyperOS | 3.0 | 3.0 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-01-01 | 2026-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=True, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 10 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~75 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +36 / -6 / ~459 (16041 unchanged, 310 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Wed Jan  7 20:16:41 CST 2026
-ro.bootimage.build.date.utc=1767788201
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIDC:user/release-keys
+ro.bootimage.build.date=Fri Mar 20 23:43:26 CST 2026
+ro.bootimage.build.date.utc=1774021406
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.3.0.WNEMIDC
+ro.bootimage.build.version.incremental=OS3.0.6.0.WNEMIDC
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `ae3c2b352486` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `21d6e5639d9c` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `3565ddda021a` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1d277bc13668` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `e22de2ae1ce9` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `330863a9bf67` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `a5ae45380f8e` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `76804ffc60d3` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `b6bc71ed27a3` | - |
| `images/crclist.txt` | changed | 580 B | 580 B | 0 B | `3318162c5685` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `45495451863b` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `edecbf27e935` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `0b0e4311421c` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `c6c61535f15f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `022d15e081dc` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `26478d745f8c` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `4995c1fbb9e2` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `71974c27efe7` | `84c6ff760_202601071216` -> `84c6ff760_202603201541` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `29db09e041ea` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `2bb2be9f7625` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `fc58f61aa600` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +496 B | `ae8744166cc6` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `84822894d8a4` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7330c2f244e1` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `11236a0e00ba` | `20260107-121632` -> `20260320-154109` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `59469193ad52` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `fd0e429bb6e7` | - |
| `images/sparsecrclist.txt` | changed | 760 B | 757 B | -3 B | `c0af82665c25` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `618a9aed5e7f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `08dfa080fce6` | - |
| `images/super.img` | changed | 8.10 GiB | 8.10 GiB | -1.55 MiB | `1b38825e27a8` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `9e02cd541bbf` | - |
| `images/userdata.img` | changed | 5.83 MiB | 5.83 MiB | 0 B | `680008de51a6` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `1d815fc11115` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8e67b530333c` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `6a327a7fff79` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `345e79e5cc53` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `77e0a498b9cf` | - |
| `misc.txt` | changed | 161 B | 161 B | 0 B | `31bcad5e1352` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xdf57950b
-init_boot_a 0xa4f15eaf
-mcupm_a 0x516f6464
-mcf_ota_a 0x40f84d94
-gz_a 0x371c3925
-spmfw_a 0x3d1de3da
-mvpu_algo_a 0xc300c883
-pi_img_a 0xfcc49fbd
-connsys_bt_a 0xac4a9491
-connsys_gnss_a 0x429728a1
-vbmeta_vendor_a 0x99f9773d
-connsys_wifi_a 0xc0712553
-preloader2 0xc6e24cba
-dtbo_a 0x61aea0c
-gpueb_a 0x5803772e
-vbmeta_a 0x71270b58
-scp_a 0xa4409888
-boot_a 0xf9ee809a
-preloader1 0xc6e24cba
-lk_a 0x471d1337
-ccu_a 0x9c3c826a
-vcp_a 0x3075f081
-apusys_a 0x8d682484
-dpm_a 0x6a0c4e0c
-sspm_a 0xd4a7da4a
-tee_a 0xa1d2e0fa
-vbmeta_system_a 0xa5762b98
-logo_a 0x45a9d7b7
+vendor_boot_a 0xff739954
+init_boot_a 0x9b858a3e
+mcupm_a 0xc684770d
+mcf_ota_a 0x91bc9807
+gz_a 0x10d426ce
+spmfw_a 0x7a0c815
+mvpu_algo_a 0x987e5f75
+pi_img_a 0x9e98cb1f
+connsys_bt_a 0xca6df25c
+connsys_gnss_a 0xc75391fc
+vbmeta_vendor_a 0xb58dcb59
+connsys_wifi_a 0x264ea289
+preloader2 0x2fca5cfc
+dtbo_a 0xabb6b4e4
+gpueb_a 0xc921b515
+vbmeta_a 0x731735e2
+scp_a 0x14b1de0c
+boot_a 0xd11347b9
+preloader1 0x2fca5cfc
+lk_a 0xd6de2608
+ccu_a 0x3ee056ce
+vcp_a 0xfe745c92
+apusys_a 0x6c987744
+dpm_a 0xd973c0c0
+sspm_a 0x9e55b99b
+tee_a 0x4b8563c3
+vbmeta_system_a 0x14350763
+logo_a 0x561aeb40
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 65 0xf9fd2877 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0xbaadbff9 0xae646ad5 0x7601c1ba 0xa4d485e5 0xe7b1f0e9 0xa9a78539 0x6a001bfd 0xfee93a1b 0xf82aadb8 0x6dd26028 0x3bd01fc2 0xd9a5a577 0x4ca3f75a 0xde8888e8 0x6b12f7fc 0xf6aa6e62 0xa4baa723 0xf8240e8f 0x18002139 0x15908179 0x8dc041fb 0x3ab55210 0x99b2ed79 0x33dadcc9 0xcdf83a6d 0x211e7ac8 0x544a9da7 0x16272031 0x33ec387f 0x48c20bfb 0xaabad613 0x5f9f4608 0xae6b1fbd 0x1f197a14 0xde07345f 0x1e7ba58e 0x66025a69 0x49fcd26a 0x88e4f583 0x7b22bc18 0x1dcbf351 0xf2e76660 0x6b2da3c0 0x2c8fe7f 0x4439174c 0xc439876e 0x142d131b 0x202657f9 0x16acda6e 0xd9569ddc 0x41044581 0x98e657ea 0xbc7193ea 0x870c29c7 0xf67e2526 0xb99c619b 0x4660c4dd 0x27b3182c 0xcc95c97a
-userdata 1 0xf7bf81dc
+super 65 0xde93f6a3 0x10ad5a47 0x1a17e858 0xa2720832 0xefa94e06 0xa981c9e6 0xc12b7d2f 0x7140d0a9 0x6ab06726 0x4ed7fb9 0x84bef36a 0x23442c93 0x16b0e472 0xb4b58ffc 0x806b29d7 0xc79eafaa 0x1d0c1102 0x9e5afb92 0xf785c60 0xaabf05ba 0x1dc1937b 0x5d25512b 0x201aa7a9 0xb19728a9 0xdc77d466 0x962ce348 0xa11e9d6f 0xc1fe43d4 0x2678ed02 0xb7808487 0x58af0b73 0xb5a069e2 0x37fefa6a 0x2755de6e 0x461ff6ef 0x7f535561 0xf859322 0x2b987b0 0x1712ca93 0x955a3107 0x575c65dd 0x288eb4f3 0xace0b568 0xd76ed27d 0x51c01f9b 0xcad01bb1 0xafd73148 0xae4e6b49 0x614d044c 0xa5b344c1 0x3d58070f 0xcd1b49b0 0xbed12779 0x6796714d 0x89f78279 0x99420013 0xa8ac14fe 0x8684d64d 0xb6224e54 0x70958343 0x22dc3b72 0xa46ef6f9 0xfc48bdbb 0x898b5c5e 0xaf632866
+userdata 1 0x564957ed
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 791.99 MiB | 818.95 MiB | +26.96 MiB | 268 -> 292 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.46 MiB | +4.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.17 GiB | 3.15 GiB | -28.61 MiB | 1838 -> 1844 |
| `system` | `main_a` | resized | 832.29 MiB | 832.29 MiB | +4.0 KiB | 4137 -> 4137 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.83 MiB | 880.84 MiB | +4.0 KiB | 2698 -> 2698 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -8.0 KiB | 6055 -> 6055 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | added | - | `3` |
| `mi_ext` | `ro.ai.os.version.name` | added | - | `OS3.0` |
| `mi_ext` | `ro.ai.transparent.sandbox.enabled` | added | - | `true` |
| `mi_ext` | `ro.chg.lcd_backlight` | added | - | `true` |
| `mi_ext` | `ro.chg.usleep` | added | - | `5500` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `14` | `15` |
| `mi_ext` | `ro.video.micodecconfig.device` | added | - | `m23p_gl` |
| `system` | `ro.build.version.security_patch` | changed | `2026-01-01` | `2026-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-01-01` | `2026-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Jan  7 12:11:44 UTC 2026` | `Fri Mar 20 15:36:29 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1767787904` | `1774020989` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Jan  7 12:11:44 UTC 2026` | `Fri Mar 20 15:36:29 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1767787904` | `1774020989` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `product` | `ro.product.build.date` | `Wed Jan  7 20:17:00 CST 2026` | `Fri Mar 20 23:43:51 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1767788220` | `1774021431` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `system` | `ro.build.date` | `Wed Jan  7 20:16:41 CST 2026` | `Fri Mar 20 23:43:26 CST 2026` |
| `system` | `ro.build.date.utc` | `1767788201` | `1774021406` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.3.0.WNEMIDC release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.6.0.WNEMIDC release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-931307-9xmb3-5c6z8-x1b2z` | `pangu-build-component-system-609626-wplct-gp1sl-jp9jk` |
| `system` | `ro.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `system` | `ro.system.build.date` | `Wed Jan  7 20:16:41 CST 2026` | `Fri Mar 20 23:43:26 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1767788201` | `1774021406` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Jan  7 12:11:44 UTC 2026` | `Fri Mar 20 15:36:29 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1767787904` | `1774020989` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Jan  7 20:16:41 CST 2026` | `Fri Mar 20 23:43:26 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1767788201` | `1774021406` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `vendor` | `ro.vendor.build.date` | `Wed Jan  7 12:11:44 UTC 2026` | `Fri Mar 20 15:36:29 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1767787904` | `1774020989` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Jan  7 12:11:44 UTC 2026` | `Fri Mar 20 15:36:29 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1767787904` | `1774020989` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.3.0.WNEMIDC` | `OS3.0.6.0.WNEMIDC` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.3.0.WNEMIDC:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` |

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
| apk | `com.android.contacts` | updated | `17.20.10.23` -> `17.20.10.33` | +224.3 KiB |
| apk | `com.android.soundrecorder` | updated | `7.7.5.3` -> `7.8.3` | +506.3 KiB |
| apk | `com.dti.telefonica` | updated | `22.3.32-716` -> `23.0.20-1192` | +432.5 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `7.1.5R` -> `7.2.2R` | -4.73 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20250716_01_RC06.phone_dynamic` -> `messages.android_20250907_01_RC00.phone_dynamic` | +2.87 MiB |
| apk | `com.mi.appfinder` | updated | `1.5.8` -> `1.5.9` | -60.8 KiB |
| apk | `com.mi.global.shop` | updated | `4.24.1` -> `4.29.0` | -3.23 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.45` -> `13.33.47` | +4.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.4.0` -> `16.2.7.0` | +12.0 KiB |
| apk | `com.miui.cotaservice` | updated | `3.0.0.ms` -> `3.0.0.ms` | 0 B |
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
| apk | `com.android.camera` | updated | `6.2.000800.1` -> `6.4.000290.3` | +6.28 MiB |
| apk | `com.android.deskclock` | updated | `17.30.0` -> `17.45.0` | +160.0 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | +376 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.10.21.101` -> `25.10.21.103` | +104.3 KiB |
| apk | `com.android.thememanager` | updated | `3.0.2.25-global` -> `3.0.4.32-global` | +315.4 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250022` -> `V1-250221` | -310.6 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.61` -> `3.1.0.68` | +40.7 KiB |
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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 23 rebuilt)</summary>

- Symbols changed `system_ext/lib/libaudiopolicymanagerimpl.so`: -exports (3): `_ZNKSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE4findIS6_EENS_21__hash_const_iteratorIPNS_11__hash_nodeIS6_PvEEEERKT_`, `_ZNSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE25__emplace_unique_key_argsIS6_JRKS6_EEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS6_PvEEEEbEERKT_DpOT0_`; +exports (6): `_ZN7android22AudioPolicyManagerImpl22isGameAccelerationNeedERNS_8String16Eb`, `_ZN7android23lowPowerGameAndCtsTableE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJOS7_EEENSN_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE25__emplace_unique_key_argsIS7_JRKNS_4pairIKS7_iEEEEENSK_INS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE4findIS7_EENS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEERKT_`
- Symbols changed `vendor/lib64/libmicamera_adapter.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_`, `atof`; +exports (1): `_ZN7adapter20AdapterDeviceSession14getMemPressureENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`
- Symbols changed `system_ext/lib64/libaudiopolicymanagerimpl.so`: +exports (2): `_ZN7android22AudioPolicyManagerImpl22isGameAccelerationNeedERNS_8String16Eb`, `_ZN7android23lowPowerGameAndCtsTableE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 24 | 0 | 28 | 240 | 0 |
| `odm` | 0 | 0 | 24 | 1157 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 12 | 6 | 100 | 1732 | 57 |
| `system` | 0 | 0 | 212 | 3925 | 204 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 61 | 2637 | 49 |
| `vendor` | 0 | 0 | 29 | 6026 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
