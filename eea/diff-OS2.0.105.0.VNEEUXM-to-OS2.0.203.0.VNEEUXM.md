# Firmware Diff: `OS2.0.105.0.VNEEUXM` -> `OS2.0.203.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| Build Date | 2025-04-18 | 2025-06-17 |
| HyperOS | 2.1 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-04-01 | 2025-06-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 8 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 19 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +3 / -0 / ~121 |
| APEX modules added / removed / updated | +0 / -0 / ~31 |
| Partition filesystem entries | +45 / -10 / ~1727 (14155 unchanged, 997 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` -> `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~218 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~514 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Vermagic group (454 modules in `vendor_boot`, `vendor_dlkm`): `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64` -> `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64`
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
  - ... and 434 more in this group in diff JSON
- Vermagic group (60 modules in `system_dlkm`): `6.1.78-android14-11-gb6577b760481-ab12075023 SMP preempt mod_unload modversions aarch64` -> `6.1.115-android14-11-ga2521ca27699-ab13294383 SMP preempt mod_unload modversions aarch64`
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
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Thu Apr 17 16:19:22 UTC 2025
-ro.bootimage.build.date.utc=1744906762
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Tue Jun 17 12:57:23 UTC 2025
+ro.bootimage.build.date.utc=1750165043
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.105.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.203.0.VNEEUXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `bb3d2e81e3bb` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `75bdffb97724` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `ab15becf2a6d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `a4c8e3ec2a08` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `c078d286a628` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `767918f01f4c` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `cc5b141c4e9f` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `be0bbdf55005` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `48465066aaa8` | - |
| `images/crclist.txt` | changed | 575 B | 580 B | +5 B | `ecf74c25a725` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `9dc6e74da134` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `cc09c95f5752` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `56b965143a9e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `377139328a80` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `3d2a2f6ccdac` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `7e24a5380a8f` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `0a62d301e381` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.50 MiB | +16.7 KiB | `4e14dbeadb7b` | `b2e4d4181_202504171623` -> `34eb61da4_202506171302` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `53629c73eeac` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `efd964f1b0b1` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `846aa8932c67` | - |
| `images/modem.img` | changed | 87.24 MiB | 87.29 MiB | +59.1 KiB | `006109dd56c5` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `50c9e9a8d71b` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `023542f1baf6` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `de946a9085b5` | `20250417-162358` -> `20250617-130227` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +4 B | `1aba6f2d6af4` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `f32e88d56619` | - |
| `images/sparsecrclist.txt` | changed | 835 B | 839 B | +4 B | `3263a645cb77` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ec9db2976a29` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `0ea454f2a7ec` | - |
| `images/super.img` | changed | 7.72 GiB | 7.79 GiB | +66.17 MiB | `bb5b27042dfa` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | +512 B | `aec77eb7bedf` | - |
| `images/userdata.img` | changed | 1.18 GiB | 1.18 GiB | 0 B | `5da0fcb51ffe` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `7ce208cfc044` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `61132b85166c` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `fdd2e77a771b` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `d72a57b361a0` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `f569812d8b9f` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `054838a464e6` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xa638cf7
-init_boot_a 0x838d27ab
-mcupm_a 0x7dd16ee7
-mcf_ota_a 0xbdd99e3f
-gz_a 0xdbbd3ef6
-spmfw_a 0x51dfcd7a
-mvpu_algo_a 0x43534488
-pi_img_a 0x93591f6b
-connsys_bt_a 0xe349900a
-connsys_gnss_a 0x9f6cca56
-vbmeta_vendor_a 0x36d45c6f
-connsys_wifi_a 0x6971c6b2
-preloader2 0xec2dba3
-dtbo_a 0xd41e6037
-gpueb_a 0xbb2cf83c
-vbmeta_a 0x9bdf5a40
-scp_a 0x9e11108c
-boot_a 0x52d1cc
-preloader1 0xec2dba3
-lk_a 0xbf0e1c1b
-ccu_a 0x27d84f0f
-vcp_a 0x6213a6c4
-apusys_a 0xed00b01f
-dpm_a 0x5bb99af
-sspm_a 0x85523637
-tee_a 0x101499ca
-vbmeta_system_a 0xdee1a051
-logo_a 0xf40fcfdf
+vendor_boot_a 0xb438a962
+init_boot_a 0xd7f79efe
+mcupm_a 0x3ad62c76
+mcf_ota_a 0xb74bc695
+gz_a 0xf3b97288
+spmfw_a 0x8a6830b6
+mvpu_algo_a 0x247e075f
+pi_img_a 0x4272fd1
+connsys_bt_a 0xf94958e7
+connsys_gnss_a 0x5bc2e7c7
+vbmeta_vendor_a 0xa721b63b
+connsys_wifi_a 0x941b5851
+preloader2 0x1c120d94
+dtbo_a 0x1aea94aa
+gpueb_a 0xcbf4f4f9
+vbmeta_a 0xb95a53ba
+scp_a 0x4e6d4a22
+boot_a 0xb008cd3f
+preloader1 0x1c120d94
+lk_a 0x9a74bacb
+ccu_a 0x36079179
+vcp_a 0x9eccad7d
+apusys_a 0x305fdfe0
+dpm_a 0x3d3f2c7d
+sspm_a 0xfba12053
+tee_a 0x45a8e0c2
+vbmeta_system_a 0x36c76544
+logo_a 0x372581d9
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0x175baea 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0x1e81d96f 0xaec204a1 0x89d04c6d 0xf8bad7f5 0xf01cd534 0x8dbd36ca 0x2c788a15 0xab461b79 0x736d4985 0x14e0c7db 0xe1d31ef7 0x4417b975 0x82dacbfc 0xef20f278 0x156fb6ac 0x73000476 0x7413e811 0xef188fe3 0xdd80366d 0x6a3897b6 0x25491dbd 0x41de9707 0x3be4a6c8 0x449d1406 0xf37479d6 0x484e3026 0x1f6d092d 0xdd25c2ac 0x6e821534 0xfc758319 0x6590d7fe 0x70a445b5 0xc4b73955 0x68200aaf 0x48510fe 0x648bf242 0x5082fa95 0xc04125f7 0x78cf5a4a 0x6d56d477 0x75373bbf 0x8f9553d7 0xfbbb80c1 0x5431d87e 0xb01fc275 0xd1e2340f 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0xd80165c 0xfc66344c 0xe3b4a723 0xc4a6a897 0x7b576162 0x55838f8f 0x5591d650 0x8b37bf83
-userdata 10 0x915c0259 0x283be443 0x23dd9513 0x45121b7c 0xc1dfa31a 0x63f7426a 0xc248794c 0x83f94dee 0xfe1a78e3 0x7aad42b5
+super 63 0x7c48f03e 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x14052516 0x1c417e49 0x24671caf 0xa30b763a 0xfebddef6 0x32630082 0x54aaace8 0x21a132a8 0x707912f0 0x9fe43e1d 0x87622fc4 0x1e5fed63 0xf8b8d852 0x3c4f0af2 0x7853b9b6 0xd6e2bff7 0xddfe6161 0x3d7d4f67 0x23d7d107 0x81ae4a55 0x1b4bb097 0x1875eaed 0x87280429 0xc6f7e7fd 0x18671a83 0x86f2201e 0xa1627c8f 0x2272ea2d 0x73b5ac35 0x40b3df12 0x53cfea56 0x806b9698 0xacbdc4ee 0xaf18631f 0xef33cd28 0xd406b729 0x8cf1fc99 0x22bcd63d 0x3d104cde 0xde9dd756 0xf5e6f93b 0xa824acea 0x571f4cd4 0x14637955 0x37a8a4df 0x50c4d004 0xe15fdf14 0x1706e508 0x74835330 0x6b1c31ab 0x801f842e 0x7b94e212 0x4d07510e 0x88664498 0x6df31b86 0x5f52e1d3 0x4364a204
+userdata 10 0xdf7db059 0x283be443 0x645e2c68 0x45121b7c 0x1ec03683 0x63f7426a 0xc248794c 0x847d8b8a 0xfe1a78e3 0xb6310c4f
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 777.01 MiB | 825.12 MiB | +48.12 MiB | 267 -> 273 |
| `odm` | `main_a` | resized | 885.24 MiB | 887.52 MiB | +2.28 MiB | 1166 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.05 GiB | 3.07 GiB | +17.25 MiB | 1678 -> 1685 |
| `system` | `main_a` | resized | 785.55 MiB | 782.15 MiB | -3.40 MiB | 4011 -> 4012 |
| `system_dlkm` | `main_a` | resized | 7.10 MiB | 7.11 MiB | +12.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 699.72 MiB | 701.69 MiB | +1.97 MiB | 2403 -> 2415 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.14 MiB | 17.15 MiB | +8.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS2.0.202.0.VNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `10` | `11` |
| `product` | `persist.sys.hwui.enable_texture_optimize` | added | - | `true` |
| `product` | `persist.sys.keyguard_state_ready` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202501` | `15_202503` |
| `product` | `screen.time.manage.multi.app` | added | - | `true` |
| `system` | `persist.sys.gps.selfRecovery` | added | - | `3` |
| `system` | `persist.vendor.mtk_rtt_support` | added | - | `1` |
| `system` | `ro.build.backported_fixes.alias_bitset.long_list` | added | - | `2` |
| `system` | `ro.build.version.security_patch` | changed | `2025-04-01` | `2025-06-01` |
| `system_ext` | `persist.sys.stability.enable_slab_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.monitor_third_party_app` | added | - | `true` |
| `system_ext` | `persist.sys.stability.nativehangII.enable` | added | - | `true` |
| `system_ext` | `persist.sys.stability.window_monitor.enabled` | added | - | `true` |
| `system_ext` | `persist.sys.stability.window_monitor.kill_threshold` | added | - | `500` |
| `system_ext` | `persist.sys.stability.window_monitor.kill_when_leak` | added | - | `true` |
| `system_ext` | `persist.sys.whole_machine_d_status_enable` | added | - | `true` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-04-01` | `2025-06-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Apr 17 16:19:22 UTC 2025` | `Tue Jun 17 12:57:23 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1744906762` | `1750165043` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Apr 17 16:19:22 UTC 2025` | `Tue Jun 17 12:57:23 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1744906762` | `1750165043` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Fri Apr 18 00:20:46 CST 2025` | `Tue Jun 17 21:01:17 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1744906846` | `1750165277` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `system` | `ro.build.date` | `Fri Apr 18 00:20:33 CST 2025` | `Tue Jun 17 21:01:00 CST 2025` |
| `system` | `ro.build.date.utc` | `1744906833` | `1750165260` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.105.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.203.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-460141-08k4l-92s9z-065pm` | `pangu-build-component-system-648327-x80lg-tfq3z-j27d0` |
| `system` | `ro.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Fri Apr 18 00:20:33 CST 2025` | `Tue Jun 17 21:01:00 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1744906833` | `1750165260` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Apr 17 16:19:22 UTC 2025` | `Tue Jun 17 12:57:23 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1744906762` | `1750165043` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Apr 18 00:20:33 CST 2025` | `Tue Jun 17 21:01:00 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1744906833` | `1750165260` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Apr 17 16:19:22 UTC 2025` | `Tue Jun 17 12:57:23 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1744906762` | `1750165043` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Apr 17 16:19:22 UTC 2025` | `Tue Jun 17 12:57:23 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1744906762` | `1750165043` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.105.0.VNEEUXM` | `OS2.0.203.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +1 / -0 / ~2 files
- SELinux policy: types +2/-0, attributes +0/-0, allow rules 23995 -> 24006 (+11), contexts +3/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~2)</summary>

- Added: `system_ext/etc/init/init.miui.dumpaudiobinderInfo.rc`

**`system_ext/etc/init/f2fs.dfc.native@1.0-service.rc`**

```diff
--- a/system_ext/etc/init/f2fs.dfc.native@1.0-service.rc
+++ b/system_ext/etc/init/f2fs.dfc.native@1.0-service.rc
@@ -10,2 +10,5 @@
 on property:sys.dfcservice.ctrl=false
     stop dfc-installd
+
+on post-fs-data
+    mkdir /data/local/fbo/dfc 0777 root root
```

**`system_ext/etc/init/init.miui.ext.rc`**

```diff
--- a/system_ext/etc/init/init.miui.ext.rc
+++ b/system_ext/etc/init/init.miui.ext.rc
@@ -24,4 +24,16 @@
     chown system system /dev/memcg/game/memory.memsw.max_usage_in_bytes
     chmod 0660 /dev/memcg/game/memory.memsw.max_usage_in_bytes
+    # Xiaomi: Create pagecache cgroup
+    mkdir /dev/memcg/protect_memcg_1 0750 system system
+    mkdir /dev/memcg/protect_memcg_2 0750 system system
+    mkdir /dev/memcg/protect_memcg_3 0750 system system
+    chown system system /dev/memcg/protect_memcg_1/memory.mctrl.level
+    chown system system /dev/memcg/protect_memcg_1/memory.mctrl.max
+    chown system system /dev/memcg/protect_memcg_2/memory.mctrl.level
+    chown system system /dev/memcg/protect_memcg_2/memory.mctrl.max
+    chown system system /dev/memcg/protect_memcg_3/memory.mctrl.level
+    chown system system /dev/memcg/protect_memcg_3/memory.mctrl.max
+    chown system system /dev/memcg/memory.xswapd.enable
+    chmod 0660 /dev/memcg/memory.xswapd.enable
 
 # use rescue partition
@@ -82,4 +94,10 @@
 # END Performance_AppLaunchPreload
 
+# MIUI ADD: SF_MIUIRenderEngine
+# create location to store surfaceflinger shader cache files
+on post-fs-data
+    mkdir /data/misc/sfcache 0770 system system
+# END SF_MIUIRenderEngine
+
 # rtmm
 on post-fs-data
@@ -153,6 +171,12 @@
     mkdir /data/miuilog/misight 0775 system system
     mkdir /data/miuilog/power 0775 system system
+    mkdir /data/miuilog/thermal 0775 system system
     mkdir /data/system/miuilog 0775 system system
     mkdir /data/system/miuiofflinedb 0775 system system
+    # create hyperlogmanager dir
+    mkdir /data/miuilog/hyperlogmanager 0775 system system
+    # create locksettings dir
+    mkdir /data/miuilog/locksettings 0775 system system
+    mkdir /data/miuilog/keyguard 0775 system system
     # Setup /data/extm as per_boot directory
     exec - system system -- /bin/rm -rf /data/extm
@@ -267,4 +291,6 @@
 
 #-MI ADD
+on property:ro.vendor.oem.ctei=*
+    setprop ro.ril.oem.ctei ${ro.vendor.oem.ctei}
 # SNO prop
 on property:ro.vendor.oem.sno=*
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+3 / -0 / ~152)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.mi.appfinder` | added | `1.0.1-Lollipop` | +20.04 MiB |
| apk | `com.miui.thirdappassistant` | added | `5.5-global` | +6.72 MiB |
| apk | `com.xiaomi.calendar` | added | `16.11.0` | +21.88 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | -4.0 KiB |
| apex | `com.android.nfcservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.profiling` | updated | `352090000` -> `352090000` | +8.0 KiB |
| apex | `com.android.rkpd` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.uwb` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | +8.0 KiB |
| apex | `com.google.android.adbd` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.adservices` | updated | `351312060` -> `351524100` | -28.0 KiB |
| apex | `com.google.android.appsearch` | updated | `351311040` -> `351412000` | +128.0 KiB |
| apex | `com.google.android.art` | updated | `351310060` -> `351410020` | +4.0 KiB |
| apex | `com.google.android.cellbroadcast` | updated | `351310040` -> `351511000` | +100.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `351110000` -> `351412000` | +52.0 KiB |
| apex | `com.google.android.extservices` | updated | `351312063` -> `351524043` | -16.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `351314220` -> `351511060` | +476.0 KiB |
| apex | `com.google.android.ipsec` | updated | `351310000` -> `351410000` | 0 B |
| apex | `com.google.android.media` | updated | `351311020` -> `351504000` | +36.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `351311020` -> `351504000` | +344.0 KiB |
| apex | `com.google.android.mediaprovider` | updated | `351311140` -> `351512220` | +228.0 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `351010040` -> `351010040` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `351313000` -> `351525000` | +56.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `351311000` -> `351416020` | +4.0 KiB |
| apex | `com.google.android.permission` | updated | `351310020` -> `351512100` | +136.0 KiB |
| apex | `com.google.android.resolv` | updated | `351111040` -> `351510000` | +48.0 KiB |
| apex | `com.google.android.scheduling` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `351110000` -> `351415000` | +12.0 KiB |
| apex | `com.google.android.tethering` | updated | `351314160` -> `351510080` | +64.0 KiB |
| apex | `com.google.android.tzdata6` | updated | `351010000` -> `351400020` | +12.0 KiB |
| apex | `com.google.android.wifi` | updated | `351310060` -> `351510080` | +124.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `351165000` -> `351165000` | 0 B |
| apex | `com.android.compos` | updated | `2` -> `2` | 0 B |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.8.5R` -> `7.1.2R` | +6.73 MiB |
| apk | `com.google.android.apps.setupwizard.searchselector` | updated | `1.35.686757925` -> `1.35.731525310` | +230.5 KiB |
| apk | `com.mi.global.bbs` | updated | `5.4.12` -> `5.4.16` | +2.28 MiB |
| apk | `com.mi.global.shop` | updated | `4.15.2` -> `4.18.1` | -3.68 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.10-gn` -> `14.30.4-gn` | +9.89 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.17` -> `13.33.18` | +887.8 KiB |
| apk | `com.miui.euicc` | updated | `3.1.3` -> `3.1.5` | +4.0 KiB |
| apk | `com.miui.huanji` | updated | `4.4.1.6` -> `4.5.1.6` | +957.6 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202503170` -> `16.202505080` | +121.3 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.9` -> `3.6.7.12` | +331.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.16` -> `2.4.29` | +3.29 MiB |
| apk | `com.xiaomi.mipicks` | updated | `36.6.2.0` -> `36.8.5.2` | +1.69 MiB |
| apk | `com.xiaomi.smarthome` | updated | `8.11.844` -> `9.10.822` | -680.0 KiB |
| apk | `org.ifaa.aidl.manager` | updated | `1.0.240903` -> `1.0.250217` | 0 B |
| apk | `com.android.camera` | updated | `5.3.001190.1` -> `6.1.000290.0` | +6.88 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `16.25.0` -> `16.37.0` | +3.34 MiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.106` -> `25.01.20.109` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.2.5` -> `6.2.12` | +4.9 KiB |
| apk | `com.android.thememanager` | updated | `2.7.4.7-global` -> `2.7.6.7-global` | -29.51 MiB |
| apk | `com.android.updater` | updated | `8.8.8` -> `8.9.2` | -115.0 KiB |
| apk | `com.android.vending` | updated | `44.5.23-31 [0] [PR] 715840561` -> `45.0.21-31 [0] [PR] 728331212` | +1.60 MiB |
| apk | `com.bsp.catchlog` | updated | `1.2.1` -> `1.3.0` | +60.0 KiB |
| apk | `com.google.android.gms` | updated | `24.50.34 (260400-713002902)` -> `25.10.36 (260400-739992411)` | -327.6 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.46.36.ve.arm64` -> `16.13.42.ve.arm64` | +4.05 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-01-01S+` -> `2025-03-01S+` | 0 B |
| apk | `com.google.mainline.adservices` | updated | `2025-01-01T+` -> `2025-03-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2025-01-01S+` -> `2025-03-01S+` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240037` -> `V1-240054` | +215.0 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.35` -> `3.1.0.43` | +12.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.22.0` -> `1.0.23.0` | 0 B |
| apk | `com.milink.service` | updated | `16.1.4.0.2502081200` -> `16.1.6.4.2504222021` | +1006.8 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.9.1` -> `3.15.2` | +701.6 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2228.4.0.0-04081751` -> `RELEASE-2236.1.0.0-06132339` | +410.0 KiB |
| apk | `com.miui.backup` | updated | `6.5.3.7-OS2` -> `6.5.5.3-OS2` | -1.50 MiB |
| apk | `com.miui.bugreport` | updated | `16.0.2.8` -> `16.0.2.20` | +180.9 KiB |
| apk | `com.miui.calculator` | updated | `15.3.5` -> `15.3.12` | +88.5 KiB |
| apk | `com.miui.cit` | updated | `1.0.0` -> `1.1.8` | +6.9 KiB |
| apk | `com.miui.cleaner` | updated | `811.1.250220.release` -> `814.1.250427.release` | +80.8 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.25.0` -> `1.12.1.6.26.5` | +56.4 KiB |
| apk | `com.miui.compass` | updated | `16.1.2.0` -> `16.1.7.0` | -8.3 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-4` -> `1.20.2.5-6` | +259.6 KiB |
| apk | `com.miui.gallery` | updated | `3.8.0.13-global` -> `3.8.0.14-global` | +58.5 KiB |
| apk | `com.miui.global.packageinstaller` | updated | `3.2.4` -> `3.4.2` | +1.13 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.35.10927-04031820` -> `RELEASE-5.39.40.11269-06090915` | +88.2 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.9.0.6-global` -> `1.10.0.5-global` | -11.35 MiB |
| apk | `com.miui.mediaviewer` | updated | `v2025013002(MediaViewer-Global-ROM)` -> `v2025053006(MediaViewer-Global-ROM)` | +276.7 KiB |
| apk | `com.miui.miservice` | updated | `15.0.0.5.gb` -> `15.0.0.7.gb` | 0 B |
| apk | `com.miui.mishare.connectivity` | updated | `3.1.4.global` -> `3.7.10.global` | +1.70 MiB |
| apk | `com.miui.misound` | updated | `2.0` -> `15-3.0-2-20250512` | +18.1 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.4.7-ALPHA-04031611` -> `4.5.8-ALPHA-05221608` | +13.8 KiB |
| apk | `com.miui.notes` | updated | `1.2.7.0` -> `1.2.9.3` | +4.82 MiB |
| apk | `com.miui.notification` | updated | `1.1.6.77` -> `1.1.6.99` | -1.07 MiB |
| apk | `com.miui.phrase` | updated | `3.9.9` -> `4.0.7` | +72.6 KiB |
| apk | `com.miui.player` | updated | `9.05.1.072611i` -> `9.15.03.033110i` | +8.67 MiB |
| apk | `com.miui.qr` | updated | `2025_03_12_17_10` -> `2025_05_12_16_27` | 0 B |
| apk | `com.miui.screenrecorder` | updated | `2.14.1.8.0` -> `2.14.3.1.0` | -792.7 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.20-02131755` -> `RELEASE-1.5.2.27-05221454` | -209.7 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.91-250312.1.1` -> `9.11.93-250418.1.1` | +84.4 KiB |
| apk | `com.miui.securitycenter` | updated | `10.7.4-250331.1.1` -> `10.9.0-250522.1.1` | +647.1 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.7-2-250325` -> `2.3.1-2-250507` | -1.51 MiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +128.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.2.5.0.0` -> `15.4.0.0.0` | +153.3 KiB |
| apk | `com.miui.videoplayer` | updated | `2025022507(MiVideo-GROM)` -> `2025033101(MiVideo-GROM)` | -335.0 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.2` -> `G-16.0.5.7` | +68.1 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.06` -> `R-24.11.05.07` | +3 B |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.1.1` -> `5.5.2.60` | +3.37 MiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025032817` -> `2.3.2-2025050909` | -1.11 MiB |
| apk | `com.xiaomi.cameratools` | updated | `24.08.22.0` -> `25.02.18.14.0` | +1.54 MiB |
| apk | `com.xiaomi.discover` | updated | `24.12.13.816` -> `25.03.28.832` | +722.2 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.1.124.10` -> `4.2.144.10` | +742.8 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.24` -> `global-16.00.35` | +1.17 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.235.447.8176-phone` -> `15.00.0521.00-phone` | +572.8 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.12` -> `13.2204.13` | +7.9 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.02.18-R` -> `25.05.14-R` | -184 B |
| apk | `com.xiaomi.xmsf` | updated | `6.1.61-G` -> `6.1.90-G` | +4.0 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.3.44.0` -> `16.0.4.1.0` | +152.5 KiB |
| apk | `android` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +293.6 KiB |
| apk | `com.android.managedprovisioning` | updated | `15` -> `15` | 0 B |
| apk | `com.android.ons` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone` | updated | `15` -> `15` | +20.0 KiB |
| apk | `com.android.providers.blockednumber` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `351310100` -> `351510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `15` -> `15` | +323 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `351311000` -> `351513080` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `15` -> `15` | +117.3 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `351310100` -> `351510020` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `15` -> `15` | -24.0 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +4.1 KiB |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.printspooler` | updated | `15` -> `15` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | +72.4 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | +3.41 MiB |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | +119.5 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.5` -> `1.8.5` | -639.4 KiB |
| apk | `com.mediatek.ims` | updated | `15` -> `15` | 0 B |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | -4.0 KiB |
| ... | `... and 2 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -3 / 1 DT_NEEDED changed, 14 symbol ABI changed, 50 rebuilt)</summary>

- Removed `system/system/lib64/libhex.dylib.so` (aarch64)
- Removed `system_ext/lib64/libquick_xml.dylib.so` (aarch64)
- Removed `system_ext/lib64/libshared_preferences_rs.dylib.so` (aarch64)
- Dependencies changed `vendor/bin/mtkdump64`: +libbase.so
- Symbols changed `system/system/lib/libaaudio_internal.so`: +imports (10): `_ZN7android10VectorImpl13finish_vectorEv`, `_ZN7android10VectorImplC2Ejj`, `_ZN7android10VectorImplD2Ev`, `_ZN7android20PermissionController17getPackagesForUidEjRNS_6VectorINS_8String16EEE`, `_ZN7android20PermissionControllerC1Ev`, `_ZN7android7String8C1ERKNS_8String16E`, `_ZN7android8String165setToERKS0_`, `_ZN7android8String16C1ERKS0_` (+2 more in diff JSON); +exports (1): `_ZTVN7android6VectorINS_8String16EEE`
- Symbols changed `system/system/lib64/libaaudio_internal.so`: +imports (10): `_ZN7android10VectorImpl13finish_vectorEv`, `_ZN7android10VectorImplC2Emj`, `_ZN7android10VectorImplD2Ev`, `_ZN7android20PermissionController17getPackagesForUidEjRNS_6VectorINS_8String16EEE`, `_ZN7android20PermissionControllerC1Ev`, `_ZN7android7String8C1ERKNS_8String16E`, `_ZN7android8String165setToERKS0_`, `_ZN7android8String16C1ERKS0_` (+2 more in diff JSON); +exports (1): `_ZTVN7android6VectorINS_8String16EEE`
- Symbols changed `system_ext/bin/DfcNativeService`: +imports (7): `_ZN4Json11writeStringERKNS_12StreamWriter7FactoryERKNS_5ValueE`, `_ZN4Json19StreamWriterBuilderC1Ev`, `_ZN4Json19StreamWriterBuilderD1Ev`, `_ZN4Json19StreamWriterBuilderixERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN4Json5ValueC1EPKc`, `_ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`, `statfs`
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (2): `_ZN7android28TransactionCompletedListener23addSurfaceStatsListenerEPvS1_NS_2spINS_14SurfaceControlEEENSt3__18functionIFvS1_xRKNS2_INS_5FenceEEERKNS_12SurfaceStatsEEEE`, `_ZN7android28TransactionCompletedListener26removeSurfaceStatsListenerEPvS1_`; +exports (2): `_ZTVN7android27SurfaceStatsListenerWrapperE`, `_ZTVNSt3__110__function6__funcIPFvPvxRKN7android2spINS3_5FenceEEERKNS3_12SurfaceStatsEENS_9allocatorISD_EESC_EE`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (2): `_ZN7android28TransactionCompletedListener23addSurfaceStatsListenerEPvS1_NS_2spINS_14SurfaceControlEEENSt3__18functionIFvS1_lRKNS2_INS_5FenceEEERKNS_12SurfaceStatsEEEE`, `_ZN7android28TransactionCompletedListener26removeSurfaceStatsListenerEPvS1_`; +exports (2): `_ZTVN7android27SurfaceStatsListenerWrapperE`, `_ZTVNSt3__110__function6__funcIPFvPvlRKN7android2spINS3_5FenceEEERKNS3_12SurfaceStatsEENS_9allocatorISD_EESC_EE`
- Symbols changed `system/system/lib/libmediandk.so`: +imports (2): `_ZN7android16MediaCodecBuffer4baseEv`, `_ZNK7android16MediaCodecBuffer4sizeEv`
- Symbols changed `system/system/lib64/libmediandk.so`: +imports (2): `_ZN7android16MediaCodecBuffer4baseEv`, `_ZNK7android16MediaCodecBuffer4sizeEv`
- Symbols changed `vendor/bin/mtkdump64`: +imports (2): `_ZN7android4base15WaitForPropertyERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_NS1_6chrono8durationIxNS1_5ratioILl1ELl1000EEEEE`, `pthread_join`
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (1): `_ZN7android14SurfaceFlinger33getMiLayerSnapshotsForScreenshotsENSt3__18functionIFNS1_6vectorINS1_4pairIPNS_5LayerENS_2spINS_7LayerFEEEEEENS1_9allocatorISA_EEEEvEEENS3_INS1_12basic_stringIcNS1_11char_traitsIcEENSB_IcEEEENSB_ISK_EEEEi`; +exports (2): `_ZN7android14SurfaceFlinger33getMiLayerSnapshotsForScreenshotsENSt3__18functionIFNS1_6vectorINS1_4pairIPNS_5LayerENS_2spINS_7LayerFEEEEEENS1_9allocatorISA_EEEEvEEEiiNS3_INS1_12basic_stringIcNS1_11char_traitsIcEENSB_IcEEEENSB_ISK_EEEEffNS3_INS4_IiiEENSB_ISN_EEEE`, `_ZN7android20MiSurfaceFlingerStub24isFilterUnnecessaryInputERKNS_14surfaceflinger8frontend13LayerSnapshotE`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (1): `_ZN7android14SurfaceFlinger33getMiLayerSnapshotsForScreenshotsENSt3__18functionIFNS1_6vectorINS1_4pairIPNS_5LayerENS_2spINS_7LayerFEEEEEENS1_9allocatorISA_EEEEvEEENS3_INS1_12basic_stringIcNS1_11char_traitsIcEENSB_IcEEEENSB_ISK_EEEEi`; +exports (2): `_ZN7android14SurfaceFlinger33getMiLayerSnapshotsForScreenshotsENSt3__18functionIFNS1_6vectorINS1_4pairIPNS_5LayerENS_2spINS_7LayerFEEEEEENS1_9allocatorISA_EEEEvEEEiiNS3_INS1_12basic_stringIcNS1_11char_traitsIcEENSB_IcEEEENSB_ISK_EEEEffNS3_INS4_IiiEENSB_ISN_EEEE`, `_ZN7android20MiSurfaceFlingerStub24isFilterUnnecessaryInputERKNS_14surfaceflinger8frontend13LayerSnapshotE`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.jpegrAggr.so`: +imports (1): `__memcpy_chk`
- Symbols changed `system_ext/lib/libmisurfaceflinger.so`: +exports (2): `_ZN7android20MiSurfaceFlingerImpl24isFilterUnnecessaryInputERKNS_14surfaceflinger8frontend13LayerSnapshotE`, `_ZN7android20MiSurfaceFlingerImpl27initBlackListForFilterInputEv`
- Symbols changed `system_ext/lib64/libmisurfaceflinger.so`: +exports (2): `_ZN7android20MiSurfaceFlingerImpl24isFilterUnnecessaryInputERKNS_14surfaceflinger8frontend13LayerSnapshotE`, `_ZN7android20MiSurfaceFlingerImpl27initBlackListForFilterInputEv`
- Symbols changed `system_ext/lib64/libcameraopt_jni.so`: -imports (1): `property_get_bool`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 6 | 0 | 18 | 249 | 0 |
| `odm` | 12 | 3 | 103 | 1060 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 11 | 4 | 205 | 1469 | 100 |
| `system` | 2 | 1 | 722 | 3288 | 626 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 14 | 2 | 340 | 2061 | 271 |
| `vendor` | 0 | 0 | 36 | 6005 | 0 |
| `vendor_dlkm` | 0 | 0 | 240 | 10 | 0 |

> Note: 2 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list, packages:updated_md_table`.
