# Firmware Diff: `OS3.0.4.0.WNEMIXM` -> `OS3.0.301.0.WNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| Build Date | 2026-03-11 | 2026-04-22 |
| HyperOS | 3.0 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-02-01 | 2026-03-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 20 functional (40 build-metadata props) |
| VINTF HAL changes | 4 |
| APKs added / removed / updated | +1 / -2 / ~103 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +354 / -67 / ~1943 (14490 unchanged, 1241 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +7 / -0 / ~5 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~4 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~7 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 7 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/aee_aed.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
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
@@ -8,11 +8,12 @@
 ro.product.bootimage.model=missi
 ro.product.bootimage.name=missi
-ro.bootimage.build.date=Wed Mar 11 20:24:52 CST 2026
-ro.bootimage.build.date.utc=1773231892
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys
+ro.product.exaid.supported=false
+ro.bootimage.build.date=Wed Apr 22 20:42:16 CST 2026
+ro.bootimage.build.date.utc=1776861736
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEMIXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.4.0.WNEMIXM
+ro.bootimage.build.version.incremental=OS3.0.301.0.WNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `36da2381c3cb` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `2d2d93f8343f` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `1c7811962c8f` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `14bcf02b6257` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `882644971d3e` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `55ad962a3393` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `e96a89f9ac26` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `c95360a5428b` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `273256b98608` | - |
| `images/crclist.txt` | changed | 577 B | 577 B | 0 B | `516d03390bc7` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `bb70d899ef78` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `f4aee560ae09` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `b752a6d1ddcc` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `0e334278a83d` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `58466a2dcd95` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `6f7f77fdcea4` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `7dcd0a1cd32d` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `2bf6a5893b32` | `84c6ff760_202603111230` -> `84c6ff760_202604221242` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `92a66644bbbd` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `75c1f611f73c` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `1621c4e8d484` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +2.4 KiB | `88bd10d8366a` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `ef63df918fdd` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `652c4a1b2549` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `b97c77c4b48c` | `20260311-123021` -> `20260422-124229` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `99b3378ce0b2` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `e578430d01e6` | - |
| `images/sparsecrclist.txt` | changed | 897 B | 901 B | +4 B | `1d0467d8afce` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `f0b3cb512ac5` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `478ade574b73` | - |
| `images/super.img` | changed | 8.14 GiB | 8.20 GiB | +65.02 MiB | `d54d38fe4ab0` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `ddc6ce924a8c` | - |
| `images/userdata.img` | changed | 1.60 GiB | 1.60 GiB | 0 B | `b1610fbf7da0` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `c0ed3e0cacb0` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `0e432c6d5b26` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `c0260f2dd5b6` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `4c5838785ca8` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `69dae2758beb` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `a0dbd18f0bee` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x1f839583
-init_boot_a 0x9133bf4b
-mcupm_a 0xb4d492
-mcf_ota_a 0x7f1475c7
-gz_a 0x760f7ae
-spmfw_a 0x89149303
-mvpu_algo_a 0xc7b7aaf1
-pi_img_a 0x2a6a84b8
-connsys_bt_a 0x6b399035
-connsys_gnss_a 0x216c8610
-vbmeta_vendor_a 0x42d65a78
-connsys_wifi_a 0xd6dffadd
-preloader2 0x67534961
-dtbo_a 0xbd072e3b
-gpueb_a 0x8a18718e
-vbmeta_a 0xe5b34d8e
-scp_a 0x44887797
-boot_a 0xc8f944bf
-preloader1 0x67534961
-lk_a 0xd17adde5
-ccu_a 0x48c42b4
-vcp_a 0xa4f2ffd1
-apusys_a 0x9b6b612b
-dpm_a 0x67e8ec3a
-sspm_a 0x33a0be68
-tee_a 0x5c2a7054
-vbmeta_system_a 0x25758225
-logo_a 0xba053040
+vendor_boot_a 0xf58c8ffd
+init_boot_a 0xa2c0323b
+mcupm_a 0x6879704f
+mcf_ota_a 0xded0dc63
+gz_a 0x366050a
+spmfw_a 0x3d2bb4d
+mvpu_algo_a 0xdf297b45
+pi_img_a 0x14383fc8
+connsys_bt_a 0x134631ee
+connsys_gnss_a 0x662c2f9c
+vbmeta_vendor_a 0xbfc84763
+connsys_wifi_a 0x96d25c95
+preloader2 0x4dc42aa7
+dtbo_a 0x4016c2e6
+gpueb_a 0x8bb62016
+vbmeta_a 0x9d4cc829
+scp_a 0x5ce42867
+boot_a 0x3c35639f
+preloader1 0x4dc42aa7
+lk_a 0x33d1a47e
+ccu_a 0x3b23ce
+vcp_a 0x428968bd
+apusys_a 0xde8f5954
+dpm_a 0x3daa0392
+sspm_a 0xf5569696
+tee_a 0xb4b2052a
+vbmeta_system_a 0x7fcc372b
+logo_a 0x841a2804
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x72b6ca20 0x10ad5a47 0x1a17e858 0xa2720832 0xefa94e06 0xa981c9e6 0xe1e333f 0xb51caa7c 0x6ab06726 0x3be4698 0x9da58378 0x5b51ef74 0x787d295 0xe294b16 0xe800cbe1 0xf4372918 0x8510c8e 0x55ef6af 0x8d342d6 0xb5ffbc5d 0x6bc6d636 0xa77bed97 0x59f1ce36 0x18f10672 0x9f2efcf6 0x5d7f8711 0x6b2f2469 0x98546a1c 0x97471536 0xa88ba621 0x116b4aed 0xc86053e3 0x80c2a0af 0xf562f729 0x3b8177c1 0xe69a5a1f 0xcbd3ec1d 0xc9e3fec1 0xc59f5ee3 0x9cd67c5e 0x2266fa23 0x87ced4bd 0xaf6d45f5 0x1e047e64 0xb719b199 0xf996c642 0x324abea7 0xaff4e200 0x614d044c 0xa5b344c1 0x3d58070f 0xcd1b49b0 0x1aa1956f 0x38ed4db 0x89f78279 0xf1043495 0xa8ac14fe 0x2561a3cc 0x9c462eca 0x22e714c9 0xb91583da 0x4e46c04b 0x4bda465e 0x222d11ab 0xd2a9bcdc 0x10cc5a10
-userdata 13 0x897253cd 0x3f85a3c6 0xc9afebcf 0xca9e2357 0xdcef4d63 0x205c4e5a 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x95f9b404 0x693e56d7
+super 66 0xc8976507 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0x6425d07e 0x8d5c6908 0x73e69516 0xf79ef9fb 0x4efab01a 0xdce50a59 0x74b39745 0x55a1e9f0 0xaf970b30 0x75fdbaa7 0xf876592e 0x6e868df4 0xc2f4bfde 0xb74effb4 0xbcd9efca 0x25e44f5c 0x5c31c92a 0x1ddcecd 0xed8ffd78 0xf3721877 0x40e3ec76 0x6579742a 0x391f4785 0x984e5594 0x49c7e03f 0xfe6add9b 0xdc54ce95 0x8be1a053 0xbe26daf2 0x72af6746 0xf55b01fc 0xf301f602 0x44d84b9c 0xc76dd1aa 0xbe609a06 0xc8704315 0x3ec94cc6 0xd358ace6 0x663e9c6e 0xd3768b67 0x23602a00 0xeb7baaa 0x7689e2fd 0x340b55e5 0x9d1c8f45 0xfc69a82a 0xee029be4 0x4efc5c5a 0xfb417bba 0x5f2bfb62 0xa58f3c3 0x54f7d9a 0xd212239e 0x80ec70bb 0x6cb43a25 0x214f484f 0x71f9d502 0x3693c8ca 0x9f807f57 0xa57bdc5a
+userdata 13 0xb15dfc40 0x3f85a3c6 0xc9afebcf 0xca9e2357 0xdcef4d63 0x205c4e5a 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x95f9b404 0x693e56d7
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 862.91 MiB | 884.49 MiB | +21.58 MiB | 256 -> 269 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.48 MiB | +16.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.15 GiB | 3.16 GiB | +14.20 MiB | 1844 -> 1843 |
| `system` | `main_a` | resized | 832.29 MiB | 838.84 MiB | +6.55 MiB | 4137 -> 4220 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.83 MiB | 903.61 MiB | +22.78 MiB | 2698 -> 2889 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +20.0 KiB | 6055 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | -4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | changed | `3` | `4` |
| `mi_ext` | `ro.ai.os.version.name` | changed | `OS3.0` | `OS3.1` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `mi_ext` | `ro.mi.xms.version.incremental` | added | - | `C07` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `17` | `18` |
| `product` | `persist.sys.turbosched.local.coreApp.enable` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.coreAppTop20.enable` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.csprotect.enable` | added | - | `6` |
| `product` | `persist.sys.turbosched.local.enable_v2` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.feature_list` | added | - | `wakeup` |
| `product` | `persist.sys.turbosched.local.policy_list` | added | - | `link,priority` |
| `product` | `persist.sys.turbosched.local.viptask.balance.enable` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202510_FRC` | `16_202512` |
| `product` | `vendor.zram.disable` | added | - | `1` |
| `system` | `ro.build.version.security_patch` | changed | `2026-02-01` | `2026-03-01` |
| `system` | `ro.mediatek.version.branch` | changed | `alps-mp-b0.mssi1.tc8sp2` | `alps-mp-b0.mssi1.tc8sp3` |
| `system` | `ro.mediatek.version.release` | changed | `alps-mp-b0.mp1.tc8sp2-V1` | `alps-mp-b0.mp1.tc8sp3-V1` |
| `system` | `ro.miui.audio.policy.engine.odm` | added | - | `true` |
| `system` | `ro.radio.device_type` | removed | `1` | - |
| `system_ext` | `ro.miui.ui.font.mi_fonts_customization_xml` | added | - | `/product/etc/mi_fonts_customization.xml` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Mar 11 12:23:29 UTC 2026` | `Wed Apr 22 12:37:26 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1773231809` | `1776861446` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Mar 11 12:23:29 UTC 2026` | `Wed Apr 22 12:37:26 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1773231809` | `1776861446` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `product` | `ro.build.version.incremental` | - | `OS3.0.301.0.WNEMIXM` |
| `product` | `ro.product.build.date` | `Wed Mar 11 20:25:11 CST 2026` | `Wed Apr 22 20:43:13 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1773231911` | `1776861793` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `system` | `ro.build.date` | `Wed Mar 11 20:24:52 CST 2026` | `Wed Apr 22 20:42:16 CST 2026` |
| `system` | `ro.build.date.utc` | `1773231892` | `1776861736` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.4.0.WNEMIXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.301.0.WNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-584908-vmv06-4z76g-k60z5` | `pangu-build-component-system-560201-78j1n-8kl9j-32143` |
| `system` | `ro.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `system` | `ro.system.build.date` | `Wed Mar 11 20:24:52 CST 2026` | `Wed Apr 22 20:42:16 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1773231892` | `1776861736` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Mar 11 12:23:29 UTC 2026` | `Wed Apr 22 12:37:26 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1773231809` | `1776861446` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Mar 11 20:24:52 CST 2026` | `Wed Apr 22 20:42:16 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1773231892` | `1776861736` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Mar 11 12:23:29 UTC 2026` | `Wed Apr 22 12:37:26 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1773231809` | `1776861446` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Mar 11 12:23:29 UTC 2026` | `Wed Apr 22 12:37:26 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1773231809` | `1776861446` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.4.0.WNEMIXM` | `OS3.0.301.0.WNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNEMIXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.dolby.dvs` (format=hidl;transport=;versions=1.0,1.1;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.apuware.aiste` (format=aidl;transport=;versions=;fqnames=)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mbrain` (`format=aidl;transport=;versions=1,2,3,5,6;fqnames=` -> `format=aidl;transport=;versions=1,2,3,5,6,7;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mmlpq` (`format=aidl;transport=;versions=2-4;fqnames=` -> `format=aidl;transport=;versions=2-5;fqnames=`)
- System features: +1 / -0 (+`com.google.android.feature.CONTEXTUAL_SEARCH_LIVE_TRANSLATE`)
- Init `.rc` & `fstab`: +4 / -0 / ~11 files
- SELinux policy: types +30/-2, attributes +8/-2, allow rules 24445 -> 24832 (+387), contexts +45/-4

<details>
<summary>Init `.rc` & `fstab` details (+4 / -0 / ~11)</summary>

- Added: `system/system/etc/init/graphicsengine.rc`
- Added: `system_ext/etc/init.offline.log.mtk.rc`
- Added: `system_ext/etc/init/init.hyos_spawner.rc`
- Added: `system_ext/etc/init/init.offline.log.mtk.rc`

**`system/system/etc/init/atrace.rc`**

```diff
--- a/system/system/etc/init/atrace.rc
+++ b/system/system/etc/init/atrace.rc
@@ -481,4 +481,5 @@
 # MIUI ADD: Performance_PerformanceEnhance
 on property:persist.traced.enable=1 && property:persist.debug.atrace_mtk.enable=1
+    chmod 0666 /sys/kernel/tracing/events/metis/metis_vip_task_flag/enable
     chmod 0666 /sys/kernel/tracing/events/ged/gpu_frequency_mtk/enable
     chmod 0666 /sys/kernel/tracing/events/sched/sched_migrate_task/enable
```

**`system/system/etc/init/audioserver.rc`**

```diff
--- a/system/system/etc/init/audioserver.rc
+++ b/system/system/etc/init/audioserver.rc
@@ -13,5 +13,8 @@
     rlimit rtprio 10 10
     ioprio rt 4
-    task_profiles ProcessCapacityHigh HighPerformance
+# MIUI ADD: Performance_PerformanceEnhance
+    # task_profiles ProcessCapacityHigh HighPerformance
+    task_profiles ProcessCapacityHigh AudioPerformance
+# END Performance_PerformanceEnhance
     onrestart restart vendor.audio-hal
     onrestart restart vendor.audio-hal-aidl
```

**`system/system/etc/init/hw/init.rc`**

```diff
--- a/system/system/etc/init/hw/init.rc
+++ b/system/system/etc/init/hw/init.rc
@@ -133,4 +133,5 @@
     write /dev/memcg/protected-app/memory.anno_writeback_protected 1
     write /dev/memcg/protected-app/memory.anno_writeback_control 1
+    write /dev/memcg/mimd/critical1/memory.anno_writeback_protected 1
 # END Performance_MemoryEnhance
 
@@ -234,4 +235,30 @@
     chmod 0664 /dev/cpuctl/camera-daemon/cgroup.procs
 
+    # MIUI ADD: Performance_PerformanceEnhance
+    # Create sched cgroup for display processes
+    mkdir /dev/cpuctl/display
+    chown system system /dev/cpuctl/display
+    chown system system /dev/cpuctl/display/tasks
+    chown system system /dev/cpuctl/display/cgroup.procs
+    chmod 0664 /dev/cpuctl/display/tasks
+    chmod 0664 /dev/cpuctl/display/cgroup.procs
+
+    # Create sched cgroup for audio processes
+    mkdir /dev/cpuctl/audio
+    chown system system /dev/cpuctl/audio
+    chown system system /dev/cpuctl/audio/tasks
+    chown system system /dev/cpuctl/audio/cgroup.procs
+    chmod 0664 /dev/cpuctl/audio/tasks
+    chmod 0664 /dev/cpuctl/audio/cgroup.procs
+
+    # Create sched cgroup for touch processes
+    mkdir /dev/cpuctl/touch
+    chown system system /dev/cpuctl/touch
+    chown system system /dev/cpuctl/touch/tasks
+    chown system system /dev/cpuctl/touch/cgroup.procs
+    chmod 0664 /dev/cpuctl/touch/tasks
+    chmod 0664 /dev/cpuctl/touch/cgroup.procs
+    # END Performance_PerformanceEnhance
+
     # Create blkio group and apply initial settings.
     # This feature needs kernel to support it, and the
@@ -254,4 +281,8 @@
     write /dev/blkio/background/blkio.group_idle 0
     write /dev/blkio/background/blkio.prio.class restrict-to-be
+
+    # MIUI ADD: Init_DecoupledSprd
+# Xiaomi init.rc for MTK platform
+    # END Init_DecoupledSprd
 
     restorecon_recursive /mnt
@@ -631,5 +662,4 @@
 on perf_pin_init && property:persist.sys.systemui.compress=on
     trigger perf_pin_overlay
-
 on perf_pin_overlay
     mkdir /mnt/perf_pin
@@ -667,4 +697,6 @@
     chown system system /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_partial_on
     chmod 0664 /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_partial_on
+    chown system system /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_second
+    chmod 0664 /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_second
     # END Power_BatteryEnhance
 
@@ -1371,4 +1403,12 @@
     chmod 0664 /dev/memcg/memory.xswapd.stop_swap
     chown root system /sys/kernel/mi_mempool/general_stat_info
+    chown root system /sys/kernel/mm/mthp_compact/enabled
+    chmod 0664 /sys/kernel/mm/mthp_compact/enabled
+    chown root system /sys/kernel/mm/mthp_compact/busy_threshold
+    chmod 0664 /sys/kernel/mm/mthp_compact/busy_threshold
+    chown root system /sys/kernel/mm/mthp_compact/low_threshold
+    chmod 0664 /sys/kernel/mm/mthp_compact/low_threshold
+    chown root system /sys/kernel/mm/mthp_compact/ratio
+    chmod 0664 /sys/kernel/mm/mthp_compact/ratio
     # END Performance_MemoryEnhance
 
@@ -1591,4 +1631,14 @@
     shutdown critical
 
+service console /system/bin/sh
+    class core
+    console
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/logd.rc`**

```diff
--- a/system/system/etc/init/logd.rc
+++ b/system/system/etc/init/logd.rc
@@ -5,4 +5,7 @@
     file /proc/kmsg r
     file /dev/kmsg w
+    # MIUI ADD: Stability_DecoupledSprd
+    file /dev/ylog_buffer w
+    # END Stability_DecoupledSprd
     user logd
     group logd system package_info readproc
@@ -32,4 +35,8 @@
     chown logd logd /dev/event-log-tags
     chmod 0644 /dev/event-log-tags
+    # MIUI ADD: Stability_DecoupledSprd
+    chown system logd /dev/ylog_buffer
+    chmod 0660 /dev/ylog_buffer
+    # END Stability_DecoupledSprd
 
 on property:sys.boot_completed=1
```

**`system/system/etc/init/servicemanager.rc`**

```diff
--- a/system/system/etc/init/servicemanager.rc
+++ b/system/system/etc/init/servicemanager.rc
@@ -12,4 +12,7 @@
     onrestart restart audioserver
     onrestart restart gatekeeperd
+    # MIUI ADD: Performance_DecoupledSprd
+    onrestart restart vold
+    # END Performance_DecoupledSprd
     onrestart class_restart --only-enabled main
     onrestart class_restart --only-enabled hal
```

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -7,5 +7,8 @@
     capabilities SYS_NICE
     onrestart restart --only-if-running zygote
-    task_profiles HighPerformance
+    # MIUI ADD: Performance_PerformanceEnhance
+    # task_profiles HighPerformance
+    task_profiles DisplayPerformance
+    # END Performance_PerformanceEnhance
     # MIUI ADD: Performance_UnfairMem
     writepid /proc/mi_mem_engine/sf_pid
```

**`system/system/etc/init/update_engine.rc`**

```diff
--- a/system/system/etc/init/update_engine.rc
+++ b/system/system/etc/init/update_engine.rc
@@ -3,5 +3,12 @@
     class late_start
     user root
+# MIUI ADD: Build_DecoupledSprd
+#    group root system wakelock inet cache media_rw everybody audio
+# Xiaomi update_engine.rc for not SPRD platform
+
+# MIUI MOD: Build_DecoupledSprd
     group root system wakelock inet cache media_rw
+# END Build_DecoupledSprd
+# END Build_DecoupledSprd
     task_profiles OtaProfiles
     disabled
```

**`system_ext/etc/init/init.miui.cameraopt.rc`**

```diff
--- a/system_ext/etc/init/init.miui.cameraopt.rc
+++ b/system_ext/etc/init/init.miui.cameraopt.rc
@@ -153,4 +153,5 @@
     chown system system /sys/kernel/mi_mempool/enable_cam_provider
     chown system system /sys/kernel/mi_mempool/pool_size
+    chown system system /sys/kernel/reserve_pool/cam_reserved_pages
     chown system system /sys/module/xr_heaps/parameters/system_pool_low_mark
     chown system system /sys/module/xr_heaps/parameters/system_pool_fill_mark
@@ -161,4 +162,5 @@
     chmod 0660 /sys/kernel/mi_mempool/enable_cam_provider
     chmod 0660 /sys/kernel/mi_mempool/pool_size
+    chmod 0660 /sys/kernel/reserve_pool/cam_reserved_pages
     chmod 0660 /sys/module/xr_heaps/parameters/system_pool_fill_mark
     chmod 0660 /sys/module/xr_heaps/parameters/system_pool_low_mark
```

**`system_ext/etc/init/init.miui.ext.rc`**

```diff
--- a/system_ext/etc/init/init.miui.ext.rc
+++ b/system_ext/etc/init/init.miui.ext.rc
@@ -32,4 +32,6 @@
     mkdir /dev/memcg/protect_memcg_2 0750 system system
     mkdir /dev/memcg/protect_memcg_3 0750 system system
+
+on  zygote-start
     chown system system /dev/memcg/protect_memcg_1/memory.mctrl.level
     chown system system /dev/memcg/protect_memcg_1/memory.mctrl.max
@@ -109,9 +111,11 @@
 on post-fs-data
     mkdir /data/misc/lut 0770 system system
-    restorecon_recursive /data/misc/lut
     copy /product/etc/lut/lutForPrimeShaderCache.txt /data/misc/lut/lutForPrimeShaderCache.txt
     chown system system /data/misc/lut/lutForPrimeShaderCache.txt
     chmod 0660 /data/misc/lut/lutForPrimeShaderCache.txt
-    restorecon /data/misc/lut/lutForPrimeShaderCache.txt
+    copy /product/etc/lut/SfPqSetting.bin /data/misc/lut/SfPqSetting.bin
+    chown system system /data/misc/lut/SfPqSetting.bin
+    chmod 0660 /data/misc/lut/SfPqSetting.bin
+    restorecon_recursive /data/misc/lut
 # END SF_MIUIRenderEngine
 
@@ -159,7 +163,9 @@
     disabled
 
+on post-fs-data
+   start stability_setup
+
 on post-fs
-   start stability_setup
-   start  mqsasd
+    start  mqsasd
 
 on post-fs && property:ro.debuggable=1 && property:ro.bionic.arch=arm64
@@ -200,16 +206,21 @@
     # create hyperlogmanager dir
     mkdir /data/miuilog/hyperlogmanager 0775 system system
+    # create window dir
+    mkdir /data/miuilog/window 0775 system system
+    mkdir /data/miuilog/window/pftrace 0775 system system
     # Setup /data/extm as per_boot directory
     exec - system system -- /bin/rm -rf /data/extm
     mkdir /data/extm 2770 root system encryption=Require key=per_boot_ref
     restorecon_recursive /data/extm
-    mkdir /data/system/surfaceflinger 0775 system system
-    chown system system /data/system/surfaceflinger
-    chmod 0775 /data/system/surfaceflinger
-    restorecon /data/system/surfaceflinger
-    mkdir /data/system/surfaceflinger/pipelinecache 0775 system system
-    chown system system /data/system/surfaceflinger/pipelinecache
-    chmod 0775 /data/system/surfaceflinger/pipelinecache
-    restorecon /data/system/surfaceflinger/pipelinecache
+# MIUI ADD: SF_EnhanceVkPipelineCache
+    mkdir /data/system/graphicsengine 0775 system system
+    chown system system /data/system/graphicsengine
+    chmod 0775 /data/system/graphicsengine
+    restorecon /data/system/graphicsengine
+    mkdir /data/system/graphicsengine/pipelinecache 0775 system system
+    chown system system /data/system/graphicsengine/pipelinecache
+    chmod 0775 /data/system/graphicsengine/pipelinecache
+    restorecon /data/system/graphicsengine/pipelinecache
+# END SF_EnhanceVkPipelineCache
 
 # system_perf_init: after load_persist_props_action && before zygote-start
```

**`system_ext/etc/init/init.nativedebug.rc`**

```diff
--- a/system_ext/etc/init/init.nativedebug.rc
+++ b/system_ext/etc/init/init.nativedebug.rc
@@ -18,5 +18,5 @@
 
 on property:sys.miui.ndcd=off
-    write /proc/sys/kernel/core_pattern "/dev/null"
+    write /proc/sys/kernel/core_pattern "|/bin/false"
 
 
@@ -28,3 +28,3 @@
 
 on property:sys.miui.gki_ndcd=off
-    write /proc/sys/kernel/core_pattern "/dev/null"
+    write /proc/sys/kernel/core_pattern "|/bin/false"
```

**`system_ext/etc/init/init.xiaomi.cammsger.rc`**

```diff
--- a/system_ext/etc/init/init.xiaomi.cammsger.rc
+++ b/system_ext/etc/init/init.xiaomi.cammsger.rc
@@ -44,4 +44,5 @@
     chmod 0664 /dev/cpuctl/camera-inhibit/limit_group3/tasks
 
+
 on property:sys.camera.bgcpushare_factor=*
     write /dev/cpuctl/background/cpu.shares ${sys.camera.bgcpushare_factor}
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -2 / ~106)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miuix.editor` | added (moved from `system_ext`) | `16` | +6.00 MiB |
| apk | `com.android.messaging` | removed | `1.0.001` | -10.04 MiB |
| apk | `com.miuix.editor` | removed (moved to `product`) | `16` | -6.00 MiB |
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +2.35 MiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | +20.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | +140.0 KiB |
| apk | `cn.wps.xiaomi.abroad.lite` | updated | `2.6.6` -> `2.6.9` | +3.83 MiB |
| apk | `com.android.contacts` | updated | `17.20.10.33` -> `17.20.10.36` | +16.1 KiB |
| apk | `com.android.incallui` | updated | `5.0.1.164` -> `31.01.02` | +32.1 KiB |
| apk | `com.android.mms` | updated | `17.0.1.42-gl` -> `17.0.1.46-gl` | -227.6 KiB |
| apk | `com.android.soundrecorder` | updated | `7.8.3` -> `7.8.6` | +397.6 KiB |
| apk | `com.mi.appfinder` | updated | `1.5.9` -> `1.5.11` | +1.27 MiB |
| apk | `com.miui.yellowpage` | updated | `23.0.260108` -> `23.0.260309` | +44.0 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.250708` -> `2.0.250811` | +4.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.85` -> `2.4.92` | -352 B |
| apk | `com.xiaomi.mipicks` | updated | `602-11.2.3.1` -> `602-12.4.5.1` | -810.0 KiB |
| apk | `android.auto_generated_characteristics_rro` | updated | `16` -> `16` | +157.5 KiB |
| apk | `com.android.camera` | updated | `6.4.000290.3` -> `6.4.000420.1` | +140.2 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | +8.1 KiB |
| apk | `com.android.hotwordenrollment.okgoogle` | updated | `16` -> `16` | 0 B |
| apk | `com.android.hotwordenrollment.xgoogle` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | +119.6 KiB |
| apk | `com.android.phone.auto_generated_characteristics_rro` | updated | `16` -> `16` | +8.2 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.android.updater` | updated | `9.1.7` -> `9.3.1` | +406.7 KiB |
| apk | `com.android.vending` | updated | `48.1.28-31 [0] [PR] 811267161` -> `48.9.30-31 [0] [PR] 834517506` | +2.94 MiB |
| apk | `com.google.android.apps.photos` | updated | `7.47.0.810631069` -> `7.59.0.856624550` | +4.32 MiB |
| apk | `com.google.android.marvin.talkback` | updated | `16.1.0.808839780` -> `16.2.0.855052621` | +2.25 MiB |
| apk | `com.google.android.overlay.gmsconfig.common` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.551000-stub` -> `1.2.558700-stub` | +162.0 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.67` -> `3.1.0.70` | +40.8 KiB |
| apk | `com.milink.service` | updated | `17.1.3.1.2602042107-global` -> `17.2.0.3.2602061927-global` | +17.6 KiB |
| apk | `com.miui.aod` | updated | `DEV-2326.0.0.1-02111209` -> `DEV-2328.0.0.1-03112240` | +28.3 KiB |
| apk | `com.miui.cit` | updated | `1.6.2` -> `1.6.6` | +21.1 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-7` -> `1.20.2.5-8` | 0 B |
| apk | `com.miui.gallery` | updated | `4.3.1.5-global` -> `4.3.1.9-global` | -4.2 KiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.05.2237-03101447` -> `RELEASE-6.01.05.2258-03201802` | +4.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `2.1.0.6-global` -> `2.3.0.5-global` | +15.32 MiB |
| apk | `com.miui.mishare.connectivity` | updated | `4.11.2.global` -> `4.13.2.global` | +260.1 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20260202` -> `15-3.2-3-20260312` | +2.7 KiB |
| apk | `com.miui.msa.global` | updated | `2026.02.26.00-release` -> `2026.03.13.00-release` | +368.0 KiB |
| apk | `com.miui.notification` | updated | `2.1.0.35.0` -> `2.1.0.68.0` | +72.9 KiB |
| apk | `com.miui.qr` | updated | `2025_11_04_10_42` -> `2026_03_20_12_30` | +4.0 KiB |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.10.0` -> `4.15.3.0.0` | +56.1 KiB |
| apk | `com.miui.securitycenter` | updated | `12.4.0-260309.1.1` -> `12.4.5-260310.1.1` | +574.6 KiB |
| apk | `com.miui.settings.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.10.1.60` -> `5.11.2.60` | +224.8 KiB |
| apk | `com.xiaomi.aicr` | updated | `3.16.6` -> `3.16.8` | -87 B |
| apk | `com.xiaomi.cameratools` | updated | `25.09.04.13.0` -> `25.11.27.11.0` | -1.4 KiB |
| apk | `com.xiaomi.continuity.sdkapp` | updated | `5.0.136.10.0625201` -> `5.1.135.10.1207192` | +311.0 KiB |
| apk | `com.xiaomi.mirror` | updated | `17.00.72-25.12.04.global` -> `17.01.13-02.28.global` | +452.5 KiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.250903` -> `1.2.251216` | -467 B |
| apk | `miui.systemui.plugin` | updated | `17.0.3.80.0` -> `17.1.4.22.0` | +1.19 MiB |
| apk | `android` | updated | `16` -> `16` | +161.6 KiB |
| apk | `com.android.apps.tag` | updated | `1.1` -> `1.1` | 0 B |
| apk | `com.android.bips` | updated | `16` -> `16` | -12.0 KiB |
| apk | `com.android.carrierdefaultapp` | updated | `16` -> `16` | 0 B |
| apk | `com.android.htmlviewer` | updated | `16` -> `16` | +1.22 MiB |
| apk | `com.android.mtp` | updated | `16` -> `16` | 0 B |
| apk | `com.android.phone` | updated | `16` -> `16` | +548.6 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.downloads` | updated | `25.02.07.108` -> `25.11.20.101` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.providers.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.telephony` | updated | `16` -> `16` | 0 B |
| apk | `com.android.se` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | +24.0 KiB |
| apk | `com.android.shell` | updated | `16` -> `16` | 0 B |
| apk | `com.android.soundpicker` | updated | `16` -> `16` | 0 B |
| apk | `com.android.stk` | updated | `16` -> `16` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.packageinstaller` | updated | `16-13928101` -> `16-14547281` | -507.0 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +12.1 KiB |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +1.70 MiB |
| apk | `com.android.printspooler` | updated | `16` -> `16` | +40 B |
| apk | `com.android.provision` | updated | `16` -> `16` | +42.8 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.android.settings` | updated | `16` -> `16` | +12.61 MiB |
| apk | `com.android.storagemanager` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `20250121.0` -> `16.03.251211.r` | +2.60 MiB |
| apk | `com.debug.loggerui` | updated | `6.2.0` -> `6.2.0` | +12.2 KiB |
| apk | `com.google.android.setupwizard` | updated | `236.808841380` -> `236.827749626` | -1.4 KiB |
| apk | `com.lbe.security.miui` | updated | `1.9.0` -> `1.9.2` | +316.7 KiB |
| apk | `com.mediatek.engineermode` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.ims` | updated | `16` -> `16` | +4.0 KiB |
| apk | `com.mediatek.lbs.em2.ui` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.location.lppe.main` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.ygps` | updated | `1.1` -> `1.1` | 0 B |
| apk | `com.miui.audiomonitor` | updated | `16.3.2` -> `16.3.2` | +24.0 KiB |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.2.2` | -315.9 KiB |
| apk | `com.miui.misightservice` | updated | `0.9.5` -> `0.9.5` | +4.0 KiB |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | -1.16 MiB |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | +32.7 KiB |
| apk | `com.miui.system` | updated | `1.15.0.0` -> `1.15.0.0` | 0 B |
| apk | `com.miui.vsimcore` | updated | `1.1.0` -> `1.1.1` | -12.0 KiB |
| apk | `com.novatek.novavis` | updated | `16` -> `16` | 0 B |
| apk | `com.wdstechnology.android.kryten` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `16` -> `16` | +768.6 KiB |
| apk | `com.xiaomi.cameramind` | updated | `1.0.0` -> `1.0.0` | +48.0 KiB |
| apk | `com.xiaomi.finddevice` | updated | `20.0.2` -> `20.0.5` | +292.0 KiB |
| apk | `com.xiaomi.hypercomm` | updated | `15.0.0` -> `15.0.0` | +56.0 KiB |
| apk | `com.xiaomi.micloud.sdk` | updated | `2.0.0.0` -> `2.0.0.0` | +8.0 KiB |
| apk | `com.xiaomi.mtb` | updated | `16` -> `16` | +8.1 KiB |
| apk | `com.xiaomi.phone` | updated | `15.0.2` -> `15.0.2` | 0 B |
| apk | `com.xiaomi.touchservice` | updated | `16` -> `16` | +12.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+229 / -15 / 33 DT_NEEDED changed, 196 symbol ABI changed, 330 rebuilt)</summary>

- Added `system/system/bin/graphicsengine` (aarch64)
- Added `system/system/lib/libandroid_log_sys.dylib.so` (arm)
- Added `system/system/lib/libanyhow.dylib.so` (arm)
- Added `system/system/lib/libbitflags.dylib.so` (arm)
- Added `system/system/lib/libbytes.dylib.so` (arm)
- Added `system/system/lib/libcesu8.dylib.so` (arm)
- Added `system/system/lib/libcfg_if.dylib.so` (arm)
- Added `system/system/lib/libcombine.dylib.so` (arm)
- Added `system/system/lib/libcutils_bindgen.dylib.so` (arm)
- Added `system/system/lib/libcxx.dylib.so` (arm)
- Added `system/system/lib/libdolbyproxyandroid.so` (arm)
- Added `system/system/lib/libdolbyui.so` (arm)
- Added `system/system/lib/libjni.dylib.so` (arm)
- Added `system/system/lib/libjni_sys.dylib.so` (arm)
- Added `system/system/lib/liblazy_static.dylib.so` (arm)
- Added `system/system/lib/liblibc.dylib.so` (arm)
- Added `system/system/lib/liblog_rust.dylib.so` (arm)
- Added `system/system/lib/libmemchr.dylib.so` (arm)
- Added `system/system/lib/libmemoffset.dylib.so` (arm)
- Added `system/system/lib/libnix.dylib.so` (arm)
- Added `system/system/lib/libonce_cell.dylib.so` (arm)
- Added `system/system/lib/librustutils.dylib.so` (arm)
- Added `system/system/lib/libserde.dylib.so` (arm)
- Added `system/system/lib/libstd.dylib.so` (arm)
- Added `system/system/lib/libsystem_properties_bindgen_sys.dylib.so` (arm)
- Added `system/system/lib/libthiserror.dylib.so` (arm)
- Added `system/system/lib/libxml_rust.dylib.so` (arm)
- Added `system/system/lib64/libatomic_rust.dylib.so` (aarch64)
- Added `system/system/lib64/libatrace_rust.dylib.so` (aarch64)
- Added `system/system/lib64/libatrace_tracing_subscriber.dylib.so` (aarch64)
- Added `system/system/lib64/libbinder_tokio_rs.dylib.so` (aarch64)
- Added `system/system/lib64/libbytemuck.dylib.so` (aarch64)
- Added `system/system/lib64/libbyteorder.dylib.so` (aarch64)
- Added `system/system/lib64/libcrc32fast.dylib.so` (aarch64)
- Added `system/system/lib64/libcrossbeam_deque.dylib.so` (aarch64)
- Added `system/system/lib64/libcrossbeam_epoch.dylib.so` (aarch64)
- Added `system/system/lib64/libcrossbeam_utils.dylib.so` (aarch64)
- Added `system/system/lib64/libcutils_trace_bindgen.dylib.so` (aarch64)
- Added `system/system/lib64/libdolbyproxyandroid.so` (aarch64)
- Added `system/system/lib64/libdolbyui.so` (aarch64)
- Added `system/system/lib64/libeither.dylib.so` (aarch64)
- Added `system/system/lib64/libequivalent.dylib.so` (aarch64)
- Added `system/system/lib64/libflate2.dylib.so` (aarch64)
- Added `system/system/lib64/libfoldhash.dylib.so` (aarch64)
- Added `system/system/lib64/libform_urlencoded.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures_channel.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures_core.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures_executor.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures_io.dylib.so` (aarch64)
- ... and 179 more added binaries in diff JSON
- Removed `product/lib/libc++.so` (arm)
- Removed `product/lib/libframesequence.so` (arm)
- Removed `product/lib/libgiftranscode.so` (arm)
- Removed `product/lib64/libc++.so` (aarch64)
- Removed `product/lib64/libframesequence.so` (aarch64)
- Removed `product/lib64/libgiftranscode.so` (aarch64)
- Removed `system_ext/lib/libbtAMapSDK_MAP_v10.so` (arm)
- Removed `system_ext/lib/libfsmgrimpl.so` (arm)
- Removed `system_ext/lib/libtouch_ll.so` (arm)
- Removed `system_ext/lib/libtouch_ll_share.so` (arm)
- Removed `system_ext/lib/vendor.mediatek.hardware.touchll@1.0.so` (arm)
- Removed `system_ext/lib64/libfsmgrimpl.so` (aarch64)
- Removed `system_ext/lib64/libtouch_ll.so` (aarch64)
- Removed `system_ext/lib64/libtouch_ll_share.so` (aarch64)
- Removed `system_ext/lib64/vendor.mediatek.hardware.touchll@1.0.so` (aarch64)
- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +libcom.xiaomi.ionutils.so
- Dependencies changed `system/system/bin/audioserver`: +libskuparser_cpp.so; -libxlog.so
- Dependencies changed `system/system/bin/keystore2`: +libmisight.so
- Dependencies changed `system/system/bin/lmkd`: +libskuparser_cpp.so
- Dependencies changed `system/system/bin/surfaceflinger`: +android.hardware.power-V6-ndk.so,android.hardware.power@1.0.so,android.hardware.power@1.2.so,android.hardware.power@1.3.so,libdolbyeffect.so,libdolbyui.so
- Dependencies changed `system/system/bin/tinycap`: +libcutils.so
- Dependencies changed `system/system/bin/tinyplay`: +libcutils.so
- Dependencies changed `system/system/lib/libandroid.so`: +libbase.so,libselinux.so
- Dependencies changed `system/system/lib/libaudioclient.so`: +libskuparser_cpp.so
- Dependencies changed `system/system/lib/libaudioflinger.so`: +libskuparser_cpp.so; -libxlog.so
- Dependencies changed `system/system/lib/libaudioflinger_fastpath.so`: +libbinder.so,libmisight.so,libskuparser_cpp.so
- Dependencies changed `system/system/lib/libstagefright.so`: +libskuparser_cpp.so
- Dependencies changed `system/system/lib64/libandroid.so`: +libbase.so,libselinux.so
- Dependencies changed `system/system/lib64/libaudioclient.so`: +libskuparser_cpp.so
- Dependencies changed `system/system/lib64/libaudioflinger.so`: +libskuparser_cpp.so; -libxlog.so
- Dependencies changed `system/system/lib64/libaudioflinger_fastpath.so`: +libbinder.so,libmisight.so,libskuparser_cpp.so
- Dependencies changed `system/system/lib64/libstagefright.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib/libjpeg-alpha.so`: +libcutils.so
- Dependencies changed `system_ext/lib/libmiui_runtime.so`: +libEGL.so,libvulkan.so
- Dependencies changed `system_ext/lib/libmivideo.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib/libmivk.so`: +libgui.so,libui.so
- Dependencies changed `system_ext/lib/libmmperf.so`: +libbase.so,libbpf_minimal.so,libjsoncpp.so
- Dependencies changed `system_ext/lib/libsurfaceflinger.so`: +libdolbyeffect.so,libdolbyui.so
- Dependencies changed `system_ext/lib/libvppvideobox.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libaudioflingerimpl.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libjpeg-alpha.so`: +libcutils.so
- Dependencies changed `system_ext/lib64/libmiui_runtime.so`: +libEGL.so,libvulkan.so
- Dependencies changed `system_ext/lib64/libmivideo.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libmivk.so`: +libgui.so,libui.so
- Dependencies changed `system_ext/lib64/libmmperf.so`: +libbase.so,libbpf_minimal.so,libjsoncpp.so
- Dependencies changed `system_ext/lib64/libsurfaceflinger.so`: +libdolbyeffect.so,libdolbyui.so
- Dependencies changed `system_ext/lib64/libugrab.so`: soname `none` -> `libugrab.so`
- Dependencies changed `system_ext/lib64/libvppvideobox.so`: +libskuparser_cpp.so
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (175): `_ZGVZN7android17AodOverrideHelper11getInstanceEvE9gInstance`, `_ZGVZN7android17compositionengine19AodOverrideCEHelper11getInstanceEvE9gInstance`, `_ZN7android10CacheEntryC1ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC1ERKS0_`, `_ZN7android10CacheEntryC1Ev`, `_ZN7android10CacheEntryC2ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC2ERKS0_`, `_ZN7android10CacheEntryC2Ev` (+167 more in diff JSON); +imports (42): `AHardwareBuffer_getNativeHandle`, `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_new`, `AIBinder_associateClass` (+34 more in diff JSON); +exports (312): `LZ4_attach_dictionary`, `LZ4_compress`, `LZ4_compressBound`, `LZ4_compress_continue`, `LZ4_compress_default`, `LZ4_compress_destSize`, `LZ4_compress_fast`, `LZ4_compress_fast_continue` (+304 more in diff JSON); -imports (31): `_ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`, `_ZNKSt3__14__fs10filesystem4path10__filenameEv`, `_ZNKSt3__14__fs10filesystem4path11__extensionEv`, `_ZNKSt3__14__fs10filesystem4path13__parent_pathEv`, `_ZNKSt3__14__fs10filesystem4path16__root_directoryEv`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE`, `_ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`, `_ZNSt3__14__fs10filesystem20__create_directoriesERKNS1_4pathEPNS_10error_codeE` (+23 more in diff JSON)
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (174): `_ZGVZN7android17AodOverrideHelper11getInstanceEvE9gInstance`, `_ZGVZN7android17compositionengine19AodOverrideCEHelper11getInstanceEvE9gInstance`, `_ZN7android10CacheEntryC1ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC1ERKS0_`, `_ZN7android10CacheEntryC1Ev`, `_ZN7android10CacheEntryC2ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC2ERKS0_`, `_ZN7android10CacheEntryC2Ev` (+166 more in diff JSON); +imports (42): `AHardwareBuffer_getNativeHandle`, `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_new`, `AIBinder_associateClass` (+34 more in diff JSON); +exports (312): `LZ4_attach_dictionary`, `LZ4_compress`, `LZ4_compressBound`, `LZ4_compress_continue`, `LZ4_compress_default`, `LZ4_compress_destSize`, `LZ4_compress_fast`, `LZ4_compress_fast_continue` (+304 more in diff JSON); -imports (31): `_ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`, `_ZNKSt3__14__fs10filesystem4path10__filenameEv`, `_ZNKSt3__14__fs10filesystem4path11__extensionEv`, `_ZNKSt3__14__fs10filesystem4path13__parent_pathEv`, `_ZNKSt3__14__fs10filesystem4path16__root_directoryEv`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE`, `_ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`, `_ZNSt3__14__fs10filesystem20__create_directoriesERKNS1_4pathEPNS_10error_codeE` (+23 more in diff JSON)
- Symbols changed `system_ext/lib/libmivk.so`: -exports (15): `_ZN12SRTypeConfig9getSRTypeEv`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule22PostVkCreateRenderPassEP10VkDevice_TPK22VkRenderPassCreateInfoPK21VkAllocationCallbacksPy8VkResult`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule23PreVkCmdBeginRenderPassEP17VkCommandBuffer_TPK21VkRenderPassBeginInfo17VkSubpassContents`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule19PostVkCmdSetScissorEP17VkCommandBuffer_TjjPK8VkRect2D`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule20PostVkCmdSetViewportEP17VkCommandBuffer_TjjPK10VkViewport`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMISRModule31CreateCommandBufferAndBeginInfoEv`, `_ZN6vulkan4mivk3app6module4FSR123createEASUDescriptorSetEy`, `_ZN6vulkan4mivk3app6module4FSR123createRCASDescriptorSetEy` (+7 more in diff JSON); +imports (119): `ANativeWindowBuffer_getHardwareBuffer`, `_ZN4Json5ValueixEi`, `_ZN7android16BLASTBufferQueue6updateERKNS_2spINS_14SurfaceControlEEEjji`, `_ZN7android16BLASTBufferQueueC1ERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEb`, `_ZN7android16ProducerListenerD0Ev`, `_ZN7android16ProducerListenerD1Ev`, `_ZN7android17IProducerListener10descriptorE`, `_ZN7android17IProducerListenerC2Ev` (+111 more in diff JSON); +exports (2962): `ShCompile`, `ShConstructCompiler`, `ShConstructLinker`, `ShConstructUniformMap`, `ShDestruct`, `ShExcludeAttributes`, `ShFinalize`, `ShGetExecutable` (+2954 more in diff JSON)
- Symbols changed `system_ext/lib64/libmivk.so`: -exports (9): `_ZN12SRTypeConfig9getSRTypeEv`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule22PostVkCreateRenderPassEP10VkDevice_TPK22VkRenderPassCreateInfoPK21VkAllocationCallbacksPP14VkRenderPass_T8VkResult`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule23PreVkCmdBeginRenderPassEP17VkCommandBuffer_TPK21VkRenderPassBeginInfo17VkSubpassContents`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule19PostVkCmdSetScissorEP17VkCommandBuffer_TjjPK8VkRect2D`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule20PostVkCmdSetViewportEP17VkCommandBuffer_TjjPK10VkViewport`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMISRModule31CreateCommandBufferAndBeginInfoEv`, `_ZN6vulkan4mivk3app6module4FSR123createEASUDescriptorSetEP13VkImageView_T`, `_ZN6vulkan4mivk3app6module4FSR123createRCASDescriptorSetEP13VkImageView_T` (+1 more in diff JSON); +imports (119): `ANativeWindowBuffer_getHardwareBuffer`, `_ZN4Json5ValueixEi`, `_ZN7android16BLASTBufferQueue6updateERKNS_2spINS_14SurfaceControlEEEjji`, `_ZN7android16BLASTBufferQueueC1ERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEb`, `_ZN7android16ProducerListenerD0Ev`, `_ZN7android16ProducerListenerD1Ev`, `_ZN7android17IProducerListener10descriptorE`, `_ZN7android17IProducerListenerC2Ev` (+111 more in diff JSON); +exports (2782): `ShCompile`, `ShConstructCompiler`, `ShConstructLinker`, `ShConstructUniformMap`, `ShDestruct`, `ShExcludeAttributes`, `ShFinalize`, `ShGetExecutable` (+2774 more in diff JSON)
- Symbols changed `system_ext/lib64/libugrab.so`: -exports (34): `_ZNKSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE4findIS7_EENS_21__hash_const_iteratorIPNS_11__hash_nodeISA_PvEEEERKT_`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJRKS7_EEENSP_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISA_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE4findIS7_EENS_15__hash_iteratorIPNS_11__hash_nodeISA_PvEEEERKT_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE5eraseENS_21__hash_const_iteratorIPNS_11__hash_nodeISA_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE6rehashEm`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE6removeENS_21__hash_const_iteratorIPNS_11__hash_nodeISA_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE8__rehashEm` (+26 more in diff JSON); +imports (14): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__119basic_istringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__119basic_istringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+6 more in diff JSON); +exports (1): `_ZNSt3__119piecewise_constructE`; -imports (27): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_` (+19 more in diff JSON)
- Symbols changed `system_ext/lib/libmmperf.so`: -exports (3): `_Z12enableMmPerfbi`, `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`, `_ZTV10map_structIj6rcinfoE`; +imports (37): `_ZN4Json15parseFromStreamERKNS_10CharReader7FactoryERNSt3__113basic_istreamIcNS4_11char_traitsIcEEEEPNS_5ValueEPNS4_12basic_stringIcS7_NS4_9allocatorIcEEEE`, `_ZN4Json17CharReaderBuilderC1Ev`, `_ZN4Json17CharReaderBuilderD1Ev`, `_ZN4Json17CharReaderBuilderixERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN4Json17ValueIteratorBase9incrementEv`, `_ZN4Json5Value3endEv`, `_ZN4Json5Value5beginEv`, `_ZN4Json5ValueC1ENS_9ValueTypeE` (+29 more in diff JSON); +exports (10): `_Z10mmstatDumpP7__sFILEb`, `_Z12enableMmPerfbiPKc`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIi18mmstat_lite_resultEENS_22__unordered_map_hasherIiS3_NS_4hashIiEENS_8equal_toIiEELb1EEENS_21__unordered_map_equalIiS3_S8_S6_Lb1EEENS_9allocatorIS3_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIi18mmstat_lite_resultEENS_22__unordered_map_hasherIiS3_NS_4hashIiEENS_8equal_toIiEELb1EEENS_21__unordered_map_equalIiS3_S8_S6_Lb1EEENS_9allocatorIS3_EEE25__emplace_unique_key_argsIiJRKNS_21piecewise_construct_tENS_5tupleIJOiEEENSJ_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS3_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIjNS_13unordered_mapIi18mmstat_lite_resultNS_4hashIiEENS_8equal_toIiEENS_9allocatorINS_4pairIKiS3_EEEEEEEENS_22__unordered_map_hasherIjSE_NS4_IjEENS6_IjEELb1EEENS_21__unordered_map_equalIjSE_SH_SG_Lb1EEENS8_ISE_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIjNS_13unordered_mapIi18mmstat_lite_resultNS_4hashIiEENS_8equal_toIiEENS_9allocatorINS_4pairIKiS3_EEEEEEEENS_22__unordered_map_hasherIjSE_NS4_IjEENS6_IjEELb1EEENS_21__unordered_map_equalIjSE_SH_SG_Lb1EEENS8_ISE_EEE25__emplace_unique_key_argsIjJRKNS_21piecewise_construct_tENS_5tupleIJRKjEEENSR_IJEEEEEENS9_INS_15__hash_iteratorIPNS_11__hash_nodeISE_PvEEEEbEERKT_DpOT0_`, `_ZTV10map_structIi6acinfoE` (+2 more in diff JSON)
- Symbols changed `system_ext/lib64/libmmperf.so`: -exports (3): `_Z12enableMmPerfbi`, `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`, `_ZTV10map_structIj6rcinfoE`; +imports (37): `_ZN4Json15parseFromStreamERKNS_10CharReader7FactoryERNSt3__113basic_istreamIcNS4_11char_traitsIcEEEEPNS_5ValueEPNS4_12basic_stringIcS7_NS4_9allocatorIcEEEE`, `_ZN4Json17CharReaderBuilderC1Ev`, `_ZN4Json17CharReaderBuilderD1Ev`, `_ZN4Json17CharReaderBuilderixERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN4Json17ValueIteratorBase9incrementEv`, `_ZN4Json5Value3endEv`, `_ZN4Json5Value5beginEv`, `_ZN4Json5ValueC1ENS_9ValueTypeE` (+29 more in diff JSON); +exports (6): `_Z10mmstatDumpP7__sFILEb`, `_Z12enableMmPerfbiPKc`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZTV10map_structIi6acinfoE`, `_ZTV10map_structIiiE`, `_ZTV7bpf_obj`
- Symbols changed `system_ext/lib64/libcammsger.so`: -exports (11): `_ZN12intent_aware8cammsger11camOptMsger13checkAdrcInfoEPKN7android7camera321camera_capture_resultE`, `_ZN12intent_aware8cammsger11camOptMsger14reportAdrcInfoEv`, `_ZN12intent_aware8cammsger11camOptMsger18reportExposureTimeENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEl`, `_ZN12intent_aware8cammsger11camOptMsger18reportLuxIndexInfoEv`, `_ZN12intent_aware8cammsger5utils11getPlatformEv`, `_ZN12intent_aware8cammsger5utils21getVideoHdrConfigNameEv`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN12intent_aware8cammsger16ExposureTimeInfoEEENS_22__unordered_map_hasherIS7_SB_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_SB_SG_SE_Lb1EEENS5_ISB_EEE11__do_rehashILb1EEEvm`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN12intent_aware8cammsger16ExposureTimeInfoEEENS_22__unordered_map_hasherIS7_SB_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_SB_SG_SE_Lb1EEENS5_ISB_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJRKS7_EEENSQ_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISB_PvEEEEbEERKT_DpOT0_` (+3 more in diff JSON); +imports (24): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEf`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEl`, `_ZNSt3__115__thread_structC1Ev`, `_ZNSt3__115__thread_structD1Ev`, `_ZNSt3__118condition_variable10notify_oneEv`, `_ZNSt3__118condition_variableD1Ev`, `_ZNSt3__119__shared_mutex_base11lock_sharedEv` (+16 more in diff JSON); +exports (124): `_ZGVZN12intent_aware8cammsger4Loop11getInstanceEvE8instance`, `_ZN12intent_aware8cammsger11camOptMsger13handleMessageERNSt3__110shared_ptrINS0_7MessageEEE`, `_ZN12intent_aware8cammsger11camOptMsger14detectAdrcInfoEPKN7android7camera321camera_capture_resultE`, `_ZN12intent_aware8cammsger11camOptMsger16reportSdkRequestEPN7android7camera322camera_capture_requestE`, `_ZN12intent_aware8cammsger11camOptMsger17regAdrcReportFuncEv`, `_ZN12intent_aware8cammsger11camOptMsger18isSkipOutputStreamERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEij`, `_ZN12intent_aware8cammsger11camOptMsger21regLuxIndexReportFuncEv`, `_ZN12intent_aware8cammsger11camOptMsger23regPreviewFpsReportFuncEv` (+116 more in diff JSON)
- Symbols changed `system_ext/lib64/libcameraimpl.so`: -exports (1): `_ZN9CameraOpt18notifyCameraStatusERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_iibi`; +imports (34): `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE4readEPcl`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE` (+26 more in diff JSON); +exports (103): `_ZN10CameraImpl10getRFIInfoERN7android7String8E`, `_ZN10CameraImpl11updateTopIdERN7android14CameraMetadataE`, `_ZN10CameraImpl13getStreamSizeEv`, `_ZN10CameraImpl13isMultiCameraEi`, `_ZN10CameraImpl14hookModuleExitEv`, `_ZN10CameraImpl14hookModuleInitEv`, `_ZN10CameraImpl15initMultiCameraEjRNSt3__16vectorINS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEENS5_IS7_EEEE`, `_ZN10CameraImpl15setIsThirdpartyERKN7android7String8E` (+95 more in diff JSON)
- Symbols changed `system_ext/lib/libcameraimpl.so`: -exports (1): `_ZN9CameraOpt18notifyCameraStatusERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_iibi`; +imports (33): `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEjc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE4readEPci`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE` (+25 more in diff JSON); +exports (165): `_ZN10CameraImpl10getRFIInfoERN7android7String8E`, `_ZN10CameraImpl11updateTopIdERN7android14CameraMetadataE`, `_ZN10CameraImpl13getStreamSizeEv`, `_ZN10CameraImpl13isMultiCameraEi`, `_ZN10CameraImpl14hookModuleExitEv`, `_ZN10CameraImpl14hookModuleInitEv`, `_ZN10CameraImpl15initMultiCameraEjRNSt3__16vectorINS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEENS5_IS7_EEEE`, `_ZN10CameraImpl15setIsThirdpartyERKN7android7String8E` (+157 more in diff JSON)
- Symbols changed `system/system/lib64/libvulkan.so`: +imports (31): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE7getlineEPclc` (+23 more in diff JSON); +exports (4): `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_13basic_istreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_14basic_iostreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE16_NS_13basic_ostreamIcS2_EE`, `_ZTVNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE`
- Symbols changed `system/system/lib/libvulkan.so`: +imports (30): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE7getlineEPcic` (+22 more in diff JSON); +exports (5): `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_13basic_istreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_14basic_iostreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE8_NS_13basic_ostreamIcS2_EE`, `_ZTTNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE`, `_ZTVNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE`
- Symbols changed `system_ext/lib/libaigraphicengine.so`: -exports (17): `_ZN12AIInferrator10InferrenceEv`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP7AIImageSA_`, `_ZN12AIInferratorC1Ev`, `_ZN12AIInferratorC2Ev`, `_ZN14AIGraphicImageC1EP15GraphicRenderer`, `_ZN14AIGraphicImageC2EP15GraphicRenderer`, `_ZN15AIGraphicEngineC1Ev`, `_ZN15AIGraphicEngineC2Ev` (+9 more in diff JSON); +imports (8): `AHardwareBuffer_getNativeHandle`, `glClientWaitSync`, `glDeleteSync`, `glDisable`, `glFenceSync`, `glScissor`, `glUniform1f`, `ioctl`; +exports (22): `_ZN12AIInferrator10InferrenceEP14AIGraphicImageS1_`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP14AIGraphicImageSA_`, `_ZN12AIInferratorC1Ejj`, `_ZN12AIInferratorC2Ejj`, `_ZN14AIGraphicImageC1EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN14AIGraphicImageC2EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN15AIGraphicEngineC1ER16EngineCreateInfo`, `_ZN15AIGraphicEngineC2ER16EngineCreateInfo` (+14 more in diff JSON); -imports (8): `DmabufHeapAlloc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEPKv`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEi`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEj`, `close`, `mmap`, `munmap`, `strerror`
- Symbols changed `system_ext/lib64/libaigraphicengine.so`: -exports (17): `_ZN12AIInferrator10InferrenceEv`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP7AIImageSA_`, `_ZN12AIInferratorC1Ev`, `_ZN12AIInferratorC2Ev`, `_ZN14AIGraphicImageC1EP15GraphicRenderer`, `_ZN14AIGraphicImageC2EP15GraphicRenderer`, `_ZN15AIGraphicEngineC1Ev`, `_ZN15AIGraphicEngineC2Ev` (+9 more in diff JSON); +imports (8): `AHardwareBuffer_getNativeHandle`, `glClientWaitSync`, `glDeleteSync`, `glDisable`, `glFenceSync`, `glScissor`, `glUniform1f`, `ioctl`; +exports (22): `_ZN12AIInferrator10InferrenceEP14AIGraphicImageS1_`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP14AIGraphicImageSA_`, `_ZN12AIInferratorC1Ejj`, `_ZN12AIInferratorC2Ejj`, `_ZN14AIGraphicImageC1EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN14AIGraphicImageC2EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN15AIGraphicEngineC1ER16EngineCreateInfo`, `_ZN15AIGraphicEngineC2ER16EngineCreateInfo` (+14 more in diff JSON); -imports (8): `DmabufHeapAlloc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEPKv`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEi`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEm`, `close`, `mmap`, `munmap`, `strerror`
- Symbols changed `system/system/lib/libaudioflinger_fastpath.so`: +imports (24): `_ZN7android21defaultServiceManagerEv`, `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`, `_ZN7android6ParcelC1Ev`, `_ZN7android6ParcelD1Ev`, `_ZN7android7MiEvent6reportEv`, `_ZN7android7MiEventC1Ej`, `_ZN7android7MiEventD1Ev`, `_ZN7android8String16C1EPKc` (+16 more in diff JSON); +exports (9): `_ZN7android12PerfNotifier10mLastValueE`, `_ZN7android12PerfNotifier12mIsNotifyingE`, `_ZN7android12PerfNotifier17checkIfNeedReportERxNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEES8_`, `_ZN7android12PerfNotifier17getReportIntervalENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android12PerfNotifier19getCurrentTimestampEv`, `_ZN7android12PerfNotifier20CRIT_REPORT_INTERVALE`, `_ZN7android12PerfNotifier20WARN_REPORT_INTERVALE`, `_ZN7android12PerfNotifier6mMutexE` (+1 more in diff JSON)
- Symbols changed `system/system/lib64/libaudioflinger_fastpath.so`: +imports (24): `_ZN7android21defaultServiceManagerEv`, `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`, `_ZN7android6ParcelC1Ev`, `_ZN7android6ParcelD1Ev`, `_ZN7android7MiEvent6reportEv`, `_ZN7android7MiEventC1Ej`, `_ZN7android7MiEventD1Ev`, `_ZN7android8String16C1EPKc` (+16 more in diff JSON); +exports (9): `_ZN7android12PerfNotifier10mLastValueE`, `_ZN7android12PerfNotifier12mIsNotifyingE`, `_ZN7android12PerfNotifier17checkIfNeedReportERxNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEES8_`, `_ZN7android12PerfNotifier17getReportIntervalENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android12PerfNotifier19getCurrentTimestampEv`, `_ZN7android12PerfNotifier20CRIT_REPORT_INTERVALE`, `_ZN7android12PerfNotifier20WARN_REPORT_INTERVALE`, `_ZN7android12PerfNotifier6mMutexE` (+1 more in diff JSON)
- Symbols changed `system_ext/lib64/libstagefright_wfd_mtk.so`: +imports (22): `_ZN7android12uptimeMillisEv`, `_ZN7android21SurfaceComposerClient15getDisplayStateERKNS_2spINS_7IBinderEEEPNS_2ui12DisplayStateE`, `_ZN7android21SurfaceComposerClient20getActiveDisplayModeERKNS_2spINS_7IBinderEEEPNS_2ui11DisplayModeE`, `_ZN7android21SurfaceComposerClient21getPhysicalDisplayIdsEv`, `_ZN7android21SurfaceComposerClient23getPhysicalDisplayTokenENS_17PhysicalDisplayIdE`, `__memcpy_chk`, `__open_2`, `__strcat_chk` (+14 more in diff JSON); +exports (104): `_ZN7android11UibcHandler14getUibcEnabledEv`, `_ZN7android11UibcHandler14run_consol_cmdEPc`, `_ZN7android11UibcHandler14setUibcEnabledEb`, `_ZN7android11UibcHandler15isHidcSupportedEii`, `_ZN7android11UibcHandler15isUibcSupportedEv`, `_ZN7android11UibcHandler16setWFDResolutionEiii`, `_ZN7android11UibcHandler18isGenericSupportedEi`, `_ZN7android11UibcHandler20getLocalCapabilitiesEv` (+96 more in diff JSON)
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (22): `_ZN7android21SurfaceComposerClient11Transaction13setSightStateERKNS_2spINS_14SurfaceControlEEEij`, `_ZN7android21SurfaceComposerClient11Transaction16setPerfFrameDataExxxx`, `_ZN7android21SurfaceComposerClient11Transaction19setLimitedFrameRateERKNS_2spINS_7IBinderEEEf`, `_ZN7android21SurfaceComposerClient21isWallPaperAnimEnableEv`, `_ZN7android21SurfaceComposerClient23addSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient23getWallpaperAnimProcessEv`, `_ZN7android21SurfaceComposerClient26removeSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEERKNS9_20SamplingListenerArgsE` (+14 more in diff JSON); +exports (4): `_ZN3ufw14setThreadGroupEii`, `_ZN7android11BnInterfaceINS_3gui21ISightMonitorListenerEE10onAsBinderEv`, `_ZN7android18remotedisplay_implENS_2spINS_15IServiceManagerEEEPKcS4_NS0_INS_20IRemoteDisplayClientEEE`, `_ZN7android42register_android_view_SightMonitorListenerEP7_JNIEnv`; -imports (1): `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (22): `_ZN7android21SurfaceComposerClient11Transaction13setSightStateERKNS_2spINS_14SurfaceControlEEEij`, `_ZN7android21SurfaceComposerClient11Transaction16setPerfFrameDataEllll`, `_ZN7android21SurfaceComposerClient11Transaction19setLimitedFrameRateERKNS_2spINS_7IBinderEEEf`, `_ZN7android21SurfaceComposerClient21isWallPaperAnimEnableEv`, `_ZN7android21SurfaceComposerClient23addSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient23getWallpaperAnimProcessEv`, `_ZN7android21SurfaceComposerClient26removeSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEERKNS9_20SamplingListenerArgsE` (+14 more in diff JSON); +exports (3): `_ZN3ufw14setThreadGroupEii`, `_ZN7android18remotedisplay_implENS_2spINS_15IServiceManagerEEEPKcS4_NS0_INS_20IRemoteDisplayClientEEE`, `_ZN7android42register_android_view_SightMonitorListenerEP7_JNIEnv`; -imports (1): `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`
- Symbols changed `system_ext/lib/libstagefright_wfd_mtk.so`: +imports (21): `_ZN7android12uptimeMillisEv`, `_ZN7android21SurfaceComposerClient15getDisplayStateERKNS_2spINS_7IBinderEEEPNS_2ui12DisplayStateE`, `_ZN7android21SurfaceComposerClient20getActiveDisplayModeERKNS_2spINS_7IBinderEEEPNS_2ui11DisplayModeE`, `_ZN7android21SurfaceComposerClient21getPhysicalDisplayIdsEv`, `_ZN7android21SurfaceComposerClient23getPhysicalDisplayTokenENS_17PhysicalDisplayIdE`, `__memcpy_chk`, `__open_2`, `__strcat_chk` (+13 more in diff JSON); +exports (105): `_ZN7android11UibcHandler14getUibcEnabledEv`, `_ZN7android11UibcHandler14run_consol_cmdEPc`, `_ZN7android11UibcHandler14setUibcEnabledEb`, `_ZN7android11UibcHandler15isHidcSupportedEii`, `_ZN7android11UibcHandler15isUibcSupportedEv`, `_ZN7android11UibcHandler16setWFDResolutionEiii`, `_ZN7android11UibcHandler18isGenericSupportedEi`, `_ZN7android11UibcHandler20getLocalCapabilitiesEv` (+97 more in diff JSON)
- Symbols changed `system_ext/lib/libmisurfaceflinger.so`: -exports (3): `_ZN7android20MiSurfaceFlingerImpl15updateLayerTypeEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl19registerLayerTraverEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl21deregisterLayerTraverEPNS_5LayerE`; +imports (17): `_ZN16tracing_perfetto10traceBeginEyPKc`, `_ZN16tracing_perfetto12traceCounterEyPKcx`, `_ZN16tracing_perfetto14traceCounter32EyPKci`, `_ZN16tracing_perfetto16traceFormatBeginEyPKcz`, `_ZN16tracing_perfetto18traceFormatInstantEyPKcz`, `_ZN16tracing_perfetto8traceEndEy`, `_ZN7android15FrameMasterIntf20notifyScreenSettingsEiii`, `_ZN7android18SightFlashReporter18dispatchSightFlashEii` (+9 more in diff JSON); +exports (69): `_ZN7android20MiSurfaceFlingerImpl13addTraceFenceERKNS_2spINS_5FenceEEExyRKNSt3__112basic_stringIcNS6_11char_traitsIcEENS6_9allocatorIcEEEE`, `_ZN7android20MiSurfaceFlingerImpl15adjustNewModeIdERKNS_3ftl8OptionalINS_9scheduler13FrameRateModeEEENSt3__110shared_ptrIKNS_11DisplayModeEEERKNS_2spINS_13DisplayDeviceEEE`, `_ZN7android20MiSurfaceFlingerImpl15quickIdleSwitchEv`, `_ZN7android20MiSurfaceFlingerImpl16getCurrentPeriodEv`, `_ZN7android20MiSurfaceFlingerImpl17SetSmartpenPolicyERNS_3gui16DisplayModeSpecsE`, `_ZN7android20MiSurfaceFlingerImpl17endCompositeCountEv`, `_ZN7android20MiSurfaceFlingerImpl17getQuickIdleSceneEv`, `_ZN7android20MiSurfaceFlingerImpl17getQuickIdleStateEv` (+61 more in diff JSON); -imports (2): `_ZNK7android7RefBase14getStrongCountEv`, `strncmp`
- Symbols changed `system_ext/lib64/libmisurfaceflinger.so`: -exports (3): `_ZN7android20MiSurfaceFlingerImpl15updateLayerTypeEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl19registerLayerTraverEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl21deregisterLayerTraverEPNS_5LayerE`; +imports (17): `_ZN16tracing_perfetto10traceBeginEmPKc`, `_ZN16tracing_perfetto12traceCounterEmPKcl`, `_ZN16tracing_perfetto14traceCounter32EmPKci`, `_ZN16tracing_perfetto16traceFormatBeginEmPKcz`, `_ZN16tracing_perfetto18traceFormatInstantEmPKcz`, `_ZN16tracing_perfetto8traceEndEm`, `_ZN7android15FrameMasterIntf20notifyScreenSettingsEiii`, `_ZN7android18SightFlashReporter18dispatchSightFlashEii` (+9 more in diff JSON); +exports (55): `_ZN7android20MiSurfaceFlingerImpl13addTraceFenceERKNS_2spINS_5FenceEEElmRKNSt3__112basic_stringIcNS6_11char_traitsIcEENS6_9allocatorIcEEEE`, `_ZN7android20MiSurfaceFlingerImpl15adjustNewModeIdERKNS_3ftl8OptionalINS_9scheduler13FrameRateModeEEENSt3__110shared_ptrIKNS_11DisplayModeEEERKNS_2spINS_13DisplayDeviceEEE`, `_ZN7android20MiSurfaceFlingerImpl15quickIdleSwitchEv`, `_ZN7android20MiSurfaceFlingerImpl16getCurrentPeriodEv`, `_ZN7android20MiSurfaceFlingerImpl17SetSmartpenPolicyERNS_3gui16DisplayModeSpecsE`, `_ZN7android20MiSurfaceFlingerImpl17endCompositeCountEv`, `_ZN7android20MiSurfaceFlingerImpl17getQuickIdleSceneEv`, `_ZN7android20MiSurfaceFlingerImpl17getQuickIdleStateEv` (+47 more in diff JSON); -imports (2): `_ZNK7android7RefBase14getStrongCountEv`, `strncmp`
- Symbols changed `system_ext/lib64/libmagt.so`: -exports (12): `_ZN8MagtCore15MagtServiceImpl12_stopServiceEiiPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl13_startServiceEiiPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl17releaseBindingCPUEiPNS_4MAGTERKNSt3__16vectorIiNS3_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl20OnOptionValueChangedEPNS_4MAGTEii`, `_ZN8MagtCore15MagtServiceImpl21GetPerfReportAndCacheEPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl21checkActiveCallingPidEiPiRPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl22storeThreadBindingInfoEPNS_4MAGTERKNSt3__16vectorIiNS3_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl5_initEiiiPNS_10SystemInitEPNS_4MAGTE` (+4 more in diff JSON); +imports (6): `_ZN7android8hardware11hidl_stringC1EOS1_`, `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`, `pthread_mutex_destroy`, `pthread_mutex_init`; +exports (22): `_ZN8MagtCore15MagtServiceImpl12_stopServiceEiiNSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl13_startServiceEiiNSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl17releaseBindingCPUEiNSt3__110shared_ptrINS_4MAGTEEERKNS1_6vectorIiNS1_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl20OnOptionValueChangedENSt3__110shared_ptrINS_4MAGTEEEii`, `_ZN8MagtCore15MagtServiceImpl21GetPerfReportAndCacheENSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl21checkActiveCallingPidEiPiRNSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl22storeThreadBindingInfoENSt3__110shared_ptrINS_4MAGTEEERKNS1_6vectorIiNS1_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl5_initEiiiPNS_10SystemInitENSt3__110shared_ptrINS_4MAGTEEE` (+14 more in diff JSON); -imports (4): `_ZN7android5vintf11VintfObject23GetFrameworkHalManifestEv`, `_ZN7android8hardware11hidl_stringC1ERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android8hardware7details14logAlwaysFatalEPKc`, `_ZNK7android5vintf11HalManifest15hasAidlInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEmSA_SA_`
- Symbols changed `system_ext/lib/libneuronusdk_adapter.9.mtk.so`: +imports (18): `__vsprintf_chk`, `bind`, `connect`, `fcntl`, `freeaddrinfo`, `gai_strerror`, `getaddrinfo`, `getcwd` (+10 more in diff JSON); +exports (1): `NeuronExecution_setQosByKind`
- Symbols changed `system_ext/lib/libmivideo.so`: -exports (14): `_ZN7android17GoyaConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17KleeConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16EjRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEE`, `_ZN7android18DegasConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18KlimtConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android19RothkoConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android20ConfigurationFactory6createERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android20DuchampConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb` (+6 more in diff JSON); +imports (1): `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`; +exports (22): `_ZN7android16DX3Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android16DX5Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M23pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M24pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M25pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16Ej`, `_ZN7android18AppSceneRecognizer27reconfigureWeChatResolutionEiiRKNS_2spINS_8AMessageEEE`, `_ZN7android18AppSceneRecognizer28checkAndReconfigureChatPixelEiiRKNS_2spINS_8AMessageEEERKNS_8String16Ej` (+14 more in diff JSON)
- Symbols changed `system_ext/lib64/libmivideo.so`: -exports (14): `_ZN7android17GoyaConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17KleeConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16EjRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEE`, `_ZN7android18DegasConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18KlimtConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android19RothkoConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android20ConfigurationFactory6createERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android20DuchampConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb` (+6 more in diff JSON); +imports (1): `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`; +exports (22): `_ZN7android16DX3Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android16DX5Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M23pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M24pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M25pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16Ej`, `_ZN7android18AppSceneRecognizer27reconfigureWeChatResolutionEiiRKNS_2spINS_8AMessageEEE`, `_ZN7android18AppSceneRecognizer28checkAndReconfigureChatPixelEiiRKNS_2spINS_8AMessageEEERKNS_8String16Ej` (+14 more in diff JSON)
- Symbols changed `system_ext/bin/NativeHangService`: +imports (14): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEd`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEi`, `_ZNSt3__114basic_iostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__14stolERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+6 more in diff JSON); +exports (24): `_ZTVNSt3__110__back_refIcEE`, `_ZTVNSt3__111__alternateIcEE`, `_ZTVNSt3__111__end_stateIcEE`, `_ZTVNSt3__111__lookaheadIcNS_12regex_traitsIcEEEE`, `_ZTVNSt3__111__match_anyIcEE`, `_ZTVNSt3__112__match_charIcEE`, `_ZTVNSt3__113__empty_stateIcEE`, `_ZTVNSt3__115__word_boundaryIcNS_12regex_traitsIcEEEE` (+16 more in diff JSON)
- Symbols changed `system_ext/lib64/libneuron_runtime_mtk.so`: +imports (14): `__read_chk`, `__write_chk`, `flock`, `fputwc`, `gettid`, `getwc`, `lseek64`, `memalign` (+6 more in diff JSON); +exports (6): `NeuronDLAMuxer_getInputPitch`, `NeuronDLAMuxer_getOutputPitch`, `NeuronRuntimeV2_getInputPitch`, `NeuronRuntimeV2_getOutputPitch`, `NeuronRuntime_getInputPitch`, `NeuronRuntime_getOutputPitch`; -imports (5): `_ctype_`, `isdigit_l`, `islower_l`, `isupper_l`, `isxdigit_l`
- Symbols changed `system/system/lib/libdebuggerd_client.so`: +imports (13): `_ZN7android4base8ReadlinkERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPS7_`, `_ZN7android4base8TokenizeERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__115__get_classnameEPKcb`, `_ZNSt3__119__shared_weak_count14__release_weakEv` (+5 more in diff JSON); +exports (86): `_Z18isHyosProcessInneri`, `_ZN20HyperOSDebuggerdStub13isHyosProcessEi`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE16__match_at_startINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE21__match_at_start_ecmaINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE27__match_at_start_posix_subsINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE29__match_at_start_posix_nosubsINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE8__searchINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeE`, `_ZNKSt3__112regex_traitsIcE18__lookup_classnameIPKcEEtT_S5_bc` (+78 more in diff JSON)
- Symbols changed `system/system/lib64/libdebuggerd_client.so`: +imports (13): `_ZN7android4base8ReadlinkERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPS7_`, `_ZN7android4base8TokenizeERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__115__get_classnameEPKcb`, `_ZNSt3__119__shared_weak_count14__release_weakEv` (+5 more in diff JSON); +exports (26): `_Z18isHyosProcessInneri`, `_ZN20HyperOSDebuggerdStub13isHyosProcessEi`, `_ZTVNSt3__110__back_refIcEE`, `_ZTVNSt3__111__alternateIcEE`, `_ZTVNSt3__111__end_stateIcEE`, `_ZTVNSt3__111__lookaheadIcNS_12regex_traitsIcEEEE`, `_ZTVNSt3__111__match_anyIcEE`, `_ZTVNSt3__112__match_charIcEE` (+18 more in diff JSON)
- Symbols changed `system/system/lib/libstagefright.so`: -exports (1): `_ZN7android10MediaCodec11sDeviceNameE`; +imports (10): `_ZN7android13GraphicBuffer19fromAHardwareBufferEP15AHardwareBuffer`, `_ZN7android13GraphicBufferC1EPK13native_handleNS0_16HandleWrapMethodEjjijyj`, `_ZN7android31UnwrapNativeCodec2GrallocHandleEPK13native_handle`, `_ZN7android34_UnwrapNativeCodec2GrallocMetadataEPK13native_handlePjS3_S3_PyS3_S3_S4_S3_`, `_ZNK13C2GraphicView4dataEv`, `_ZNK13C2GraphicView6layoutEv`, `_ZNK7C2Fence2fdEv`, `_ZNK7C2Fence4isHWEv` (+2 more in diff JSON); +exports (76): `_ZN7android10MediaCodec12needEnterDdmEv`, `_ZN7android10MediaCodec16tryCacheInputDdmERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec17handleLeftoverDdmEv`, `_ZN7android10MediaCodec19tryStartDdmDecodingERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec20fetchSendOutbufToDdmEv`, `_ZN7android10MediaCodec24returnAlloutputBufferDdmEv`, `_ZN7android10MediaCodec24sendDdmCachedBufferToHalEj`, `_ZN7android10MediaCodec28onHandleVideoServiceCallbackERKNS_2spINS_8AMessageEEE` (+68 more in diff JSON); -imports (1): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`
- Symbols changed `system/system/lib64/libstagefright.so`: -exports (1): `_ZN7android10MediaCodec11sDeviceNameE`; +imports (10): `_ZN7android13GraphicBuffer19fromAHardwareBufferEP15AHardwareBuffer`, `_ZN7android13GraphicBufferC1EPK13native_handleNS0_16HandleWrapMethodEjjijmj`, `_ZN7android31UnwrapNativeCodec2GrallocHandleEPK13native_handle`, `_ZN7android34_UnwrapNativeCodec2GrallocMetadataEPK13native_handlePjS3_S3_PmS3_S3_S4_S3_`, `_ZNK13C2GraphicView4dataEv`, `_ZNK13C2GraphicView6layoutEv`, `_ZNK7C2Fence2fdEv`, `_ZNK7C2Fence4isHWEv` (+2 more in diff JSON); +exports (76): `_ZN7android10MediaCodec12needEnterDdmEv`, `_ZN7android10MediaCodec16tryCacheInputDdmERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec17handleLeftoverDdmEv`, `_ZN7android10MediaCodec19tryStartDdmDecodingERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec20fetchSendOutbufToDdmEv`, `_ZN7android10MediaCodec24returnAlloutputBufferDdmEv`, `_ZN7android10MediaCodec24sendDdmCachedBufferToHalEm`, `_ZN7android10MediaCodec28onHandleVideoServiceCallbackERKNS_2spINS_8AMessageEEE` (+68 more in diff JSON); -imports (1): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`
- Symbols changed `system_ext/lib/libmiperfturbo.so`: -exports (10): `_ZN7android16PerfTurboService24mFluencyQuotaCalculationE`, `_ZN7android9Frameinfo15isAccurateSceneEi`, `_ZN7android9perfturbo13MonitorThread14sendUploadTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23sendUploadFpsChangeTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFpsChangeCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFrameInfoCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZNSt3__16__treeINS_12__value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN7android17UploadFrameRecordEEENS_19__map_value_compareIS7_SA_NS_4lessIS7_EELb1EEENS5_ISA_EEE12__find_equalIS7_EERPNS_16__tree_node_baseIPvEENS_21__tree_const_iteratorISA_PNS_11__tree_nodeISA_SJ_EEiEERPNS_15__tree_end_nodeISL_EESM_RKT_`, `_ZNSt3__16__treeINS_12__value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN7android17UploadFrameRecordEEENS_19__map_value_compareIS7_SA_NS_4lessIS7_EELb1EEENS5_ISA_EEE30__emplace_hint_unique_key_argsIS7_JRKNS_4pairIKS7_S9_EEEEENSI_INS_15__tree_iteratorISA_PNS_11__tree_nodeISA_PvEEiEEbEENS_21__tree_const_iteratorISA_SR_iEERKT_DpOT0_` (+2 more in diff JSON); +imports (1): `_ZN6google8protobuf8internal14ArenaStringPtr3SetEONSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEPNS0_5ArenaE`; +exports (56): `_ZGVZN7android23FluencyQuotaCalculation11getInstanceEvE8instance`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos15FpsChangeBufferEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos9FpsRecordEJEEEPT_PS1_DpOT0_`, `_ZN6protos15FpsChangeBuffer12InternalSwapEPS0_`, `_ZN6protos15FpsChangeBuffer14_InternalParseEPKcPN6google8protobuf8internal12ParseContextE`, `_ZN6protos15FpsChangeBuffer21CheckTypeAndMergeFromERKN6google8protobuf11MessageLiteE`, `_ZN6protos15FpsChangeBuffer5ClearEv`, `_ZN6protos15FpsChangeBuffer8CopyFromERKS0_` (+48 more in diff JSON)
- Symbols changed `system_ext/lib64/libCastSdk-jni.so`: -exports (7): `_ZN11MiPlayUtils10WorkThread5startEv`, `_ZN13MiPlayCastSdk11isSetOuvLogE`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorClientProxyC1EPKcS2_`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorClientProxyC2EPKcS2_`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorServerProxyC1ENSt6__ndk112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES7_`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorServerProxyC2ENSt6__ndk112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES7_`, `_ZN13MiPlayCastSdk9isValidIPERKNSt6__ndk112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE`; +imports (3): `__memcpy_chk`, `__vsprintf_chk`, `pthread_setname_np`; +exports (58): `Java_com_xiaomi_miplay_mediacastio_client_natives_MiplayCastClientNativeProxy_CastClientSetPackageName`, `Java_com_xiaomi_miplay_mediacastio_server_natives_MiplayCastServerNativeProxy_CastServerSetPackageName`, `Java_com_xiaomi_miplay_mediacastserver_MiplayCastService_releaseServerHandler`, `_Z10findKeyValNSt6__ndk112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_Z10initLoggerv`, `_Z16isValidServiceIDj`, `_Z22KeyToStringDealPrivacyRKNSt6__ndk112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_Z24setCastServicePacketNamePKc` (+50 more in diff JSON); -imports (1): `inet_addr`
- Symbols changed `system/system/lib/libstatslog.so`: -exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEixbb`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiixxiiiiibiiiiibbi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiixbib` (+2 more in diff JSON); +exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbibii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEixbbiS9_iiiiiiiiRKNS4_IPKcNS5_ISB_EEEES9_RKNS4_IxNS5_IxEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbibi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbibiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiixxiiiiibiiiiibbiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiixbibii` (+2 more in diff JSON)
- Symbols changed `system/system/lib64/libstatslog.so`: -exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEilbb`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiilliiiiibiiiiibbi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiilbib` (+2 more in diff JSON); +exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbibii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEilbbiS9_iiiiiiiiRKNS4_IPKcNS5_ISB_EEEES9_RKNS4_IlNS5_IlEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbibi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbibiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiilliiiiibiiiiibbiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiilbibii` (+2 more in diff JSON)
- Symbols changed `system_ext/lib64/libmvpu_pattern_30.mtk.so`: +imports (10): `_ZN7MvpuQos10initializeEv`, `_ZN7MvpuQos11setCPUBoostEs`, `_ZN7MvpuQos11setDDRBoostEs`, `_ZN7MvpuQos11unsetThreadEi`, `_ZN7MvpuQos15setScenarioHintEi`, `_ZN7MvpuQos8activateEv`, `_ZN7MvpuQos9setThreadEi`, `_ZN7MvpuQosC1Ev` (+2 more in diff JSON); +exports (1): `mvpuSetPlayerOption`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -exports (7): `_ZN12PendantImageC1EPN7mialgo213MiImageBufferEiNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE`, `_ZN12PendantImageC2EPN7mialgo213MiImageBufferEiNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE`, `_ZN18WatermarkProcessor13createPendantEiiiPN7mialgo213MiImageBufferES2_NSt3__110shared_ptrI10MiMetadataEES6_`, `_ZN18WatermarkProcessor14processGainmapEPN7mialgo213MiImageBufferES2_ibR7SkIRectb`, `_ZN18WatermarkProcessor7processEPN7mialgo213MiImageBufferES2_RiS2_S2_S2_NSt3__110shared_ptrI10MiMetadataEES7_PK11ImageParamsSA_`, `_ZN7Pendant14withBackgroundEj5sk_spI7SkImageES2_i`, `_ZNSt3__110shared_ptrI12PendantImageE11make_sharedIJRPN7mialgo213MiImageBufferERiRKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEEEES2_DpOT_`; +imports (2): `_ZN14IonBufferUtils13freeIonBufferEP12IonBufHandle`, `_ZN14IonBufferUtils17allocateIonBufferEP14IonBuffferInfoR12IonBufHandleb`; +exports (31): `_Z8getValueIiET_RKN8nlohmann16json_abi_v3_11_210basic_jsonINSt3__13mapENS4_6vectorENS4_12basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEEblmdSA_NS2_14adl_serializerENS6_IhNSA_IhEEEEEESC_S0_`, `_ZGVN5WmKey22KEY_VIEW_GAINMAP_VALUEE`, `_ZGVN5WmKey26KEY_VIEW_SHADER_TITLE_MODEE`, `_ZN10FontDrawerD1Ev`, `_ZN10FontDrawerD2Ev`, `_ZN11StringUtils7toUpperERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE`, `_ZN12PendantGroup18findGainmapPendantERNSt3__16vectorIP7PendantNS0_9allocatorIS3_EEEE`, `_ZN12PendantImageC1EPN7mialgo213MiImageBufferEiiiPhbNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE` (+23 more in diff JSON); -imports (1): `kYuvJPEGConstants`
- Symbols changed `system_ext/lib64/libmisensorserviceimpl.so`: +imports (9): `_ZN7android13AppOpsManager10checkOpRawEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`, `_ZN7android15elapsedRealtimeEv`, `_ZNK7android7String86lengthEv`, `__open_2`, `close`, `read`, `strncmp`, `strspn` (+1 more in diff JSON); +exports (13): `_ZN7android18ForegroundAppStateC1Elb`, `_ZN7android18ForegroundAppStateC2Elb`, `_ZN7android19MiSensorServiceImpl27dispatchSensorEventForShakeER15sensors_event_tj`, `_ZN7android19MiSensorServiceImpl27setUpdateForegroundAppStateEi`, `_ZN7android19SensorEventDispatch17removeOldestEntryEv`, `_ZN7android19SensorEventDispatch21getCallingPackageNameEj`, `_ZN7android19SensorEventDispatch21getForegroundAppStateEj`, `_ZN7android19SensorEventDispatch24updateForegroundAppStateEj` (+5 more in diff JSON); -imports (1): `_ZN7android13AppOpsManager6noteOpEiiRKNS_8String16E`
- Symbols changed `system_ext/lib/libmiui_service.so`: +imports (9): `_ZN7android20ibinderForJavaObjectEP7_JNIEnvP8_jobject`, `_ZN7android21defaultServiceManagerEv`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZN7android7BBinder12setInheritRtEb`, `_ZN7android7BBinder21setMinSchedulerPolicyEii`, `_ZN7android7String8C1ERKNS_8String16E`, `_ZN7android7String8D1Ev`, `_ZN7android8String16C1EPKDsj` (+1 more in diff JSON); +exports (1): `_ZN7android54register_com_miui_server_mirim_util_MiRimServiceNativeEP7_JNIEnv`; -imports (1): `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`
- Symbols changed `system_ext/lib64/libmiui_service.so`: +imports (9): `_ZN7android20ibinderForJavaObjectEP7_JNIEnvP8_jobject`, `_ZN7android21defaultServiceManagerEv`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZN7android7BBinder12setInheritRtEb`, `_ZN7android7BBinder21setMinSchedulerPolicyEii`, `_ZN7android7String8C1ERKNS_8String16E`, `_ZN7android7String8D1Ev`, `_ZN7android8String16C1EPKDsm` (+1 more in diff JSON); +exports (1): `_ZN7android54register_com_miui_server_mirim_util_MiRimServiceNativeEP7_JNIEnv`; -imports (1): `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`
- Symbols changed `system/system/bin/surfaceflinger`: -exports (1): `_ZN7android3gui17BpSurfaceComposer35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS2_9allocatorIiEEEERKNS_2spINS0_23IRegionSamplingListenerEEE`; +imports (7): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC2ERKS5_mmRKS4_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEm`, `dlclose`, `dlerror`, `dlopen`, `dlsym`; +exports (95): `_ZN7android14UniReportEventEiii`, `_ZN7android18balancer_interface4hook11getInstanceEv`, `_ZN7android18balancer_interface4hook11newInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android18balancer_interface4hook13registerClassERNSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPFPvvENS2_4lessIS9_EENS7_INS2_4pairIKS9_SC_EEEEEERSG_SC_`, `_ZN7android18balancer_interface4hook16hook_module_exitEv`, `_ZN7android18balancer_interface4hook16hook_module_initEv`, `_ZN7android18balancer_interface4hook17HOOK_REGISTER_MAPE`, `_ZN7android18balancer_interface4hook21DefaultUnisocBalancer10registerIdEiliRKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE` (+87 more in diff JSON)
- Symbols changed `system_ext/lib/libmisensorserviceimpl.so`: +imports (8): `_ZN7android13AppOpsManager10checkOpRawEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`, `_ZN7android15elapsedRealtimeEv`, `_ZNK7android7String86lengthEv`, `__open_2`, `close`, `read`, `strncmp`, `strspn`; +exports (18): `_ZN7android18ForegroundAppStateC1Exb`, `_ZN7android18ForegroundAppStateC2Exb`, `_ZN7android19MiSensorServiceImpl27dispatchSensorEventForShakeER15sensors_event_tj`, `_ZN7android19MiSensorServiceImpl27setUpdateForegroundAppStateEi`, `_ZN7android19SensorEventDispatch17removeOldestEntryEv`, `_ZN7android19SensorEventDispatch21getCallingPackageNameEj`, `_ZN7android19SensorEventDispatch21getForegroundAppStateEj`, `_ZN7android19SensorEventDispatch24updateForegroundAppStateEj` (+10 more in diff JSON); -imports (1): `_ZN7android13AppOpsManager6noteOpEiiRKNS_8String16E`
- Symbols changed `system_ext/lib64/libmiperfturbo.so`: -exports (6): `_ZN7android16PerfTurboService24mFluencyQuotaCalculationE`, `_ZN7android9Frameinfo15isAccurateSceneEi`, `_ZN7android9perfturbo13MonitorThread14sendUploadTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23sendUploadFpsChangeTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFpsChangeCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFrameInfoCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`; +imports (1): `_ZN6google8protobuf8internal14ArenaStringPtr3SetEONSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEPNS0_5ArenaE`; +exports (56): `_ZGVZN7android23FluencyQuotaCalculation11getInstanceEvE8instance`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos15FpsChangeBufferEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos9FpsRecordEJEEEPT_PS1_DpOT0_`, `_ZN6protos15FpsChangeBuffer12InternalSwapEPS0_`, `_ZN6protos15FpsChangeBuffer14_InternalParseEPKcPN6google8protobuf8internal12ParseContextE`, `_ZN6protos15FpsChangeBuffer21CheckTypeAndMergeFromERKN6google8protobuf11MessageLiteE`, `_ZN6protos15FpsChangeBuffer5ClearEv`, `_ZN6protos15FpsChangeBuffer8CopyFromERKS0_` (+48 more in diff JSON)
- Symbols changed `system_ext/lib/libmiinputflinger.so`: -exports (3): `_ZN7android20NativeMiInputManager22checkCallingPermissionEii`, `_ZN8gestures22AccelFilterInterpreter19RatioFromAccelCurveEPKNS0_12CurveSegmentEjf`, `_ZTv0_n32_N7android20NativeMiInputManager22checkCallingPermissionEii`; +imports (4): `_ZNSt3__112__get_sp_mutEPKv`, `_ZNSt3__18__sp_mut4lockEv`, `_ZNSt3__18__sp_mut6unlockEv`, `__android_log_buf_print`; +exports (47): `_ZN34AccelerationProfileManagerScroller11getInstanceEv`, `_ZN34AccelerationProfileManagerScroller12parseElementEP14_xmlTextReaderPKcNSt3__18functionIFvS3_EEE`, `_ZN34AccelerationProfileManagerScroller12parseProfileEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller21parseScreenDimensionsEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller5mLockE`, `_ZN34AccelerationProfileManagerScroller9sInstanceE`, `_ZN34AccelerationProfileManagerScrollerC1Ev`, `_ZN34AccelerationProfileManagerScrollerC2Ev` (+39 more in diff JSON)
- Symbols changed `system_ext/lib64/libmiinputflinger.so`: -exports (3): `_ZN7android20NativeMiInputManager22checkCallingPermissionEii`, `_ZN8gestures22AccelFilterInterpreter19RatioFromAccelCurveEPKNS0_12CurveSegmentEmf`, `_ZTv0_n64_N7android20NativeMiInputManager22checkCallingPermissionEii`; +imports (4): `_ZNSt3__112__get_sp_mutEPKv`, `_ZNSt3__18__sp_mut4lockEv`, `_ZNSt3__18__sp_mut6unlockEv`, `__android_log_buf_print`; +exports (47): `_ZN34AccelerationProfileManagerScroller11getInstanceEv`, `_ZN34AccelerationProfileManagerScroller12parseElementEP14_xmlTextReaderPKcNSt3__18functionIFvS3_EEE`, `_ZN34AccelerationProfileManagerScroller12parseProfileEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller21parseScreenDimensionsEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller5mLockE`, `_ZN34AccelerationProfileManagerScroller9sInstanceE`, `_ZN34AccelerationProfileManagerScrollerC1Ev`, `_ZN34AccelerationProfileManagerScrollerC2Ev` (+39 more in diff JSON)
- Symbols changed `system/system/lib64/libbootanimation.so`: +imports (7): `_ZNSt3__112__next_primeEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE3putEc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE5flushEv`, `_ZNSt3__14coutE`, `glDisableVertexAttribArray`, `sincosf`; +exports (29): `_ZN7android10mScreenOriE`, `_ZN7android13BootAnimation15drawProgressBarEiRKNS0_7DisplayE`, `_ZN7android13BootAnimation17drawProgressValueEPKcRKNS0_4FontEbPiS6_iffRKNS0_7DisplayE`, `_ZN7android13BootAnimation20drawProgresswithDescEiRKNS0_4FontEPNS0_7TextureERKNS0_7DisplayE`, `_ZN7android13BootAnimation21getImagScaleForHeightEPNS0_7TextureEi`, `_ZN7android13BootAnimation23drawRotatedTexturedQuadEffffRKNS0_7DisplayE`, `_ZN7android13BootAnimation23drawTexturedRoundedRectEffffRKNS0_7DisplayEf`, `_ZN7android13BootAnimation9drawImageEPNS0_7TextureEPiS3_ffRKNS0_7DisplayE` (+21 more in diff JSON)
- Symbols changed `system/system/lib64/libfs_mgr.so`: -exports (6): `_ZN9FsMgrStub12ImplInstanceE`, `_ZN9FsMgrStub12LibFsMgrImplE`, `_ZN9FsMgrStub15GetImplInstanceEv`, `_ZN9FsMgrStub19DestroyImplInstanceEv`, `_ZN9FsMgrStub25resizeF2fsWithAdjustedOvpEPKcS1_RKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN9FsMgrStub8StubLockE`; +imports (1): `property_get_bool`; -imports (7): `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`, `dlclose`, `dlerror`, `dlopen`, `dlsym`
- Symbols changed `system/system/lib64/libfs_mgr_binder.so`: -exports (6): `_ZN9FsMgrStub12ImplInstanceE`, `_ZN9FsMgrStub12LibFsMgrImplE`, `_ZN9FsMgrStub15GetImplInstanceEv`, `_ZN9FsMgrStub19DestroyImplInstanceEv`, `_ZN9FsMgrStub25resizeF2fsWithAdjustedOvpEPKcS1_RKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN9FsMgrStub8StubLockE`; +imports (1): `property_get_bool`; -imports (7): `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`, `dlclose`, `dlerror`, `dlopen`, `dlsym`
- Symbols changed `system/system/lib/libaudiodumpextmtk.so`: +imports (7): `_ZN7android10mediautils9TimeCheckC1ENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEONS2_8functionIFvbfEEENS2_6chrono8durationIxNS2_5ratioILx1ELx1000000000EEEEESF_b`, `_ZN7android10mediautils9TimeCheckD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `property_set`, `pthread_exit`, `pthread_setname_np`, `pthread_setschedparam`; +exports (1): `_ZN7android12AudioDumpExt9dumpErrorEv`
- Symbols changed `system/system/lib64/libaudiodumpextmtk.so`: +imports (7): `_ZN7android10mediautils9TimeCheckC1ENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEONS2_8functionIFvbfEEENS2_6chrono8durationIxNS2_5ratioILl1ELl1000000000EEEEESF_b`, `_ZN7android10mediautils9TimeCheckD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `property_set`, `pthread_exit`, `pthread_setname_np`, `pthread_setschedparam`; +exports (1): `_ZN7android12AudioDumpExt9dumpErrorEv`
- Symbols changed `system/system/lib/libgui.so`: -exports (3): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKyS2_S4_`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`, `_ZN7android3gui17BpSurfaceComposer35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS2_9allocatorIiEEEERKNS_2spINS0_23IRegionSamplingListenerEEE`; +imports (3): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEj`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEj`; +exports (115): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKyS2_S4_PKc`, `_ZN7android14UniReportEventEiii`, `_ZN7android15BufferQueueCore19recordAcquireBufferEv`, `_ZN7android15BufferQueueCore19recordEnqueuedFrameEb`, `_ZN7android16TransactionState16setPerfFrameDataExxxx`, `_ZN7android16libgui_interface4hook11newInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android16libgui_interface4hook13registerClassERNSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPFPvvENS2_4lessIS9_EENS7_INS2_4pairIKS9_SC_EEEEEERSG_SC_`, `_ZN7android16libgui_interface4hook15hook_module_glbC1Ev` (+107 more in diff JSON)
- Symbols changed `system/system/lib64/libgui.so`: -exports (3): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKmS2_S4_`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`, `_ZN7android3gui17BpSurfaceComposer35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS2_9allocatorIiEEEERKNS_2spINS0_23IRegionSamplingListenerEEE`; +imports (3): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEm`; +exports (115): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKmS2_S4_PKc`, `_ZN7android14UniReportEventEiii`, `_ZN7android15BufferQueueCore19recordAcquireBufferEv`, `_ZN7android15BufferQueueCore19recordEnqueuedFrameEb`, `_ZN7android16TransactionState16setPerfFrameDataEllll`, `_ZN7android16libgui_interface4hook11newInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android16libgui_interface4hook13registerClassERNSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPFPvvENS2_4lessIS9_EENS7_INS2_4pairIKS9_SC_EEEEEERSG_SC_`, `_ZN7android16libgui_interface4hook15hook_module_glbC1Ev` (+107 more in diff JSON)
- Symbols changed `system_ext/lib64/libapu_mdw.so`: +imports (6): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__14stoiERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `_ZNSt3__19to_stringEj`, `_ZdlPvm`, `__cxa_rethrow`; +exports (30): `_ZN10ApuMdw_2_012apusysCmd_v612createSubCmdE18apusys_device_type`, `_ZN10ApuMdw_2_012apusysCmd_v612printPrivateEv`, `_ZN10ApuMdw_2_012apusysCmd_v617setDependencyPackEPNS_12apusysSubCmdES2_`, `_ZN10ApuMdw_2_012apusysCmd_v622createExecuteOrderListEv`, `_ZN10ApuMdw_2_012apusysCmd_v66submitEim`, `_ZN10ApuMdw_2_012apusysCmd_v68setParamE21apusys_cmd_param_typem`, `_ZN10ApuMdw_2_012apusysCmd_v69constructEv`, `_ZN10ApuMdw_2_012apusysCmd_v6C1EPNS_13apusysSessionE` (+22 more in diff JSON); -imports (3): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZdlPv`, `atoi`
- Symbols changed `system_ext/lib/libjpeg-alpha.so`: -exports (1): `_libjpeg32_995F66FC13E557DD0AA96B8AF6A1FF7B591F0279BED0E7A4C4A938E5704D1F96`; +imports (5): `__system_property_get`, `atrace_async_begin_body`, `atrace_async_end_body`, `atrace_get_enabled_tags`, `strtol`; +exports (4): `_libjpeg32_E9D1DB590BF6E4A5E8C66A8872561182`, `jpeg_binding_core_mask`, `jpeg_trace_async_begin`, `jpeg_trace_async_end`; -imports (1): `memcpy`
- Symbols changed `system_ext/lib64/libjpeg-alpha.so`: -exports (1): `_libjpeg64_995F66FC13E557DD0AA96B8AF6A1FF7B591F0279BED0E7A4C4A938E5704D1F96`; +imports (5): `__system_property_get`, `atrace_async_begin_body`, `atrace_async_end_body`, `atrace_get_enabled_tags`, `strtol`; +exports (4): `_libjpeg64_E9D1DB590BF6E4A5E8C66A8872561182`, `jpeg_binding_core_mask`, `jpeg_trace_async_begin`, `jpeg_trace_async_end`
- Symbols changed `system/system/lib/libmediaplayerservice.so`: +imports (6): `AIBinder_getCallingUid`, `_ZN7android8String165setToERKS0_`, `_ZNK7android12MetaDataBase8toStringEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEjjjjjjPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEd`; +exports (3): `_ZN7android18GameSpeedblacklistE`, `_ZN7android23createImageDecoder_implERKNS_7AStringERKNS_2spINS_8MetaDataEEEPjRKNS3_INS_12IMediaSourceEEE`, `_ZN7android26chooseDecoderMimeType_implERKNS_2spINS_8MetaDataEEEPjb`
- Symbols changed `system/system/lib64/libmediaplayerservice.so`: +imports (6): `AIBinder_getCallingUid`, `_ZN7android8String165setToERKS0_`, `_ZNK7android12MetaDataBase8toStringEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEd`; +exports (3): `_ZN7android18GameSpeedblacklistE`, `_ZN7android23createImageDecoder_implERKNS_7AStringERKNS_2spINS_8MetaDataEEEPjRKNS3_INS_12IMediaSourceEEE`, `_ZN7android26chooseDecoderMimeType_implERKNS_2spINS_8MetaDataEEEPjb`
- Symbols changed `system_ext/xbin/system_perf_init`: +imports (6): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE6sentryC1ERS3_b`, `_ZNSt3__114basic_iostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__14stoiERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`; -imports (2): `sscanf`, `strcmp`
- Symbols changed `system_ext/lib64/libaudioflingerimpl.so`: -exports (3): `_ZN3Csd10processCsdEPcmiii`, `_ZN7android14AudioScheduler23addAudioStreamInfoIteamEiiPKcRNSt3__113unordered_mapIiNS_15AudioStreamInfoENS3_4hashIiEENS3_8equal_toIiEENS3_9allocatorINS3_4pairIKiS5_EEEEEENS_7sched_tE`, `_ZN7android16AudioFlingerImpl10processCsdEPcmjjj`; +imports (2): `_ZNSt3__16chrono12system_clock3nowEv`, `_ZNSt3__16chrono12system_clock9to_time_tERKNS0_10time_pointIS1_NS0_8durationIxNS_5ratioILl1ELl1000000EEEEEEE`; +exports (6): `_ZN3Csd10processCsdEPcmiiib`, `_ZN7android14AudioScheduler20setUpCpuPriorityOnlyEiiii`, `_ZN7android14AudioScheduler23addAudioStreamInfoIteamEiiPKcRNSt3__113unordered_mapIiNS_15AudioStreamInfoENS3_4hashIiEENS3_8equal_toIiEENS3_9allocatorINS3_4pairIKiS5_EEEEEENS_7sched_tENS_12streamInfo_tE`, `_ZN7android14AudioScheduler25getCurrentTimestampStringEv`, `_ZN7android16AudioFlingerImpl10processCsdEPcmjjjb`, `_ZN7android16AudioPerfManager21PLKAquirePriorityOnlyEPcii`; -imports (3): `_ZN7android24audiozoom_device_productE`, `sched_setscheduler`, `xlog_parse_app_name`
- ... and 136 more symbol-changed binaries in diff JSON

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 13 | 0 | 15 | 241 | 0 |
| `odm` | 0 | 0 | 37 | 1144 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 12 | 13 | 138 | 1693 | 88 |
| `system` | 117 | 34 | 1022 | 3081 | 700 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 211 | 20 | 691 | 1987 | 453 |
| `vendor` | 1 | 0 | 32 | 6023 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |

> Note: 3 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `init_and_fstab:system/system/etc/init/hw/init.rc, native_binaries:added_md_list, native_binaries:symbols_changed_md_list`.
