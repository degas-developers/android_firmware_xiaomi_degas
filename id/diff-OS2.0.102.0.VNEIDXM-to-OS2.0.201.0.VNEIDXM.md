# Firmware Diff: `OS2.0.102.0.VNEIDXM` -> `OS2.0.201.0.VNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| Build Date | 2025-05-06 | 2025-06-19 |
| HyperOS | 2.1 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-04-01 | 2025-06-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 17 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~122 |
| APEX modules added / removed / updated | +0 / -0 / ~31 |
| Partition filesystem entries | +41 / -10 / ~1727 (14005 unchanged, 996 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Tue May  6 06:49:34 UTC 2025
-ro.bootimage.build.date.utc=1746514174
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys
+ro.bootimage.build.date=Thu Jun 19 14:01:49 UTC 2025
+ro.bootimage.build.date.utc=1750341709
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.102.0.VNEIDXM
+ro.bootimage.build.version.incremental=OS2.0.201.0.VNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `803622896a2b` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `f81fd206aab0` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `860618c7176e` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8b070856246b` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `8d1ca9808fba` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `345029b90e25` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `63e70c90c562` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `6647221ea700` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `941f8b84deee` | - |
| `images/crclist.txt` | changed | 580 B | 578 B | -2 B | `d9aab0acffe2` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `87f15258261c` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `8cf59ee60f7d` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `9d4121475374` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `dfe159d6ccc8` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d76c71b47a04` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `ed4af797179b` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `7ae4e85390ce` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.50 MiB | +16.7 KiB | `75b7cff4837e` | `b2e4d4181_202505060654` -> `34eb61da4_202506191408` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `00dafd4b582d` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `4d568339ec26` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `7e50aeecd313` | - |
| `images/modem.img` | changed | 87.24 MiB | 87.30 MiB | +57.9 KiB | `1c5934a5e4ca` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `e4e0c650ae61` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `aeb5f90ee5f7` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `cc89d207a4ee` | `20250506-065415` -> `20250619-140800` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `e7e3d0a39fa6` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `69f38f9faf6e` | - |
| `images/sparsecrclist.txt` | changed | 799 B | 800 B | +1 B | `700478486a49` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `df2e19fde384` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `dfccd5548978` | - |
| `images/super.img` | changed | 7.66 GiB | 7.70 GiB | +43.54 MiB | `7ae9ecc9295c` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | +512 B | `35dc019a22e1` | - |
| `images/userdata.img` | changed | 940.58 MiB | 916.51 MiB | -24.07 MiB | `c29097f16958` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `7b9b8d2a7698` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `a1f7077770b4` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `3fc27ee14d06` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `118c9e2ee6db` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `950aaf8d16b7` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `16a2696cac4c` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x58e7c28f
-init_boot_a 0x24a5cb90
-mcupm_a 0x69a5ea09
-mcf_ota_a 0x3d51fa6d
-gz_a 0xe9abaa03
-spmfw_a 0xc1c793f0
-mvpu_algo_a 0x28e05689
-pi_img_a 0xddc2046
-connsys_bt_a 0xf5869023
-connsys_gnss_a 0x4e290809
-vbmeta_vendor_a 0x285f98f3
-connsys_wifi_a 0x84ca03a4
-preloader2 0x6c87b287
-dtbo_a 0xb3a42da0
-gpueb_a 0x6e29fa33
-vbmeta_a 0xcfb04702
-scp_a 0x647f488a
-boot_a 0x4f35d548
-preloader1 0x6c87b287
-lk_a 0x946dbb22
-ccu_a 0x25ca43d4
-vcp_a 0x58ea2b2e
-apusys_a 0xa28d12c7
-dpm_a 0x1753adb2
-sspm_a 0xecb1f936
-tee_a 0xb023448c
-vbmeta_system_a 0x527e562a
-logo_a 0xbfd4e319
+vendor_boot_a 0xb86986da
+init_boot_a 0x5d28fb87
+mcupm_a 0x19ef0c45
+mcf_ota_a 0x67a39f05
+gz_a 0x9012d8a2
+spmfw_a 0x1c936271
+mvpu_algo_a 0xa8d1dcbe
+pi_img_a 0x23d6a27f
+connsys_bt_a 0xbbe74f7f
+connsys_gnss_a 0x7ede2fdc
+vbmeta_vendor_a 0xdb67bdc6
+connsys_wifi_a 0xb09d474e
+preloader2 0xa5fc6cb
+dtbo_a 0x19950816
+gpueb_a 0x81109909
+vbmeta_a 0x8aa2c71a
+scp_a 0xf426f217
+boot_a 0xe9601111
+preloader1 0xa5fc6cb
+lk_a 0x9b978e3
+ccu_a 0xd472b7fc
+vcp_a 0x3abec054
+apusys_a 0x7d043f6b
+dpm_a 0x33167780
+sspm_a 0xacc38ea5
+tee_a 0xac0b98c4
+vbmeta_system_a 0x451c3bec
+logo_a 0xf2a0b864
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0xc602a908 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0x1e81d96f 0x7e312e72 0x3b255c62 0xd01a4d8c 0x900ac47e 0xd78cf4f5 0xecb5758e 0xe194fd57 0xacaf83a8 0x8be8be76 0xa2cd6795 0xd5a6c64a 0x412a1ca3 0x1e1141e5 0x2cd6e36c 0x83691e24 0x8737f8f7 0x86570af5 0xc64a30bf 0xc9829a85 0x14482a24 0xe790b3ca 0xffba84c8 0xd319fe38 0xeeea44a4 0x102605c6 0x6e9e1cca 0x15e03650 0x6a85867 0x7214bf6 0xac0968e8 0x282ccf5c 0xadf41160 0x4caeacb5 0x678af857 0x653d04a 0x344d9c16 0xd447b8c0 0xdc8b4e36 0x19d556f5 0x13395cb3 0x5feb5981 0xb99d9eef 0x7cc2b866 0xf2cc9569 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0x6b58a728 0xcdf29e54 0xe2d2c276 0x371a1e3 0x8feb5cbd 0xbd734381 0xdc30f5a 0x8146a11c
-userdata 8 0xd572ba5f 0x45700ba3 0xe9146d3f 0xc8654e12 0x3d03b592 0xc2f20b17 0xa0bc7dce 0x9fbf912b
+super 62 0x382f588 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xb3633167 0x67ed725f 0x24671caf 0x2ad0cc3c 0x93183286 0xc8582e38 0x9dcadad1 0x8f9c11d6 0x42a9c110 0x52ab8e15 0x4cb7b46 0x4f057812 0x8fb315c3 0x46a59865 0x9d9e978 0xaf6d3f09 0x19026e7a 0x5c485613 0x2b73cf30 0xebbefe6d 0x7c58b325 0x2137ca95 0x1f11173f 0x6c73cca4 0x599cfb7f 0x797b0963 0xc50e8a47 0xf4f78760 0xb47c0af8 0x92db069a 0x6cfc2b79 0x9b4fc929 0x873377a3 0x8093dfee 0x1fa518b0 0xb9c0a1bb 0x91fd47de 0x24fbe5e7 0xf46d8f57 0x31e91f03 0xedf84f6a 0x72b528c9 0x8deb9701 0x347669cb 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0xcf5daafa 0x365ccc5e 0xae315d4f 0x5c0c7a97 0x9286603a 0x60f92337 0x1fcd8aac 0x7edcd7d8
+userdata 8 0x9e8de5e9 0xe3667f05 0xa4fee93e 0xce427670 0x2bf84d35 0xf16d1967 0xfb6c291d 0x9ce197c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 856.61 MiB | 886.33 MiB | +29.72 MiB | 140 -> 142 |
| `odm` | `main_a` | resized | 885.24 MiB | 887.52 MiB | +2.28 MiB | 1166 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.92 GiB | 2.93 GiB | +13.00 MiB | 1668 -> 1675 |
| `system` | `main_a` | resized | 785.55 MiB | 782.15 MiB | -3.40 MiB | 4011 -> 4012 |
| `system_dlkm` | `main_a` | resized | 7.10 MiB | 7.11 MiB | +12.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 693.86 MiB | 695.83 MiB | +1.97 MiB | 2390 -> 2402 |
| `vendor` | `main_a` | unchanged | 1.59 GiB | 1.59 GiB | 0 B | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.14 MiB | 17.15 MiB | +12.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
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
| `odm` | `ro.odm.build.date` | `Tue May  6 06:49:34 UTC 2025` | `Thu Jun 19 14:01:49 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1746514174` | `1750341709` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue May  6 06:49:34 UTC 2025` | `Thu Jun 19 14:01:49 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1746514174` | `1750341709` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `product` | `ro.product.build.date` | `Tue May  6 14:52:14 CST 2025` | `Thu Jun 19 22:00:03 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1746514334` | `1750341603` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `system` | `ro.build.date` | `Tue May  6 14:51:59 CST 2025` | `Thu Jun 19 21:59:48 CST 2025` |
| `system` | `ro.build.date.utc` | `1746514319` | `1750341588` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.102.0.VNEIDXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.201.0.VNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-591679-81mfl-2wbp0-71c27` | `pangu-build-component-system-238717-wrw6c-j9vg7-6rh0t` |
| `system` | `ro.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `system` | `ro.system.build.date` | `Tue May  6 14:51:59 CST 2025` | `Thu Jun 19 21:59:48 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1746514319` | `1750341588` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue May  6 06:49:34 UTC 2025` | `Thu Jun 19 14:01:49 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1746514174` | `1750341709` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue May  6 14:51:59 CST 2025` | `Thu Jun 19 21:59:48 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1746514319` | `1750341588` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Tue May  6 06:49:34 UTC 2025` | `Thu Jun 19 14:01:49 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1746514174` | `1750341709` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue May  6 06:49:34 UTC 2025` | `Thu Jun 19 14:01:49 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1746514174` | `1750341709` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.102.0.VNEIDXM` | `OS2.0.201.0.VNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.102.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.201.0.VNEIDXM:user/release-keys` |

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
<summary>APK & APEX changes (+1 / -0 / ~153)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.mi.appfinder` | added | `1.0.1-Lollipop` | +20.04 MiB |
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
| apk | `com.android.mms` | updated | `15.0.0.22` -> `15.0.0.52` | +6.97 MiB |
| apk | `com.android.soundrecorder` | updated | `6.2.9` -> `6.2.15` | -26.9 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.8.5R` -> `7.1.2R` | +6.73 MiB |
| apk | `com.mi.global.bbs` | updated | `5.4.12` -> `5.4.19` | +2.54 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.10-gn` -> `14.30.4-gn` | +9.89 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.17` -> `13.33.20` | +298.5 KiB |
| apk | `com.miui.euicc` | updated | `3.0.8` -> `3.1.5` | +152.8 KiB |
| apk | `com.miui.huanji` | updated | `4.4.1.6` -> `4.5.1.6` | +957.6 KiB |
| apk | `com.miui.notes` | updated | `1.2.6.5` -> `1.3.0.1` | +15.89 MiB |
| apk | `com.miui.videoplayer` | updated | `2025022507(MiVideo-GROM)` -> `2025033101(MiVideo-GROM)` | -342.5 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202504090` -> `16.202505080` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.8.0` -> `16.12.0` | +2.63 MiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.9` -> `3.6.7.12` | +331.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.20` -> `2.4.36` | +8.0 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.43.00` -> `3.44.22` | +152.0 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.6.2.0` -> `36.8.6.0` | +1.70 MiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.12` -> `13.2204.13` | +3.9 KiB |
| apk | `com.xiaomi.smarthome` | updated | `8.11.844` -> `9.10.822` | -680.0 KiB |
| apk | `org.ifaa.aidl.manager` | updated | `1.0.240903` -> `1.0.250217` | 0 B |
| apk | `com.android.camera` | updated | `5.3.001190.1` -> `6.1.000360.0` | +6.91 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `16.25.0` -> `16.41.0` | +3.35 MiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.107` -> `25.01.20.109` | 0 B |
| apk | `com.android.thememanager` | updated | `2.7.4.7-global` -> `2.7.7.18-global` | -29.84 MiB |
| apk | `com.android.updater` | updated | `8.9.2` -> `8.9.3` | -92.6 KiB |
| apk | `com.android.vending` | updated | `44.5.23-31 [0] [PR] 715840561` -> `45.0.21-31 [0] [PR] 728331212` | +1.60 MiB |
| apk | `com.bsp.catchlog` | updated | `1.2.1` -> `1.3.0` | +60.0 KiB |
| apk | `com.google.android.gms` | updated | `24.50.34 (260400-713002902)` -> `25.10.36 (260400-739992411)` | -327.6 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.46.36.ve.arm64` -> `16.13.42.ve.arm64` | +4.05 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-01-01S+` -> `2025-03-01S+` | 0 B |
| apk | `com.google.mainline.adservices` | updated | `2025-01-01T+` -> `2025-03-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2025-01-01S+` -> `2025-03-01S+` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240037` -> `V1-240304` | +46.1 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.43` -> `3.1.0.51` | -11.9 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.22.0` -> `1.0.23.0` | 0 B |
| apk | `com.milink.service` | updated | `16.1.4.0.2502081200` -> `16.1.6.4.2504222021` | +1006.8 KiB |
| apk | `com.miui.accessibility` | updated | `V0.5.3.GL` -> `V0.5.4.GL` | +68.4 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.9.1` -> `3.15.2` | +701.6 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2232.0.0.0-04242032` -> `RELEASE-2237.1.0.0-06151632` | +228.0 KiB |
| apk | `com.miui.backup` | updated | `6.5.3.7-OS2` -> `6.5.5.5-OS2` | -1.48 MiB |
| apk | `com.miui.bugreport` | updated | `16.0.2.8` -> `16.0.2.20` | +180.9 KiB |
| apk | `com.miui.calculator` | updated | `15.3.5` -> `15.3.16` | +128.5 KiB |
| apk | `com.miui.cit` | updated | `1.0.0` -> `1.2.4` | +15.3 KiB |
| apk | `com.miui.cleaner` | updated | `811.1.250220.release` -> `815.1.250530.release` | +88.7 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.25.0` -> `1.12.1.6.27.5` | +80.4 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.5.05` -> `1.12.0.5.26` | 0 B |
| apk | `com.miui.compass` | updated | `16.1.2.0` -> `16.1.7.0` | -8.3 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-4` -> `1.20.2.5-6` | +259.6 KiB |
| apk | `com.miui.gallery` | updated | `3.8.0.13-global` -> `4.2.2.4-global` | -6.08 MiB |
| apk | `com.miui.global.packageinstaller` | updated | `3.2.4` -> `3.4.2` | +1.13 MiB |
| apk | `com.miui.guardprovider` | updated | `2.0.1-20240828.1` -> `2.1.1-20250604.1` | +201.4 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.35.11057-04291033` -> `RELEASE-5.39.40.11284-06131502` | +198 B |
| apk | `com.miui.mediaeditor` | updated | `1.10.0.5-global` -> `1.10.0.8.1-global` | +187.8 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2025013002(MediaViewer-Global-ROM)` -> `v2025053006(MediaViewer-Global-ROM)` | +276.7 KiB |
| apk | `com.miui.miservice` | updated | `15.0.0.5.gb` -> `15.0.0.7.gb` | 0 B |
| apk | `com.miui.mishare.connectivity` | updated | `3.1.4.global` -> `3.7.10.global` | +1.70 MiB |
| apk | `com.miui.misound` | updated | `2.0` -> `15-3.0-2-20250604` | -4.78 MiB |
| apk | `com.miui.miwallpaper` | updated | `4.5.2-ALPHA-04281421` -> `4.6.2-ALPHA-06111043` | +11.3 KiB |
| apk | `com.miui.notification` | updated | `1.1.6.77` -> `1.1.6.99` | -1.07 MiB |
| apk | `com.miui.phrase` | updated | `3.9.9` -> `4.0.7` | +72.6 KiB |
| apk | `com.miui.player` | updated | `9.15.03.033110i` -> `9.17.04.051315i` | -2.40 MiB |
| apk | `com.miui.qr` | updated | `2025_03_12_17_10` -> `2025_05_12_16_27` | 0 B |
| apk | `com.miui.screenrecorder` | updated | `2.14.1.8.0` -> `2.14.3.2.0` | -792.7 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.20-02131755` -> `RELEASE-1.5.2.27-05221454` | -209.7 KiB |
| apk | `com.miui.securitycenter` | updated | `10.7.9-250422.1.1` -> `10.9.4-250619.1.1` | +1.92 MiB |
| apk | `com.miui.securitycore` | updated | `2.2.9-2-250408` -> `2.3.5-2-250610` | -1.10 MiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +128.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.2.6.0.0` -> `15.4.0.1.0` | +153.3 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.6` -> `G-16.0.5.8` | +188.4 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.06` -> `R-24.11.05.08` | +32.0 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.4.1.60` -> `5.5.2.60` | +245.1 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025040814` -> `2.3.2-2025061011` | -120.9 KiB |
| apk | `com.xiaomi.cameratools` | updated | `24.08.22.0` -> `25.02.18.14.0` | +1.54 MiB |
| apk | `com.xiaomi.discover` | updated | `24.12.13.816` -> `25.03.28.832` | +722.2 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.1.124.10` -> `4.2.146.10` | +748.7 KiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.24` -> `global-16.00.35` | +1.17 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.235.447.8176-phone` -> `15.00.0528.01-phone` | +572.6 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.02.18-R` -> `25.05.14-R` | -184 B |
| apk | `com.xiaomi.xmsf` | updated | `6.1.61-G` -> `6.1.90-G` | +4.0 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.3.84.1` -> `16.0.4.28.1` | +2.2 KiB |
| apk | `android` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +293.6 KiB |
| apk | `com.android.managedprovisioning` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone` | updated | `15` -> `15` | +20.0 KiB |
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
| ... | `... and 3 more updated in diff JSON` | - | - | - |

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
| `mi_ext` | 2 | 0 | 23 | 117 | 0 |
| `odm` | 12 | 3 | 103 | 1060 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 11 | 4 | 205 | 1459 | 102 |
| `system` | 2 | 1 | 718 | 3292 | 624 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 14 | 2 | 339 | 2049 | 270 |
| `vendor` | 0 | 0 | 36 | 6005 | 0 |
| `vendor_dlkm` | 0 | 0 | 240 | 10 | 0 |

> Note: 2 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list, packages:updated_md_table`.
