# Firmware Diff: `OS3.0.3.0.WNEMIXM` -> `OS3.0.4.0.WNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| Build Date | 2026-01-07 | 2026-03-11 |
| HyperOS | 3.0 | 3.0 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-01-01 | 2026-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=True, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 10 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~74 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +24 / -6 / ~459 (16017 unchanged, 310 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Wed Jan  7 20:15:33 CST 2026
-ro.bootimage.build.date.utc=1767788133
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIXM:user/release-keys
+ro.bootimage.build.date=Wed Mar 11 20:24:52 CST 2026
+ro.bootimage.build.date.utc=1773231892
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.3.0.WNEMIXM
+ro.bootimage.build.version.incremental=OS3.0.4.0.WNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `1a58a51d7f71` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `e53e8c5c154a` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `9f1e5311b261` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e3d58ee11599` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `d12a70baad87` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `887127cd4807` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `22246ca15baa` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8f586e7589e1` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `c2be438ad365` | - |
| `images/crclist.txt` | changed | 579 B | 577 B | -2 B | `a0e44ab84d3e` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `4075bc15fed4` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `2e9b0c9dc8c3` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `25465cf23cf6` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `6e791cd03183` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `226fe396d3bd` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `f23cef05242d` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f19b8b0d02df` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `09b342ef7f15` | `84c6ff760_202601071211` -> `84c6ff760_202603111230` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `6ece03296e54` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `d5dc1cfddd85` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `e08f347c3f85` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -2.6 KiB | `32c7e67f9b56` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `17c70fb3436f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `415785b012ca` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `2fc9857f0a75` | `20260107-121145` -> `20260311-123021` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `bf8790da402f` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `ec33211a4f56` | - |
| `images/sparsecrclist.txt` | changed | 902 B | 897 B | -5 B | `c74a83979cc0` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `430ed87f5631` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2302bbf57b7f` | - |
| `images/super.img` | changed | 8.16 GiB | 8.14 GiB | -25.47 MiB | `10c86237a892` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `ef41a5e2e60a` | - |
| `images/userdata.img` | changed | 1.60 GiB | 1.60 GiB | 0 B | `fbdc2e1002da` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `b7b95f454bd8` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `98dbe933f174` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `cc6d6365b716` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `2a122ad1e0a0` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `118b2eb25d7d` | - |
| `misc.txt` | changed | 154 B | 154 B | 0 B | `7b5ab5b28455` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xa43a15af
-init_boot_a 0x560cdafb
-mcupm_a 0x516f6464
-mcf_ota_a 0x436ec61
-gz_a 0x2a8353c5
-spmfw_a 0x3d1de3da
-mvpu_algo_a 0x1c1317ee
-pi_img_a 0xfcc49fbd
-connsys_bt_a 0xac4a9491
-connsys_gnss_a 0x429728a1
-vbmeta_vendor_a 0x86b7babb
-connsys_wifi_a 0xc0712553
-preloader2 0x86c1b4e7
-dtbo_a 0x6cc1779d
-gpueb_a 0x5803772e
-vbmeta_a 0xbf89d645
-scp_a 0x365f7c3
-boot_a 0x4c253981
-preloader1 0x86c1b4e7
-lk_a 0xa4212b7b
-ccu_a 0xa9c57db9
-vcp_a 0x3075f081
-apusys_a 0x8d682484
-dpm_a 0x6a0c4e0c
-sspm_a 0xd4a7da4a
-tee_a 0x44d3baef
-vbmeta_system_a 0x57f13b78
-logo_a 0x45a9d7b7
+vendor_boot_a 0x1f839583
+init_boot_a 0x9133bf4b
+mcupm_a 0xb4d492
+mcf_ota_a 0x7f1475c7
+gz_a 0x760f7ae
+spmfw_a 0x89149303
+mvpu_algo_a 0xc7b7aaf1
+pi_img_a 0x2a6a84b8
+connsys_bt_a 0x6b399035
+connsys_gnss_a 0x216c8610
+vbmeta_vendor_a 0x42d65a78
+connsys_wifi_a 0xd6dffadd
+preloader2 0x67534961
+dtbo_a 0xbd072e3b
+gpueb_a 0x8a18718e
+vbmeta_a 0xe5b34d8e
+scp_a 0x44887797
+boot_a 0xc8f944bf
+preloader1 0x67534961
+lk_a 0xd17adde5
+ccu_a 0x48c42b4
+vcp_a 0xa4f2ffd1
+apusys_a 0x9b6b612b
+dpm_a 0x67e8ec3a
+sspm_a 0x33a0be68
+tee_a 0x5c2a7054
+vbmeta_system_a 0x25758225
+logo_a 0xba053040
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0xcb65e79d 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0x7e37b7d4 0x7716a745 0x7601c1ba 0xa4d485e5 0xe7b1f0e9 0xa9a78539 0x6a001bfd 0xfee93a1b 0xf82aadb8 0x6dd26028 0x4f106c66 0xd9a5a577 0x4ca3f75a 0xd30460f0 0x39d9d123 0xf6aa6e62 0xa4baa723 0xf8240e8f 0x18002139 0x15908179 0x8dc041fb 0x3ab55210 0x99b2ed79 0x33dadcc9 0xcdf83a6d 0xd94fc3 0x558194cf 0xf1fc4711 0xb9ed6d69 0x48c20bfb 0x28829fd9 0xa0dd985b 0xe33cdabd 0x1f197a14 0xbf94052d 0xe49670ee 0x66025a69 0xc0eeb94f 0x775d9743 0x351b3961 0x1dcbf351 0x7a762b7f 0x6b2da3c0 0x2c8fe7f 0x4439174c 0xc439876e 0x5c11b3c5 0x35161ae5 0x6cbeb51c 0x47a3dd52 0xec308f15 0x443793d7 0x367d167e 0xe0dea8f2 0x84b149da 0xa0a51c2a 0x2f8111bf 0x12f24e2a 0xdaaf98da 0x4d455f38
-userdata 13 0xc192379b 0x3f85a3c6 0xc9afebcf 0xca9e2357 0xdcef4d63 0x205c4e5a 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x95f9b404 0x693e56d7
+super 66 0x72b6ca20 0x10ad5a47 0x1a17e858 0xa2720832 0xefa94e06 0xa981c9e6 0xe1e333f 0xb51caa7c 0x6ab06726 0x3be4698 0x9da58378 0x5b51ef74 0x787d295 0xe294b16 0xe800cbe1 0xf4372918 0x8510c8e 0x55ef6af 0x8d342d6 0xb5ffbc5d 0x6bc6d636 0xa77bed97 0x59f1ce36 0x18f10672 0x9f2efcf6 0x5d7f8711 0x6b2f2469 0x98546a1c 0x97471536 0xa88ba621 0x116b4aed 0xc86053e3 0x80c2a0af 0xf562f729 0x3b8177c1 0xe69a5a1f 0xcbd3ec1d 0xc9e3fec1 0xc59f5ee3 0x9cd67c5e 0x2266fa23 0x87ced4bd 0xaf6d45f5 0x1e047e64 0xb719b199 0xf996c642 0x324abea7 0xaff4e200 0x614d044c 0xa5b344c1 0x3d58070f 0xcd1b49b0 0x1aa1956f 0x38ed4db 0x89f78279 0xf1043495 0xa8ac14fe 0x2561a3cc 0x9c462eca 0x22e714c9 0xb91583da 0x4e46c04b 0x4bda465e 0x222d11ab 0xd2a9bcdc 0x10cc5a10
+userdata 13 0x897253cd 0x3f85a3c6 0xc9afebcf 0xca9e2357 0xdcef4d63 0x205c4e5a 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x95f9b404 0x693e56d7
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 859.86 MiB | 862.91 MiB | +3.05 MiB | 244 -> 256 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.46 MiB | +4.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.17 GiB | 3.15 GiB | -28.62 MiB | 1838 -> 1844 |
| `system` | `main_a` | resized | 832.29 MiB | 832.29 MiB | +4.0 KiB | 4137 -> 4137 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 880.83 MiB | 880.83 MiB | 0 B | 2698 -> 2698 |
| `vendor` | `main_a` | unchanged | 1.60 GiB | 1.60 GiB | 0 B | 6055 -> 6055 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | added | - | `3` |
| `mi_ext` | `ro.ai.os.version.name` | added | - | `OS3.0` |
| `mi_ext` | `ro.ai.transparent.sandbox.enabled` | added | - | `true` |
| `mi_ext` | `ro.chg.lcd_backlight` | added | - | `true` |
| `mi_ext` | `ro.chg.usleep` | added | - | `5500` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `16` | `17` |
| `mi_ext` | `ro.video.micodecconfig.device` | added | - | `m23p_gl` |
| `system` | `ro.build.version.security_patch` | changed | `2026-01-01` | `2026-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-01-01` | `2026-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Jan  7 12:07:08 UTC 2026` | `Wed Mar 11 12:23:29 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1767787628` | `1773231809` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Jan  7 12:07:08 UTC 2026` | `Wed Mar 11 12:23:29 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1767787628` | `1773231809` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `product` | `ro.product.build.date` | `Wed Jan  7 20:16:03 CST 2026` | `Wed Mar 11 20:25:11 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1767788163` | `1773231911` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `system` | `ro.build.date` | `Wed Jan  7 20:15:33 CST 2026` | `Wed Mar 11 20:24:52 CST 2026` |
| `system` | `ro.build.date.utc` | `1767788133` | `1773231892` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.3.0.WNEMIXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.4.0.WNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-418012-3dg11-ksh9l-d2fdk` | `pangu-build-component-system-584908-vmv06-4z76g-k60z5` |
| `system` | `ro.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `system` | `ro.system.build.date` | `Wed Jan  7 20:15:33 CST 2026` | `Wed Mar 11 20:24:52 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1767788133` | `1773231892` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Jan  7 12:07:08 UTC 2026` | `Wed Mar 11 12:23:29 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1767787628` | `1773231809` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Jan  7 20:15:33 CST 2026` | `Wed Mar 11 20:24:52 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1767788133` | `1773231892` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Jan  7 12:07:08 UTC 2026` | `Wed Mar 11 12:23:29 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1767787628` | `1773231809` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Jan  7 12:07:08 UTC 2026` | `Wed Mar 11 12:23:29 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1767787628` | `1773231809` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.3.0.WNEMIXM` | `OS3.0.4.0.WNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.3.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24445 -> 24445 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~75)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.aiservice` | added | `3.11.2_0b06116_260228_exp` | +9.05 MiB |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.contacts` | updated | `17.20.10.23` -> `17.20.10.33` | +224.3 KiB |
| apk | `com.android.mms` | updated | `17.0.1.16-gl` -> `17.0.1.42-gl` | +528.6 KiB |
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
| apk | `com.miui.yellowpage` | updated | `23.0.251030` -> `23.0.260108` | +280.2 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.0.10` -> `G-17.1.4` | +244.0 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.22` -> `3.6.7.23` | +88.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.77` -> `2.4.85` | -4.5 KiB |
| apk | `com.xiaomi.mipicks` | updated | `39.8.5.0` -> `602-11.2.3.1` | +1.10 MiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.21` -> `13.2204.25` | -1.47 MiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.838` -> `9.10.842` | -2.91 MiB |
| apk | `com.android.camera` | updated | `6.2.000800.1` -> `6.4.000290.3` | +6.28 MiB |
| apk | `com.android.deskclock` | updated | `17.30.0` -> `17.45.0` | +160.0 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | +376 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.10.21.101` -> `25.10.21.103` | +104.3 KiB |
| apk | `com.android.thememanager` | updated | `3.0.2.25-global` -> `3.0.4.32-global` | +315.4 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250022` -> `V1-250221` | -310.6 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.61` -> `3.1.0.67` | +52.7 KiB |
| apk | `com.milink.service` | updated | `17.1.1.2.2511131848-global` -> `17.1.3.1.2602042107-global` | +3.46 MiB |
| apk | `com.miui.accessibility` | updated | `V0.6.7.GL` -> `V0.7.5.GL` | +40.0 KiB |
| apk | `com.miui.aod` | updated | `DEV-2314.0.0.1-11251855` -> `DEV-2326.0.0.1-02111209` | +492.7 KiB |
| apk | `com.miui.backup` | updated | `7.0.0.8-OS3` -> `7.0.0.9-OS3` | +780.0 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.2.3` -> `17.0.7.3` | +414.1 KiB |
| apk | `com.miui.calculator` | updated | `16.1.2` -> `16.2.2` | +136.6 KiB |
| apk | `com.miui.cit` | updated | `1.5.4` -> `1.6.2` | +16.1 KiB |
| apk | `com.miui.cleaner` | updated | `1017.1.251107.release` -> `1025.1.260302.release` | -6.60 MiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.42.1` -> `1.12.1.6.42.6` | +90.4 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.6.83` -> `1.12.0.6.90` | +1.37 MiB |
| apk | `com.miui.extraphoto` | updated | `2.1.0.1.0-global` -> `2.1.4.3.0-global` | +9.79 MiB |
| apk | `com.miui.gallery` | updated | `4.3.0.45-global` -> `4.3.1.5-global` | +499.0 KiB |
| apk | `com.miui.guardprovider` | updated | `2.1.1-20250604.1` -> `2.5.5-20251030.1` | +2.79 MiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.02.1877-12031011` -> `RELEASE-6.01.05.2237-03101447` | +364.8 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2103251106(MediaViewer-Global-ROM)` -> `v2103260204(MediaViewer-Global-ROM)` | +264.7 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.35` -> `1.12.0.1.40` | 0 B |
| apk | `com.miui.mishare.connectivity` | updated | `4.0.3.global` -> `4.11.2.global` | +641.8 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20251117` -> `15-3.2-3-20260202` | +217.9 KiB |
| apk | `com.miui.miwallpaper` | updated | `5.3.4-ALPHA-12021949` -> `5.4.5-ALPHA-02251931` | +50.9 KiB |
| apk | `com.miui.msa.global` | updated | `2025.11.12.00-release` -> `2026.02.26.00-release` | +286.3 KiB |
| apk | `com.miui.notes` | updated | `2.3.2.7` -> `2.3.5.1` | +496.2 KiB |
| apk | `com.miui.notification` | updated | `1.1.8.62` -> `2.1.0.35.0` | +12.0 KiB |
| apk | `com.miui.phrase` | updated | `4.7.0` -> `4.7.4` | +20.0 KiB |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.3.0` -> `4.15.2.10.0` | +16.1 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.3.49-11252158` -> `RELEASE-1.6.2.11-02251424` | +1.46 MiB |
| apk | `com.miui.securityadd` | updated | `9.12.03-250829.1.1` -> `9.12.04-260121.1.1` | +40.0 KiB |
| apk | `com.miui.securitycenter` | updated | `12.0.6-251121.1.1` -> `12.4.0-260309.1.1` | +3.20 MiB |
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
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `20250121.0` -> `20250121.0` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.system` | updated | `1.15.0.0` -> `1.15.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 24 rebuilt)</summary>

- Symbols changed `system_ext/lib/libaudiopolicymanagerimpl.so`: -exports (3): `_ZNKSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE4findIS6_EENS_21__hash_const_iteratorIPNS_11__hash_nodeIS6_PvEEEERKT_`, `_ZNSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_4hashIS6_EENS_8equal_toIS6_EENS4_IS6_EEE25__emplace_unique_key_argsIS6_JRKS6_EEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS6_PvEEEEbEERKT_DpOT0_`; +exports (6): `_ZN7android22AudioPolicyManagerImpl22isGameAccelerationNeedERNS_8String16Eb`, `_ZN7android23lowPowerGameAndCtsTableE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJOS7_EEENSN_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE25__emplace_unique_key_argsIS7_JRKNS_4pairIKS7_iEEEEENSK_INS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEiEENS_22__unordered_map_hasherIS7_S8_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_S8_SD_SB_Lb1EEENS5_IS8_EEE4findIS7_EENS_15__hash_iteratorIPNS_11__hash_nodeIS8_PvEEEERKT_`
- Symbols changed `vendor/lib64/libmicamera_adapter.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_`, `atof`; +exports (1): `_ZN7adapter20AdapterDeviceSession14getMemPressureENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`
- Symbols changed `system_ext/lib64/libaudiopolicymanagerimpl.so`: +exports (2): `_ZN7android22AudioPolicyManagerImpl22isGameAccelerationNeedERNS_8String16Eb`, `_ZN7android23lowPowerGameAndCtsTableE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 12 | 0 | 28 | 216 | 0 |
| `odm` | 0 | 0 | 24 | 1157 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 12 | 6 | 100 | 1732 | 57 |
| `system` | 0 | 0 | 212 | 3925 | 204 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 61 | 2637 | 49 |
| `vendor` | 0 | 0 | 29 | 6026 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
