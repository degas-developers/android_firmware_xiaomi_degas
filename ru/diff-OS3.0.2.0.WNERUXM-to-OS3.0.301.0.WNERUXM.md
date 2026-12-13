# Firmware Diff: `OS3.0.2.0.WNERUXM` -> `OS3.0.301.0.WNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| Build Date | 2026-02-01 | 2026-05-06 |
| HyperOS | 3.0 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-02-01 | 2026-04-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 24 functional (40 build-metadata props) |
| VINTF HAL changes | 4 |
| APKs added / removed / updated | +2 / -2 / ~144 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +378 / -73 / ~2001 (14354 unchanged, 1260 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +7 / -0 / ~5 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~4 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~4 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 4 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/aee_aed.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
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
-ro.bootimage.build.date=Sun Feb  1 21:10:09 CST 2026
-ro.bootimage.build.date.utc=1769951409
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys
+ro.product.exaid.supported=false
+ro.bootimage.build.date=Wed May  6 20:46:35 CST 2026
+ro.bootimage.build.date.utc=1778071595
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNERUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.2.0.WNERUXM
+ro.bootimage.build.version.incremental=OS3.0.301.0.WNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `3bccd7906790` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `951bd397c28d` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `27739f98bb4d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `8688a74c4658` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `0598e479ee2e` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `7f5f9fcc345b` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `85e189b88838` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `d1dfb6fc4b8f` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `8d0a78287673` | - |
| `images/crclist.txt` | changed | 580 B | 577 B | -3 B | `fa06633047db` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `a187df8769bf` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `148efce7bb70` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `af2fc3ad0b48` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `3f6653723be1` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `84ca5021f632` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `96be90b351b7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `fb2dcc1f7c3b` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `aec4ee60b624` | `84c6ff760_202602011311` -> `84c6ff760_202605061246` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `a1fbedcf3c07` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `15fccee08036` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `bc626521b7e1` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -1.4 KiB | `b1405eff051a` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `8189d61231a5` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `6cb8788dafb0` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `0507d6e2c630` | `20260201-131146` -> `20260506-124621` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `2465ceb2e24b` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `f80737fc2e09` | - |
| `images/sparsecrclist.txt` | changed | 891 B | 899 B | +8 B | `c55774fabb2e` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `df05f4035d8e` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `89600bdae5e4` | - |
| `images/super.img` | changed | 7.99 GiB | 8.03 GiB | +37.90 MiB | `3549c0da2b2d` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `5c302a046b53` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `ad708e6452ff` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `80b5bef6e69f` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `cdc4bb9283b0` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `bb68f7e46be3` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `77a3b42c9288` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `34ace234d403` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `9eefd325d2e4` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x7d7de184
-init_boot_a 0x9c726293
-mcupm_a 0x47b2890a
-mcf_ota_a 0x827ab8f7
-gz_a 0x3e95fb52
-spmfw_a 0x8eda9f2a
-mvpu_algo_a 0xc3ed8750
-pi_img_a 0x6ee6b6d2
-connsys_bt_a 0x8a90d874
-connsys_gnss_a 0xf7e53a51
-vbmeta_vendor_a 0x60f0013d
-connsys_wifi_a 0xcc2c87df
-preloader2 0x2e4c1390
-dtbo_a 0x711da5d2
-gpueb_a 0x3ca467a3
-vbmeta_a 0x3ee1fc41
-scp_a 0xd10b6354
-boot_a 0x7a5444bb
-preloader1 0x2e4c1390
-lk_a 0xc9e1eb6c
-ccu_a 0xccedb73e
-vcp_a 0xfeb43853
-apusys_a 0x7b34da63
-dpm_a 0xeaf08d51
-sspm_a 0x4a1fcfbd
-tee_a 0x4505595e
-vbmeta_system_a 0xe32e691
-logo_a 0x8b99fc00
+vendor_boot_a 0x8b585b68
+init_boot_a 0xacf7e9e0
+mcupm_a 0xd31c4efc
+mcf_ota_a 0xeda16ed7
+gz_a 0x6be7a536
+spmfw_a 0xb7ca34d2
+mvpu_algo_a 0x9adbcb1b
+pi_img_a 0xfb24a165
+connsys_bt_a 0x86190558
+connsys_gnss_a 0xa12eb8b7
+vbmeta_vendor_a 0x2a973d52
+connsys_wifi_a 0xcf2c1d57
+preloader2 0xf84f37f6
+dtbo_a 0xb22c0706
+gpueb_a 0x39111d5
+vbmeta_a 0xba2457f7
+scp_a 0x11eec253
+boot_a 0xa5ff731f
+preloader1 0xf84f37f6
+lk_a 0x127f6f15
+ccu_a 0x955e2da6
+vcp_a 0xe5321e94
+apusys_a 0x697dc79
+dpm_a 0xaf07be3e
+sspm_a 0x933ea649
+tee_a 0xde5425
+vbmeta_system_a 0x66f5d648
+logo_a 0x4bdc4627
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 64 0xfc6d6a79 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0xe6be72c 0xec08556a 0x7601c1ba 0xa4d485e5 0xe7b1f0e9 0xa9a78539 0x6a001bfd 0xfee93a1b 0xf82aadb8 0x6dd26028 0x4f106c66 0xd9a5a577 0x4ca3f75a 0x8fffa716 0xad27480b 0xf6aa6e62 0xa4baa723 0xf8240e8f 0x18002139 0x15908179 0x8dc041fb 0x3ab55210 0x99b2ed79 0x33dadcc9 0xcdf83a6d 0x7c2b2ac5 0x8ece4871 0xa9ee1a54 0x3e52f395 0x48c20bfb 0xeef2a073 0xc0161b6d 0x614090c7 0x7de7d59f 0xef06ac77 0x9c482401 0x6b8983f0 0x6ffb47f7 0xab3f079c 0x6768a8bd 0x4bd4a339 0x8cf99820 0x6fe47d9a 0x49c8d2aa 0x714d9d01 0xe6aeb1c3 0x81fb6a37 0x45d5c427 0x75350c86 0x4f6298d7 0xa89af4f8 0xd62c5bb4 0x58e588c 0x5dcd4f03 0xb5063e5f 0x97b4d40d 0x9adb8a89 0x17327868
-userdata 14 0x924cddfe 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
+super 65 0x1f239169 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0xba522cab 0xc0f31bb4 0x73e69516 0xf79ef9fb 0x32fe46f1 0xdce50a59 0xa50b774c 0x55a1e9f0 0xaf970b30 0x75fdbaa7 0xf876592e 0x6e868df4 0xc2f4bfde 0xca317a4 0x3211536b 0xb3d85a93 0x5c31c92a 0x1ddcecd 0xed8ffd78 0xf3721877 0x40e3ec76 0x6579742a 0x391f4785 0x984e5594 0x49c7e03f 0xc2c6721e 0x94a6d843 0x3869a52 0x869a8117 0x72af6746 0xd1a07f73 0xe3244d0 0xd681ab12 0xc76dd1aa 0xa42b455b 0x5132c6da 0x6a9970d2 0x6bbcfeb2 0x663e9c6e 0x8b01d8e0 0x23602a00 0x758e5db3 0x5648ed67 0x340b55e5 0x9d1c8f45 0xfc69a82a 0xee029be4 0x5ed2cfd 0x2d84bcee 0x2c9aff86 0xf2611498 0x9e9c1803 0x5b06eb14 0xc2718334 0x8ec8bdd6 0x9ab63c5c 0xd36df4f3 0xcd89bafc 0xb7ebe511
+userdata 14 0x17fd3a6f 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 683.57 MiB | 706.59 MiB | +23.02 MiB | 190 -> 215 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.48 MiB | +20.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.17 GiB | 3.16 GiB | -14.42 MiB | 1838 -> 1843 |
| `system` | `main_a` | resized | 832.29 MiB | 838.84 MiB | +6.55 MiB | 4137 -> 4220 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.84 MiB | 903.61 MiB | +22.78 MiB | 2698 -> 2889 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +8.0 KiB | 6055 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | -4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | added | - | `4` |
| `mi_ext` | `ro.ai.os.version.name` | added | - | `OS3.1` |
| `mi_ext` | `ro.ai.transparent.sandbox.enabled` | added | - | `true` |
| `mi_ext` | `ro.chg.lcd_backlight` | added | - | `true` |
| `mi_ext` | `ro.chg.usleep` | added | - | `5500` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `mi_ext` | `ro.mi.xms.version.incremental` | added | - | `C07` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `14` | `15` |
| `mi_ext` | `ro.video.micodecconfig.device` | added | - | `m23p_gl` |
| `product` | `persist.sys.turbosched.local.coreApp.enable` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.coreAppTop20.enable` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.csprotect.enable` | added | - | `6` |
| `product` | `persist.sys.turbosched.local.enable_v2` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.feature_list` | added | - | `wakeup` |
| `product` | `persist.sys.turbosched.local.policy_list` | added | - | `link,priority` |
| `product` | `persist.sys.turbosched.local.viptask.balance.enable` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202510_FRC` | `16_202512` |
| `product` | `vendor.zram.disable` | added | - | `1` |
| `system` | `ro.build.version.security_patch` | changed | `2026-02-01` | `2026-04-01` |
| `system` | `ro.mediatek.version.branch` | changed | `alps-mp-b0.mssi1.tc8sp2` | `alps-mp-b0.mssi1.tc8sp3` |
| `system` | `ro.mediatek.version.release` | changed | `alps-mp-b0.mp1.tc8sp2-V1` | `alps-mp-b0.mp1.tc8sp3-V1` |
| `system` | `ro.miui.audio.policy.engine.odm` | added | - | `true` |
| `system` | `ro.radio.device_type` | removed | `1` | - |
| `system_ext` | `ro.miui.ui.font.mi_fonts_customization_xml` | added | - | `/product/etc/mi_fonts_customization.xml` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Sun Feb  1 13:06:52 UTC 2026` | `Wed May  6 12:41:31 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1769951212` | `1778071291` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Sun Feb  1 13:06:52 UTC 2026` | `Wed May  6 12:41:31 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1769951212` | `1778071291` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `product` | `ro.build.version.incremental` | - | `OS3.0.301.0.WNERUXM` |
| `product` | `ro.product.build.date` | `Sun Feb  1 21:10:34 CST 2026` | `Wed May  6 20:47:24 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1769951434` | `1778071644` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `system` | `ro.build.date` | `Sun Feb  1 21:10:09 CST 2026` | `Wed May  6 20:46:35 CST 2026` |
| `system` | `ro.build.date.utc` | `1769951409` | `1778071595` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.2.0.WNERUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.301.0.WNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-960560-qdp6j-s6zcc-10m38` | `pangu-build-component-system-579960-whg6w-7kf0t-k5pt2` |
| `system` | `ro.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `system` | `ro.system.build.date` | `Sun Feb  1 21:10:09 CST 2026` | `Wed May  6 20:46:35 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1769951409` | `1778071595` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Sun Feb  1 13:06:52 UTC 2026` | `Wed May  6 12:41:31 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1769951212` | `1778071291` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Sun Feb  1 21:10:09 CST 2026` | `Wed May  6 20:46:35 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1769951409` | `1778071595` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Sun Feb  1 13:06:52 UTC 2026` | `Wed May  6 12:41:31 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1769951212` | `1778071291` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Sun Feb  1 13:06:52 UTC 2026` | `Wed May  6 12:41:31 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1769951212` | `1778071291` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.2.0.WNERUXM` | `OS3.0.301.0.WNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNERUXM:user/release-keys` |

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
<summary>APK & APEX changes (+2 / -2 / ~147)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miuix.editor` | added (moved from `system_ext`) | `16` | +6.00 MiB |
| apk | `com.xiaomi.aiservice` | added | `3.11.2_0b06116_260228_exp` | +9.05 MiB |
| apk | `com.android.messaging` | removed | `1.0.001` | -10.04 MiB |
| apk | `com.miuix.editor` | removed (moved to `product`) | `16` | -6.00 MiB |
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +2.35 MiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | +20.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | +140.0 KiB |
| apk | `cn.wps.xiaomi.abroad.lite` | updated | `2.6.6` -> `2.6.9` | +3.83 MiB |
| apk | `com.android.contacts` | updated | `17.20.10.29` -> `17.20.10.36` | +215.9 KiB |
| apk | `com.android.incallui` | updated | `5.0.1.164` -> `31.01.02` | +32.1 KiB |
| apk | `com.android.mms` | updated | `17.0.1.16-gl` -> `17.0.1.46-gl` | +301.0 KiB |
| apk | `com.android.soundrecorder` | updated | `6.1.2.8` -> `6.1.2.9` | +4.0 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `7.1.5R` -> `7.2.2R` | -4.73 MiB |
| apk | `com.mi.appfinder` | updated | `1.5.8` -> `1.5.11` | +1.21 MiB |
| apk | `com.mi.global.shop` | updated | `4.24.1` -> `4.29.0` | -3.23 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.6-gn` -> `14.47.1.2-gn` | -3.20 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.45` -> `13.33.47` | +4.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.4.0` -> `16.2.7.0` | +12.0 KiB |
| apk | `com.miui.euicc` | updated | `4.0.5.1` -> `4.0.7.1` | +4.0 KiB |
| apk | `com.miui.huanji` | updated | `4.5.4.6` -> `4.5.5.5` | -2.62 MiB |
| apk | `com.miui.videoplayer` | updated | `2025060105(MiVideo-GROM)` -> `2025060106(MiVideo-GROM)` | +172.0 KiB |
| apk | `com.miui.yellowpage` | updated | `23.0.251030` -> `23.0.260309` | +324.2 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.250708` -> `2.0.250811` | +4.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.0.10` -> `G-17.1.4` | +244.0 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.22` -> `3.6.7.23` | +88.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.77` -> `2.4.92` | -4.9 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.47.03` -> `3.47.09` | +1.20 MiB |
| apk | `com.xiaomi.mipicks` | updated | `39.8.5.0` -> `602-12.4.5.1` | +311.5 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.21` -> `13.2204.25` | -1.47 MiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.838` -> `9.10.842` | -2.91 MiB |
| apk | `android.auto_generated_characteristics_rro` | updated | `16` -> `16` | +157.5 KiB |
| apk | `com.android.camera` | updated | `6.2.000800.1` -> `6.4.000420.1` | +6.42 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | +8.1 KiB |
| apk | `com.android.deskclock` | updated | `17.30.0` -> `17.45.0` | +160.0 KiB |
| apk | `com.android.hotwordenrollment.okgoogle` | updated | `16` -> `16` | 0 B |
| apk | `com.android.hotwordenrollment.xgoogle` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | +120.0 KiB |
| apk | `com.android.phone.auto_generated_characteristics_rro` | updated | `16` -> `16` | +8.2 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.10.21.101` -> `25.10.21.103` | +104.3 KiB |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `3.0.2.25-global` -> `3.0.4.32-global` | +315.4 KiB |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.android.updater` | updated | `9.1.7` -> `9.3.1` | +406.7 KiB |
| apk | `com.android.vending` | updated | `48.1.28-31 [0] [PR] 811267161` -> `48.9.30-31 [0] [PR] 834517506` | +2.94 MiB |
| apk | `com.google.android.apps.photos` | updated | `7.47.0.810631069` -> `7.59.0.856624550` | +4.32 MiB |
| apk | `com.google.android.marvin.talkback` | updated | `16.1.0.808839780` -> `16.2.0.855052621` | +2.25 MiB |
| apk | `com.google.android.overlay.gmsconfig.common` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.551000-stub` -> `1.2.558700-stub` | +162.0 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250022` -> `V1-250221` | -310.6 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.61` -> `3.1.0.70` | +93.5 KiB |
| apk | `com.milink.service` | updated | `17.1.1.2.2511131848-global` -> `17.2.0.3.2602061927-global` | +3.48 MiB |
| apk | `com.miui.accessibility` | updated | `V0.6.7.GL` -> `V0.7.5.GL` | +40.0 KiB |
| apk | `com.miui.aod` | updated | `DEV-2314.0.0.1-11251855` -> `DEV-2328.0.0.1-03112240` | +521.0 KiB |
| apk | `com.miui.backup` | updated | `7.0.0.8-OS3` -> `7.0.0.9-OS3` | +780.0 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.2.3` -> `17.0.7.10` | +417.8 KiB |
| apk | `com.miui.calculator` | updated | `16.1.2` -> `16.2.2` | +136.6 KiB |
| apk | `com.miui.cit` | updated | `1.5.4` -> `1.6.6` | +37.2 KiB |
| apk | `com.miui.cleaner` | updated | `1017.1.251107.release` -> `1025.1.260302.release` | -6.60 MiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.42.1` -> `1.12.1.6.42.6` | +90.4 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.6.83` -> `1.12.0.6.90` | +1.37 MiB |
| apk | `com.miui.core` | updated | `1.20.2.5-7` -> `1.20.2.5-8` | 0 B |
| apk | `com.miui.extraphoto` | updated | `2.1.0.1.0-global` -> `2.1.4.3.0-global` | +9.79 MiB |
| apk | `com.miui.gallery` | updated | `4.3.0.45-global` -> `4.3.1.9-global` | +494.8 KiB |
| apk | `com.miui.guardprovider` | updated | `2.1.1-20250604.1` -> `2.5.5-20251030.1` | +2.79 MiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.02.1877-12031011` -> `RELEASE-6.01.05.2258-03201802` | +368.8 KiB |
| apk | `com.miui.mediaeditor` | updated | `2.1.0.6-global` -> `2.3.0.5-global` | +15.32 MiB |
| apk | `com.miui.mediaviewer` | updated | `v2103251106(MediaViewer-Global-ROM)` -> `v2103260204(MediaViewer-Global-ROM)` | +264.7 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.35` -> `1.12.0.1.40` | 0 B |
| apk | `com.miui.mishare.connectivity` | updated | `4.0.3.global` -> `4.13.2.global` | +901.9 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20251117` -> `15-3.2-3-20260312` | +220.7 KiB |
| apk | `com.miui.miwallpaper` | updated | `5.3.4-ALPHA-12021949` -> `5.4.5-ALPHA-02251931` | +50.9 KiB |
| apk | `com.miui.msa.global` | updated | `2025.11.12.00-release` -> `2026.03.13.00-release` | +654.3 KiB |
| apk | `com.miui.notes` | updated | `2.3.2.7` -> `2.3.5.1` | +496.2 KiB |
| apk | `com.miui.notification` | updated | `1.1.8.62` -> `2.1.0.68.0` | +84.9 KiB |
| apk | `com.miui.phrase` | updated | `4.7.0` -> `4.7.4` | +20.0 KiB |
| apk | `com.miui.qr` | updated | `2025_11_04_10_42` -> `2026_03_20_12_30` | +4.0 KiB |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.3.0` -> `4.15.3.0.0` | +72.2 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.3.49-11252158` -> `RELEASE-1.6.2.11-02251424` | +1.46 MiB |
| apk | `com.miui.securityadd` | updated | `9.12.03-250829.1.1` -> `9.12.04-260121.1.1` | +40.0 KiB |
| apk | `com.miui.securitycenter` | updated | `12.0.6-251121.1.1` -> `12.4.5-260310.1.1` | +3.77 MiB |
| apk | `com.miui.securitycore` | updated | `3.1.9-3-251112` -> `3.2.9-3-260224` | -444.1 KiB |
| apk | `com.miui.settings.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.touchassistant` | updated | `16.0.1.2.0` -> `16.0.1.8.0` | +56.4 KiB |
| apk | `com.miui.weather2` | updated | `G-17.0.3.13` -> `G-17.0.3.19` | +76.0 KiB |
| apk | `com.xiaomi.account` | updated | `R-25.10.23.00` -> `R-25.10.23.03` | -2.4 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.8.1.60` -> `5.11.2.60` | +571.8 KiB |
| apk | `com.xiaomi.aicr` | updated | `3.0.8` -> `3.16.8` | -70.32 MiB |
| apk | `com.xiaomi.cameratools` | updated | `25.09.04.13.0` -> `25.11.27.11.0` | -1.4 KiB |
| apk | `com.xiaomi.continuity.sdkapp` | updated | `5.0.136.10.0625201` -> `5.1.135.10.1207192` | +311.0 KiB |
| apk | `com.xiaomi.discover` | updated | `25.07.21.846` -> `25.3.2.863` | +8.35 MiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `5.0.456.10` -> `5.1.143.10` | +639.7 KiB |
| apk | `com.xiaomi.mirror` | updated | `17.00.71-25.11.18.global` -> `17.01.13-02.28.global` | +456.5 KiB |
| apk | `com.xiaomi.misettings` | updated | `15.03.1103.10-phone` -> `16.3.260227.00` | +3.59 MiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.08.01-R` -> `26.01.20-R` | +3.28 MiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.250903` -> `1.2.251216` | -467 B |
| apk | `miui.systemui.plugin` | updated | `17.0.3.2.7` -> `17.1.4.22.0` | +1.38 MiB |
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
<summary>Native ELF binaries & shared libraries (+229 / -15 / 33 DT_NEEDED changed, 500 rebuilt)</summary>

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

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 25 | 0 | 31 | 159 | 0 |
| `odm` | 0 | 0 | 42 | 1139 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 24 | 19 | 178 | 1641 | 107 |
| `system` | 117 | 34 | 1022 | 3081 | 700 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 211 | 20 | 691 | 1987 | 453 |
| `vendor` | 1 | 0 | 32 | 6023 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |

> Note: 2 diff hunk/table section(s) were truncated in Markdown/JSON (`init_and_fstab:system/system/etc/init/hw/init.rc, native_binaries:added_md_list`).
