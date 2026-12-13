# Firmware Diff: `OS3.0.303.0.WNEEUXM` -> `OS3.0.304.0.WNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| Build Date | 2026-05-20 | 2026-07-10 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-05-01 | 2026-07-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 7 functional (40 build-metadata props) |
| VINTF HAL changes | 1 |
| APKs added / removed / updated | +2 / -1 / ~127 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +29 / -13 / ~1894 (14995 unchanged, 1055 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` -> `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~2 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~217 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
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
-ro.bootimage.build.date=Wed May 20 19:15:14 CST 2026
-ro.bootimage.build.date.utc=1779275714
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys
+ro.bootimage.build.date=Fri Jul 10 10:29:05 CST 2026
+ro.bootimage.build.date.utc=1783650545
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.303.0.WNEEUXM
+ro.bootimage.build.version.incremental=OS3.0.304.0.WNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `e95cbceee2fd` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `203d19e1ef68` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `6724f838183d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1619b87c47c3` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `971a529269dc` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `f86358af2d05` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `ad04e48479ed` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `37386604c42a` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `118def969b1d` | - |
| `images/crclist.txt` | changed | 580 B | 576 B | -4 B | `6e4bd192150f` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `358ebcb428be` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `9f4d49c6c0a1` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `a133860d859a` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `7820eaa8957a` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `1901cc620215` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `a46c7261806f` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `991d86f406d3` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `c3f481ffb377` | `84c6ff760_202605201117` -> `84c6ff760_202607100223` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `662d2b6345fb` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `63b4e361337b` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `444d77316c1f` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +688 B | `9018017baa5b` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `786896663e55` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `f75109cd1eca` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `47fd76bab96a` | `20260520-111731` -> `20260710-022335` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `fbdb83dfa165` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `308ea5c0b2db` | - |
| `images/sparsecrclist.txt` | changed | 856 B | 856 B | 0 B | `04dbf55477fb` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `29ac1c580bf0` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `c767f8443f8e` | - |
| `images/super.img` | changed | 8.29 GiB | 8.33 GiB | +38.65 MiB | `c91e0c7f9477` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `158b5e1ae485` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `4ceaeb1dc3a4` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `909938a1588f` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `eb7a4fbda006` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c1de86fffbd0` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `d60721899edd` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1e19b54aa52c` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `7db34758ecd7` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xed70fab1
-init_boot_a 0xca6ba7e2
-mcupm_a 0x74054dde
-mcf_ota_a 0x945057c5
-gz_a 0x666b9766
-spmfw_a 0x85bd2fdc
-mvpu_algo_a 0xdf90e88d
-pi_img_a 0xbcf1c24c
-connsys_bt_a 0xea4efdd6
-connsys_gnss_a 0xcbc0121
-vbmeta_vendor_a 0x7ec22c4b
-connsys_wifi_a 0x97f20da6
-preloader2 0xee4bd0d4
-dtbo_a 0xa4d9fa59
-gpueb_a 0x4d96d6e6
-vbmeta_a 0xe4461a98
-scp_a 0xe8900c36
-boot_a 0x48414294
-preloader1 0xee4bd0d4
-lk_a 0xae33aba9
-ccu_a 0x32db5786
-vcp_a 0xb5b83331
-apusys_a 0xb7f19785
-dpm_a 0xd19bfb65
-sspm_a 0x5b59f170
-tee_a 0xbc3dfba4
-vbmeta_system_a 0xc535de2e
-logo_a 0x41a9ed18
+vendor_boot_a 0x118c712
+init_boot_a 0x641d6d62
+mcupm_a 0x4677e28f
+mcf_ota_a 0x92e0ef59
+gz_a 0xc1c49a02
+spmfw_a 0xd3ebec32
+mvpu_algo_a 0x9e26791
+pi_img_a 0xe0bcb68
+connsys_bt_a 0xa5b0e10e
+connsys_gnss_a 0xb01d4d98
+vbmeta_vendor_a 0xe2781663
+connsys_wifi_a 0x53ccb81c
+preloader2 0x98c38202
+dtbo_a 0xc337edb8
+gpueb_a 0xbde5e3cc
+vbmeta_a 0x4c9cf966
+scp_a 0x177c3d1d
+boot_a 0x4655f910
+preloader1 0x98c38202
+lk_a 0xf754079
+ccu_a 0x7c2e5af1
+vcp_a 0xbd34095e
+apusys_a 0x837e098b
+dpm_a 0x59407ce
+sspm_a 0x59394bef
+tee_a 0xf6e00212
+vbmeta_system_a 0x960ce556
+logo_a 0x847592e2
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x8753cbe4 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0xb9491b96 0x99c49f29 0x1bfd3ce7 0x82ccf5df 0xe92a7f07 0x4ff18429 0x87657e39 0xd5d5d34e 0xdd8dfa14 0x1a970c83 0x3c36e58f 0x77e3457c 0xcb221404 0xd0d6d07d 0xd9864b50 0xcb2b1266 0xb6080866 0x8383bcb1 0xfb5e904c 0xcdac5167 0x38e875e4 0xf5c87302 0x68d571be 0x6aeb919e 0x7d4a387e 0xfefa6d1 0x40d79992 0x8db589c9 0x8222293a 0x25d8d153 0x7ec5cc5c 0xfbd2a3d 0xed8a153f 0x602d1a64 0xb97361f2 0x4a2682d 0x93960558 0x4b7b583e 0xb400b132 0x27083df2 0xf5e14c03 0x68a30d19 0xe5de8655 0x2156cdb8 0x30909190 0x65fed2f3 0x438d2b90 0x3a90df58 0x80ae3930 0x245e9442 0xc741724b 0xe71558a0 0xd091105 0x746ec768 0x63a3c0aa 0x3b234a0d 0x1883821e 0xeca04960 0xf8f8a034 0xa956d5d3 0x856f02ac
-userdata 8 0xdde67463 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 67 0x3fc33cdc 0x80471780 0x12e95cd6 0x7f6af5c5 0x40b78aa9 0x84e805d1 0x9f28f5bd 0x707c0d2c 0xd8954768 0x98dad28a 0x2e58e5a0 0x89083dc7 0xd57eb07e 0x5399db83 0x5cde8e29 0x88c256dd 0xe5da8111 0x8d18383d 0x4637b698 0x1fd7da3c 0x2f1e168d 0xc64f4a40 0xf7f51132 0x9f69408b 0x1ba0566e 0x6702978b 0x50227fa6 0xd8b45822 0x8ca44d57 0xb81ec024 0x9d531bf6 0xad155bad 0x234e6993 0xb9eb65f9 0x7ae5b407 0x1e9f37f7 0x4af0fb0 0xd851df4 0xb816f698 0x45581215 0x109a3363 0x8387be52 0x8618c964 0x7d683c7c 0x1508dd7e 0x4afa0028 0xbaeba765 0x7a8ab448 0x26571f18 0x23a05dad 0x9fbab3c1 0xc291f0cd 0xccd26fd8 0xfa091b8f 0xf1e9aa63 0x438bfe0c 0x371c6c40 0x2234ea7 0x7c92be45 0xa71a3c1b 0xb4b41458 0x6f933a4d 0x1087188a 0x3935fa9e 0x2809f371 0x2f78ab96 0x51a7de0
+userdata 8 0x7f5b3449 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 873.68 MiB | 889.23 MiB | +15.55 MiB | 376 -> 380 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.48 MiB | +8.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.26 GiB | 3.28 GiB | +17.36 MiB | 1851 -> 1851 |
| `system` | `main_a` | resized | 838.84 MiB | 839.62 MiB | +796.0 KiB | 4220 -> 4225 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.13 MiB | +8.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 903.62 MiB | 908.63 MiB | +5.01 MiB | 2889 -> 2896 |
| `vendor` | `main_a` | unchanged | 1.60 GiB | 1.60 GiB | 0 B | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.beta` | added | - | `false` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `mi_ext` | `ro.mi.xms.version.incremental` | changed | `C07` | `C09` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `21` | `22` |
| `odm` | `persist.vendor.touchfeature.ticketgrab.enable` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202512` | `16_202603` |
| `system` | `ro.build.version.security_patch` | changed | `2026-05-01` | `2026-07-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed May 20 11:11:10 UTC 2026` | `Fri Jul 10 02:19:58 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1779275470` | `1783649998` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed May 20 11:11:10 UTC 2026` | `Fri Jul 10 02:19:58 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1779275470` | `1783649998` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `product` | `ro.product.build.date` | `Wed May 20 19:16:15 CST 2026` | `Fri Jul 10 10:30:02 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1779275775` | `1783650602` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `system` | `ro.build.date` | `Wed May 20 19:15:14 CST 2026` | `Fri Jul 10 10:29:05 CST 2026` |
| `system` | `ro.build.date.utc` | `1779275714` | `1783650545` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNEEUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.304.0.WNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-639881-q6vw9-m1k0j-pzl0m` | `pangu-build-component-system-1200650-s34bl-v0pkz-91xhh` |
| `system` | `ro.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `system` | `ro.system.build.date` | `Wed May 20 19:15:14 CST 2026` | `Fri Jul 10 10:29:05 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1779275714` | `1783650545` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed May 20 11:11:10 UTC 2026` | `Fri Jul 10 02:19:58 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1779275470` | `1783649998` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed May 20 19:15:14 CST 2026` | `Fri Jul 10 10:29:05 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1779275714` | `1783650545` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Wed May 20 11:11:10 UTC 2026` | `Fri Jul 10 02:19:58 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1779275470` | `1783649998` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed May 20 11:11:10 UTC 2026` | `Fri Jul 10 02:19:58 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1779275470` | `1783649998` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.303.0.WNEEUXM` | `OS3.0.304.0.WNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:com.google.android.moseyservice` (format=aidl;transport=;versions=;fqnames=)
- Init `.rc` & `fstab`: +1 / -0 / ~6 files
- SELinux policy: types +5/-0, attributes +5/-0, allow rules 24832 -> 24887 (+55), contexts +6/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~6)</summary>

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
<summary>APK & APEX changes (+2 / -1 / ~129)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.amazon.appmanager` | added | `1.1.35.0` | +1.85 MiB |
| apk | `com.booking.aidprovider` | added | `1.3` | +1.03 MiB |
| apk | `com.xiaomi.payment` | removed | `1.15.0-global` | -15.39 MiB |
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | +12.0 KiB |
| apk | `com.aura.oobe.vodafone` | updated | `7.1.42.0` -> `8.4.2.0` | +1.27 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20250907_01_RC00.phone_dynamic` -> `messages.android_20260126_00_RC00.phone_dynamic` | -2.59 MiB |
| apk | `com.google.android.as` | updated | `B.9.playstore.oemfull.791909054` -> `B.19.playstore.oemfull.836618692` | +454.9 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.811839831` -> `1.0.release.836669443` | +6.32 MiB |
| apk | `com.google.android.calendar` | updated | `2025.38.0-809757839-release` -> `2026.02.0-854937005-release` | +72.7 KiB |
| apk | `com.google.android.contacts` | updated | `4.64.27.807337001` -> `4.70.28.852482159` | +356.3 KiB |
| apk | `com.google.android.dialer` | updated | `192.0.806919635` -> `204.0.852029473` | +1.34 MiB |
| apk | `com.mi.global.bbs` | updated | `5.4.23` -> `5.4.37` | +2.25 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.47.1.2-gn` -> `14.54.0.1-gn` | +27.18 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.47` -> `13.33.48` | +80.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.7.0` -> `16.2.8.0` | +16.0 KiB |
| apk | `com.miui.euicc` | updated | `4.0.7.1` -> `4.0.8.1` | 0 B |
| apk | `com.miui.huanji` | updated | `4.5.5.5` -> `4.5.6.2` | +393.3 KiB |
| apk | `com.miui.yellowpage` | updated | `23.0.260309` -> `23.0.260506` | -163.8 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.1.4` -> `G-17.1.8` | +208.2 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.92` -> `2.5.03` | +8.0 KiB |
| apk | `de.telekom.tsc` | updated | `A17.00.02` -> `A17.02.00` | -104.4 KiB |
| apk | `com.android.camera` | updated | `6.4.000420.1` -> `6.4.000470.0` | +1.24 MiB |
| apk | `com.android.chrome` | updated | `140.0.7339.207` -> `143.0.7499.192` | +5.09 MiB |
| apk | `com.android.deskclock` | updated | `17.45.0` -> `17.61.0` | +128.6 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | -3.7 KiB |
| apk | `com.android.soundrecorder` | updated | `7.8.6` -> `7.8.9.3-bc34f3e22` | +356.9 KiB |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `3.0.4.32-global` -> `3.0.5.14-global` | +1.48 MiB |
| apk | `com.android.updater` | updated | `9.3.2` -> `9.3.5` | +10.9 KiB |
| apk | `com.android.vending` | updated | `48.9.30-31 [0] [PR] 834517506` -> `50.1.33-29 [0] [PR] 867780628` | +2.69 MiB |
| apk | `com.bsp.catchlog` | updated | `1.3.7` -> `1.5.3` | +218.9 KiB |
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
| apk | `com.miui.securitycore` | updated | `3.2.9-3-260224` -> `3.3.9-3-260514` | +348.8 KiB |
| apk | `com.miui.thirdappassistant` | updated | `5.6-global` -> `5.8-global` | -570.7 KiB |
| apk | `com.miui.touchassistant` | updated | `16.0.1.8.0` -> `16.0.1.9.0` | 0 B |
| apk | `com.miui.tsmclient` | updated | `25.05.27.1.g` -> `26.04.07.1.g` | +4.57 MiB |
| apk | `com.miui.videoplayer` | updated | `2025060106(MiVideo-GROM)` -> `2025060109(MiVideo-GROM)` | -3.55 MiB |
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
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | +36.6 KiB |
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
<summary>Native ELF binaries & shared libraries (+12 / -3 / 34 DT_NEEDED changed, 255 rebuilt)</summary>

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
| `mi_ext` | 8 | 4 | 32 | 340 | 0 |
| `odm` | 0 | 0 | 23 | 1158 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 6 | 176 | 1669 | 101 |
| `system` | 5 | 0 | 766 | 3454 | 595 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 10 | 3 | 565 | 2321 | 359 |
| `vendor` | 0 | 0 | 27 | 6029 | 0 |
| `vendor_dlkm` | 0 | 0 | 242 | 11 | 0 |

> Note: 1 diff hunk/table section(s) were truncated in Markdown/JSON (`kernel_modules:changed_md_list`).
