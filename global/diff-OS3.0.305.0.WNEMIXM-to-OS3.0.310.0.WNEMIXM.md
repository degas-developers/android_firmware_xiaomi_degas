# Firmware Diff: `OS3.0.305.0.WNEMIXM` -> `OS3.0.310.0.WNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| Build Date | 2026-09-16 | 2026-11-25 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-09-01 | 2026-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 6 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~37 |
| APEX modules added / removed / updated | +0 / -0 / ~27 |
| Partition filesystem entries | +5 / -0 / ~1617 (15180 unchanged, 1061 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` -> `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~2 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~218 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~516 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Vermagic group (456 modules in `vendor_boot`, `vendor_dlkm`): `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64` -> `6.1.157-android14-11-g817c5bb85e20 SMP preempt mod_unload modversions aarch64`
  - Changed: `vendor_boot/lib/modules/8250_mtk.ko`
  - Changed: `vendor_boot/lib/modules/adapter_class.ko`
  - Changed: `vendor_boot/lib/modules/adsp.ko`
  - Changed: `vendor_boot/lib/modules/aee_aed.ko`
  - Changed: `vendor_boot/lib/modules/aee_hangdet.ko`
  - Changed: `vendor_boot/lib/modules/aee_rs.ko`
  - Changed: `vendor_boot/lib/modules/arm_dsu_pmu.ko`
  - Changed: `vendor_boot/lib/modules/bootprof.ko`
  - Changed: `vendor_boot/lib/modules/bq28z610.ko`
  - Changed: `vendor_boot/lib/modules/bus-parity.ko`
  - Changed: `vendor_boot/lib/modules/cache-parity.ko`
  - Changed: `vendor_boot/lib/modules/charger_class.ko`
  - Changed: `vendor_boot/lib/modules/clk-bringup.ko`
  - Changed: `vendor_boot/lib/modules/clk-chk-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-common.ko`
  - Changed: `vendor_boot/lib/modules/clk-dbg-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-disable-unused.ko`
  - Changed: `vendor_boot/lib/modules/clk-fmeter-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-mt6897-adsp.ko`
  - Changed: `vendor_boot/lib/modules/clk-mt6897-bus.ko`
  - ... and 436 more in this group in diff JSON
- Vermagic group (60 modules in `system_dlkm`): `6.1.138-android14-11-g44bda9e8f6e9-ab13792638 SMP preempt mod_unload modversions aarch64` -> `6.1.157-android14-11-g78a0a76cd7b7-ab15497637 SMP preempt mod_unload modversions aarch64`
  - Changed: `system_dlkm/lib/modules/6lowpan.ko`
  - Changed: `system_dlkm/lib/modules/8021q.ko`
  - Changed: `system_dlkm/lib/modules/aqc111.ko`
  - Changed: `system_dlkm/lib/modules/asix.ko`
  - Changed: `system_dlkm/lib/modules/ax88179_178a.ko`
  - Changed: `system_dlkm/lib/modules/bluetooth.ko`
  - Changed: `system_dlkm/lib/modules/bsd_comp.ko`
  - Changed: `system_dlkm/lib/modules/btbcm.ko`
  - Changed: `system_dlkm/lib/modules/btqca.ko`
  - Changed: `system_dlkm/lib/modules/btsdio.ko`
  - Changed: `system_dlkm/lib/modules/can-bcm.ko`
  - Changed: `system_dlkm/lib/modules/can-dev.ko`
  - Changed: `system_dlkm/lib/modules/can-gw.ko`
  - Changed: `system_dlkm/lib/modules/can-raw.ko`
  - Changed: `system_dlkm/lib/modules/can.ko`
  - Changed: `system_dlkm/lib/modules/cdc-acm.ko`
  - Changed: `system_dlkm/lib/modules/cdc_eem.ko`
  - Changed: `system_dlkm/lib/modules/cdc_ether.ko`
  - Changed: `system_dlkm/lib/modules/cdc_ncm.ko`
  - Changed: `system_dlkm/lib/modules/diag.ko`
  - ... and 40 more in this group in diff JSON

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
-ro.bootimage.build.date=Wed Sep 16 21:51:35 CST 2026
-ro.bootimage.build.date.utc=1789566695
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys
+ro.bootimage.build.date=Wed Nov 25 11:54:04 CST 2026
+ro.bootimage.build.date.utc=1795578844
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.310.0.WNEMIXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.305.0.WNEMIXM
+ro.bootimage.build.version.incremental=OS3.0.310.0.WNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `90c15c3f9c11` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `323ab0ca7229` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `af32cb969d56` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `a2b38a85f52f` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `79b2808da93d` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `65e43a06597d` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `8953ca894728` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `6c8593b0e985` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `5d07f360cb83` | - |
| `images/crclist.txt` | changed | 579 B | 577 B | -2 B | `a79e9e44d96a` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `860156df8394` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `21561d59d795` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f41aa30776b7` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `7d29d0a79016` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d4d3cb567a70` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `b45cde826ef4` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `9606f092c535` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `abd19d8889ea` | `84c6ff760_202609161353` -> `84c6ff760_202611250356` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `0de097a40811` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `f210bb1623d7` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `aaeb2dae2d06` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.35 MiB | +54.5 KiB | `795bb52023d0` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35_2026` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39_2026` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `11090f6051e2` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `8d4e1ba7b59f` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `75c74127c6bc` | `20260916-135353` -> `20261125-035654` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -6 B | `663ac2271677` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `34692c8a47b4` | - |
| `images/sparsecrclist.txt` | changed | 912 B | 910 B | -2 B | `506e4886156e` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `146650ff95f8` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `451d6e515566` | - |
| `images/super.img` | changed | 8.24 GiB | 8.25 GiB | +12.45 MiB | `89d05ecc53ad` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `6fb963179b61` | - |
| `images/userdata.img` | changed | 1.58 GiB | 1.58 GiB | 0 B | `6451dac80802` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `ac563a6c864d` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9b1d1b8ea9d1` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `2052f4e61cac` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `4e25fbd73e22` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1ceedf935a96` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `fef5f2bacf19` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xbe78f52e
-init_boot_a 0x7adc643
-mcupm_a 0xb9845e6f
-mcf_ota_a 0xc4358b38
-gz_a 0x8bff66c1
-spmfw_a 0x271059f
-mvpu_algo_a 0x53fe4da4
-pi_img_a 0x36e553eb
-connsys_bt_a 0x2925cb57
-connsys_gnss_a 0x8315b7d2
-vbmeta_vendor_a 0xd183a67d
-connsys_wifi_a 0x945615f3
-preloader2 0xe696b373
-dtbo_a 0x88aca074
-gpueb_a 0x45027be7
-vbmeta_a 0x39193a55
-scp_a 0xba8147c4
-boot_a 0xfa709246
-preloader1 0xe696b373
-lk_a 0x71457c51
-ccu_a 0x41cc4876
-vcp_a 0xfdf7e87e
-apusys_a 0x568a8045
-dpm_a 0xc4f10d2f
-sspm_a 0x25855796
-tee_a 0x9342abfc
-vbmeta_system_a 0x5af9d6c4
-logo_a 0xf5f0c42e
+vendor_boot_a 0x4ed65d93
+init_boot_a 0x24816df4
+mcupm_a 0xd0fd97f9
+mcf_ota_a 0x36c3317
+gz_a 0x3f23195f
+spmfw_a 0xb76eedbc
+mvpu_algo_a 0xf091a6d
+pi_img_a 0xf6fadbe1
+connsys_bt_a 0x519cf2fa
+connsys_gnss_a 0x974e05c1
+vbmeta_vendor_a 0xd563254a
+connsys_wifi_a 0x62ffbfbd
+preloader2 0x94a64740
+dtbo_a 0xa7382bc3
+gpueb_a 0x4ad790ba
+vbmeta_a 0x88a3610b
+scp_a 0x4c5df1e
+boot_a 0xa863b1cb
+preloader1 0x94a64740
+lk_a 0xb7145a49
+ccu_a 0x1985eeb4
+vcp_a 0x411b6282
+apusys_a 0xf9c3b054
+dpm_a 0x4e960e82
+sspm_a 0x4cd0dce5
+tee_a 0xfe2727e
+vbmeta_system_a 0xcc9b9eeb
+logo_a 0xe6241c43
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x9fb705e0 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xae617c5b 0x33af4d4a 0x715d86d1 0xdf1a1564 0x36dc1c8f 0x5a4b614d 0x3e458ecf 0x2518ceb6 0x1c2bb4c0 0xe4f02a03 0xe163e554 0x23d621e1 0xe017611b 0x54367f35 0xac34bc06 0x5145ddf2 0xc086b567 0xf0129829 0x8a758576 0x16a170df 0x7f659d1b 0xcb992af2 0x8108b792 0x25f24974 0xdc900c84 0xd7ab8c76 0xc613b67a 0xef143374 0x1dad06d9 0x28e9fe1e 0x3e01edf0 0xdd87aae1 0x99cd334a 0x486cc12b 0x5badab00 0x4c75a66c 0x6300edd9 0xe9b4406c 0xc2684d5c 0xb587d56 0x555e63cc 0xb078356c 0xd79248a9 0xda622c3f 0xdc8cc0bd 0x737ffe06 0xcc4a340f 0x4cdabe0f 0x55e6bcc5 0x34c158c5 0xb04bc55e 0xd23565bc 0xdcaf835a 0x88364869 0xbf985f3c 0xb47adda4 0xb3aad57c 0xa87eddd 0xd170076c 0x91e7a3d6 0x7ce9bfb
-userdata 13 0x6d7fe9a1 0x22f5f044 0xdc356e38 0x37963662 0x7ad9b68 0xd6d6e228 0x5aab83d0 0x7191739c 0x8f87f392 0x13ae15a8 0xe6f1b58c 0x6b5be9d7 0xbb665f30
+super 67 0xa4568880 0x80471780 0x12e95cd6 0x842e8832 0x40b78aa9 0x84e805d1 0x4ebf937e 0xd7e32a56 0x8f5c3d0f 0x76474a06 0xf2ff02c1 0x28f11fff 0xc151f005 0x103479e6 0xa56e1d84 0x20758113 0xf19063e9 0x23d621e1 0x1ed8734c 0xe3f8a48d 0xc15a35ab 0x5c9bd903 0xfda806c2 0xb7a55ee5 0xa9dd1056 0x4fda6a45 0x509e00b2 0xab3afa8 0x41bf2cd4 0x26d03d96 0x73fcab84 0x911e0eca 0x50b8e1f0 0x6d502d6 0x27b41481 0x6d2f2c8d 0x6c216c7e 0xdf2d6ce1 0xe5c6aa1e 0x8d4f1e2e 0x869ccdbc 0xd35cb7e8 0x3feed0a2 0xb770d982 0x32c55d63 0xfbd300f2 0x3ec8fa1 0x505e1e43 0x6f551fe0 0xa95d9e6 0x739e3ecb 0xa71bc115 0xc5eaf75 0xf6c759b1 0xca398a2f 0x35e87285 0xa20c3d5c 0xde0d5735 0x4ee1d61d 0xe0f7eaea 0x3e592c76 0xe01e8fdf 0x23ed214f 0xfefc7182 0xb4a61c5a 0xd2e8c7c5 0xabcf868d
+userdata 13 0x7c3af438 0x22f5f044 0xdc356e38 0x37963662 0x7ad9b68 0xd6d6e228 0x5aab83d0 0x7191739c 0x8f87f392 0x13ae15a8 0xe6f1b58c 0x6b5be9d7 0xbb665f30
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 894.65 MiB | 894.65 MiB | 0 B | 267 -> 268 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.02 MiB | -476.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.18 GiB | 3.18 GiB | +8.0 KiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 839.61 MiB | 852.59 MiB | +12.98 MiB | 4225 -> 4229 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.13 MiB | +8.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.59 MiB | -32.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -8.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `21` | `22` |
| `odm` | `persist.vendor.touchfeature.ticketgrab.enable` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2026-09-01` | `2026-11-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-09-01` | `2026-11-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Sep 16 13:48:50 UTC 2026` | `Wed Nov 25 03:52:10 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1789566530` | `1795578730` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Sep 16 13:48:50 UTC 2026` | `Wed Nov 25 03:52:10 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1789566530` | `1795578730` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `product` | `ro.product.build.date` | `Wed Sep 16 21:52:42 CST 2026` | `Wed Nov 25 11:54:41 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1789566762` | `1795578881` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `system` | `ro.build.date` | `Wed Sep 16 21:51:35 CST 2026` | `Wed Nov 25 11:54:04 CST 2026` |
| `system` | `ro.build.date.utc` | `1789566695` | `1795578844` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.305.0.WNEMIXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.310.0.WNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-702535-h1hs6-ndr5s-pb04j` | `pangu-build-component-system-865091-qbcht-c9gl4-25d9d` |
| `system` | `ro.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `system` | `ro.system.build.date` | `Wed Sep 16 21:51:35 CST 2026` | `Wed Nov 25 11:54:04 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1789566695` | `1795578844` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Sep 16 13:48:50 UTC 2026` | `Wed Nov 25 03:52:10 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1789566530` | `1795578730` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Sep 16 21:51:35 CST 2026` | `Wed Nov 25 11:54:04 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1789566695` | `1795578844` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Sep 16 13:48:50 UTC 2026` | `Wed Nov 25 03:52:10 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1789566530` | `1795578730` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Sep 16 13:48:50 UTC 2026` | `Wed Nov 25 03:52:10 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1789566530` | `1795578730` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.305.0.WNEMIXM` | `OS3.0.310.0.WNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.310.0.WNEMIXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- System features: +1 / -0 (+`com.google.android.feature.qsb_at_bottom`)
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24888 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~64)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +8.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apex | `com.google.android.adbd` | updated | `360528200` -> `370547060` | +764.0 KiB |
| apex | `com.google.android.adservices` | updated | `360918020` -> `370547060` | -484.0 KiB |
| apex | `com.google.android.appsearch` | updated | `360845360` -> `370549320` | +16.0 KiB |
| apex | `com.google.android.art` | updated | `360910040` -> `371000140` | +1.24 MiB |
| apex | `com.google.android.cellbroadcast` | updated | `360913060` -> `371017160` | +356.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `360528200` -> `371017160` | -1.60 MiB |
| apex | `com.google.android.conscrypt` | updated | `360913040` -> `370549380` | +332.0 KiB |
| apex | `com.google.android.extservices` | updated | `360906083` -> `370549343` | -84.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `360915160` -> `370547060` | +244.0 KiB |
| apex | `com.google.android.ipsec` | updated | `360840100` -> `370547060` | +20.0 KiB |
| apex | `com.google.android.media` | updated | `360913040` -> `371018040` | +144.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `360913040` -> `371018040` | +5.88 MiB |
| apex | `com.google.android.mediaprovider` | updated | `360911460` -> `371020440` | +1.93 MiB |
| apex | `com.google.android.neuralnetworks` | updated | `360528200` -> `370547060` | +96.0 KiB |
| apex | `com.google.android.ondevicepersonalization` | updated | `360918020` -> `370547060` | +140.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `360915040` -> `371020260` | +172.0 KiB |
| apex | `com.google.android.permission` | updated | `360906160` -> `371017160` | +652.0 KiB |
| apex | `com.google.android.resolv` | updated | `360911240` -> `371020260` | -2.05 MiB |
| apex | `com.google.android.rkpd` | updated | `360832280` -> `370549040` | +20.0 KiB |
| apex | `com.google.android.scheduling` | updated | `360528200` -> `370549100` | +16.0 KiB |
| apex | `com.google.android.sdkext` | updated | `360840080` -> `370547060` | +236.0 KiB |
| apex | `com.google.android.tethering` | updated | `360911680` -> `371021120` | +2.93 MiB |
| apex | `com.google.android.tzdata6` | updated | `360527580` -> `371020540` | +48.0 KiB |
| apex | `com.google.android.uwb` | updated | `360911260` -> `371020500` | -16.0 KiB |
| apex | `com.google.android.wifi` | updated | `360911300` -> `371020400` | +3.19 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | -2.6 KiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-09-01S+` -> `2026-06-01S+` | +4.0 KiB |
| apk | `com.google.mainline.adservices` | updated | `2025-09-01T+` -> `2026-06-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2025-09-01S+` -> `2026-06-01S+` | 0 B |
| apk | `com.miui.aod` | updated | `DEV-2338.0.0.1-05221956` -> `DEV-2351.0.0.1-10221713` | +60.0 KiB |
| apk | `com.android.externalstorage` | updated | `16` -> `16` | 0 B |
| apk | `com.android.managedprovisioning` | updated | `16` -> `16` | 0 B |
| apk | `com.android.mms.service` | updated | `16` -> `16` | 0 B |
| apk | `com.android.phone` | updated | `16` -> `16` | +24.0 KiB |
| apk | `com.android.providers.downloads` | updated | `25.11.20.102` -> `25.11.20.103` | +4.0 KiB |
| apk | `com.android.providers.telephony` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `360915040` -> `371020260` | +27.6 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `360915040` -> `371020260` | +23.5 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `360915040` -> `371020260` | +23.5 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `360915040` -> `371020260` | +47.1 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `360915040` -> `371020260` | +27.6 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `360915040` -> `371020260` | +35.6 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `360915040` -> `371020260` | +35.6 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `16` -> `17` | +787.7 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `360842240` -> `371020480` | +27.1 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `360842240` -> `371020480` | +139.9 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `360842240` -> `371020480` | +27.1 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `360842240` -> `371020480` | +27.3 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `360842240` -> `371020480` | +27.1 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `360842240` -> `371020480` | +31.1 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `360842240` -> `371020480` | +27.1 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `16` -> `17` | +1.90 MiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `360915120` -> `371020700` | +133.5 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `16` -> `17` | -312 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 17 symbol ABI changed, 120 rebuilt)</summary>

- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -libpiex.so
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -exports (1921): `_Z11CheckRawIFDjjj`, `_Z11RefSetArea8Phhjjjiii`, `_Z11ReportErrorPKcS0_`, `_Z11TagTypeSizej`, `_Z12CheckMainIFDjjj`, `_Z12CheckTagTypejjjtttt`, `_Z12RefCopyArea8PKhPhjjjiiiiii`, `_Z12RefCopyBytesPKvPvj` (+1913 more in diff JSON); +exports (1): `_ZN10SkRawCodec14MakeFromStreamENSt3__110unique_ptrI8SkStreamNS0_14default_deleteIS2_EEEEPN7SkCodec6ResultE`; -imports (16): `_ZN4piex19GetPreviewImageDataEPNS_15StreamInterfaceEPNS_16PreviewImageDataEPNS_22image_type_recognition13RawImageTypesE`, `_ZN4piex5IsRawEPNS_15StreamInterfaceE`, `_ZTVN10__cxxabiv121__vmi_class_type_infoE`, `__dynamic_cast`, `android_set_abort_message`, `clock_gettime`, `compress2`, `gettimeofday` (+8 more in diff JSON)
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: +imports (4): `_ZNK7android3gui11DisplayLuts15getMaxEndOffsetEv`, `_ZNK7android3gui11DisplayLuts5Entry27getElementsNeededPerChannelEv`, `_ZNK7android3gui11DisplayLuts7isValidEv`, `ashmem_get_size_region`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: +imports (4): `_ZNK7android3gui11DisplayLuts15getMaxEndOffsetEv`, `_ZNK7android3gui11DisplayLuts5Entry27getElementsNeededPerChannelEv`, `_ZNK7android3gui11DisplayLuts7isValidEv`, `ashmem_get_size_region`
- Symbols changed `system/system/lib/libgui.so`: +imports (1): `ashmem_get_size_region`; +exports (3): `_ZNK7android3gui11DisplayLuts15getMaxEndOffsetEv`, `_ZNK7android3gui11DisplayLuts5Entry27getElementsNeededPerChannelEv`, `_ZNK7android3gui11DisplayLuts7isValidEv`
- Symbols changed `system/system/lib64/libgui.so`: +imports (1): `ashmem_get_size_region`; +exports (3): `_ZNK7android3gui11DisplayLuts15getMaxEndOffsetEv`, `_ZNK7android3gui11DisplayLuts5Entry27getElementsNeededPerChannelEv`, `_ZNK7android3gui11DisplayLuts7isValidEv`
- Symbols changed `system_ext/lib64/libmtk_vt_service.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (2): `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEmPNS5_14MemTransactionE`, `_ZNK7android16MessageQueueBaseINS_8hardware12MQDescriptorEhLNS1_8MQFlavorE1EE9beginReadEmPNS4_14MemTransactionE`
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEjPNS5_14MemTransactionE`
- Symbols changed `system/system/lib/libandroid_servers.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEjPNS5_14MemTransactionE`
- Symbols changed `system_ext/lib/libapuwarexrp.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_8hardware12MQDescriptorEhLNS1_8MQFlavorE1EE9beginReadEjPNS4_14MemTransactionE`
- Symbols changed `system_ext/lib/libapuwarexrp_v2.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_8hardware12MQDescriptorEhLNS1_8MQFlavorE1EE9beginReadEjPNS4_14MemTransactionE`
- Symbols changed `system/system/bin/cameraserver`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib/libcamera2ndk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib64/libandroid_servers.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib64/libcamera2ndk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system_ext/lib64/libapuwarexrp.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system_ext/lib64/libapuwarexrp_v2.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 2 | 265 | 0 |
| `odm` | 0 | 0 | 23 | 1158 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 79 | 1764 | 68 |
| `system` | 4 | 0 | 802 | 3423 | 687 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 0 | 0 | 382 | 2514 | 306 |
| `vendor` | 0 | 0 | 24 | 6032 | 0 |
| `vendor_dlkm` | 0 | 0 | 242 | 11 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
