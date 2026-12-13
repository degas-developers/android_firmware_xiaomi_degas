# Firmware Diff: `OS3.0.4.0.WNETWXM` -> `OS3.0.301.0.WNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| Build Date | 2026-03-21 | 2026-05-06 |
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
| Functional property changes (metadata churn) | 19 functional (40 build-metadata props) |
| VINTF HAL changes | 4 |
| APKs added / removed / updated | +1 / -2 / ~100 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +342 / -67 / ~1934 (14461 unchanged, 1239 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Fri Mar 20 23:43:34 CST 2026
-ro.bootimage.build.date.utc=1774021414
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETWXM:user/release-keys
+ro.product.exaid.supported=false
+ro.bootimage.build.date=Wed May  6 19:37:01 CST 2026
+ro.bootimage.build.date.utc=1778067421
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.4.0.WNETWXM
+ro.bootimage.build.version.incremental=OS3.0.301.0.WNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `d78900922598` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `951bd397c28d` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `27739f98bb4d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `ef611e1958c0` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `c3008b64df38` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `7f5f9fcc345b` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `85e189b88838` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `d1dfb6fc4b8f` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `a12a221fdc08` | - |
| `images/crclist.txt` | changed | 579 B | 578 B | -1 B | `d2fbc68c5e61` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `86ca0c9b6658` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `148efce7bb70` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c4bb337a3e2e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `3f6653723be1` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `84ca5021f632` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `13b1bface1fd` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `1435aa504afb` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `256044b699db` | `84c6ff760_202603201542` -> `84c6ff760_202605061144` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `a1fbedcf3c07` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `a2750dfaee72` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `bc626521b7e1` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -4.5 KiB | `1185cbc9a947` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `07532bcdf80a` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `6cb8788dafb0` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `9fda2684c676` | `20260320-154247` -> `20260506-114436` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `b849a135a5a2` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `7cacf2e753bd` | - |
| `images/sparsecrclist.txt` | changed | 792 B | 792 B | 0 B | `68562e6af68d` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `df05f4035d8e` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `89600bdae5e4` | - |
| `images/super.img` | changed | 7.93 GiB | 7.98 GiB | +46.34 MiB | `12f466e723d4` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `76fbe2253ccb` | - |
| `images/userdata.img` | changed | 515.34 MiB | 515.34 MiB | 0 B | `47cbfffcd8fa` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `eb3b152eca29` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `7d57e214a037` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `a7d8e09003e0` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `77a3b42c9288` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `291a23293793` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `04b4d5188c60` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x4c8c7739
-init_boot_a 0x218dfb61
-mcupm_a 0xc684770d
-mcf_ota_a 0x7f1de384
-gz_a 0x10d426ce
-spmfw_a 0x7a0c815
-mvpu_algo_a 0x20ea7797
-pi_img_a 0x9e98cb1f
-connsys_bt_a 0xca6df25c
-connsys_gnss_a 0xc75391fc
-vbmeta_vendor_a 0x824365ae
-connsys_wifi_a 0x264ea289
-preloader2 0xf2decac3
-dtbo_a 0x25d7225f
-gpueb_a 0xc921b515
-vbmeta_a 0x5780baa
-scp_a 0xf031cd1a
-boot_a 0x5a93a974
-preloader1 0xf2decac3
-lk_a 0x29ebd2c8
-ccu_a 0x1d13d757
-vcp_a 0xfe745c92
-apusys_a 0x6c987744
-dpm_a 0xd973c0c0
-sspm_a 0x9e55b99b
-tee_a 0x745e5421
-vbmeta_system_a 0x53954800
-logo_a 0x561aeb40
+vendor_boot_a 0x39c8d5f8
+init_boot_a 0x3382505f
+mcupm_a 0xd31c4efc
+mcf_ota_a 0xfbc32324
+gz_a 0xd3512d15
+spmfw_a 0xb7ca34d2
+mvpu_algo_a 0xcec41f79
+pi_img_a 0xfb24a165
+connsys_bt_a 0x86190558
+connsys_gnss_a 0xa12eb8b7
+vbmeta_vendor_a 0xce3c9bfa
+connsys_wifi_a 0xcf2c1d57
+preloader2 0xac35606c
+dtbo_a 0x98ce97b
+gpueb_a 0x39111d5
+vbmeta_a 0x9243e672
+scp_a 0xf7305f36
+boot_a 0xa68d25cd
+preloader1 0xac35606c
+lk_a 0xfb3f9c88
+ccu_a 0x6faa36ea
+vcp_a 0xe5321e94
+apusys_a 0x697dc79
+dpm_a 0xaf07be3e
+sspm_a 0x933ea649
+tee_a 0xe3e96d23
+vbmeta_system_a 0xe3ce47b9
+logo_a 0x4bdc4627
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 64 0x9fa8dde1 0x10ad5a47 0x1a17e858 0xa2720832 0xefa94e06 0xa981c9e6 0xa53a3893 0x7b1843be 0x6ab06726 0xfe4d8415 0xa29ae234 0xd0d006dd 0xd348fb39 0xdbc0a3c9 0x9c2d3d28 0xca5b7e9b 0x2b958c5a 0xc7d5a89b 0xd078c4a 0xcbd55443 0x59e722d1 0xf45a4fd1 0x324e6d25 0x8f7f5a5f 0x81af6589 0xa71b8ec7 0xea44418 0x173a2863 0xdeedf37a 0xb3c57c7a 0xd010d403 0x61a019f0 0xba83c1b3 0xd4519822 0xf3555df4 0xc93ff6a1 0x44b75212 0x64d1dc37 0xcf74ffd1 0xc2d677c2 0xad200add 0xf3b1e943 0x6d4a823a 0xf4d270b7 0xd6933c94 0xdbdd3c0f 0x8f079ea4 0xf5ac71cb 0x614d044c 0xa5b344c1 0x3d58070f 0xcd1b49b0 0x1e307312 0x1b864fe3 0x3ab89227 0xaecedd0d 0xaa09481c 0xf007323e 0xba58929c 0xb8786019 0x48c7fb5b 0x1122c4b7 0x70e56f91 0xbc275e68
-userdata 5 0xcbffc864 0x79295f72 0xe59a7adc 0x1eb51f33 0x5363fb35
+super 64 0xaef6735d 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0x9d560be0 0x88e5ea44 0x73e69516 0xf79ef9fb 0x32fe46f1 0xdce50a59 0xa50b774c 0x55a1e9f0 0xaf970b30 0x75fdbaa7 0xf876592e 0x6e868df4 0xc2f4bfde 0x557b9f76 0x3211536b 0xb3d85a93 0x5c31c92a 0x1ddcecd 0xed8ffd78 0xf3721877 0x40e3ec76 0x6579742a 0x391f4785 0x984e5594 0x49c7e03f 0x15cc45f5 0xb02bb943 0x116292e0 0x8904a747 0x72af6746 0x5607065a 0x700d4866 0xf01b2ac9 0xdc35f1d5 0xf57d585 0x322e5ecc 0x6edd407c 0x5bf40009 0xccb0c35d 0x2029294d 0x68a30d19 0x591b1c92 0x79f00bb4 0x30909190 0x65fed2f3 0x438d2b90 0x3a90df58 0x394d59dd 0x399fbc11 0xb919193f 0xb15b20d8 0x96dcc4dc 0x9ae0632c 0x26c3679c 0xe9bc29b0 0x5dc651b4 0x4c8e1be1 0xe4506d53
+userdata 5 0x2d76ec06 0x79295f72 0xe59a7adc 0x1eb51f33 0x5363fb35
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 652.36 MiB | 655.32 MiB | +2.96 MiB | 218 -> 219 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.48 MiB | +16.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.15 GiB | 3.16 GiB | +14.14 MiB | 1844 -> 1843 |
| `system` | `main_a` | resized | 832.29 MiB | 838.84 MiB | +6.55 MiB | 4137 -> 4220 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.84 MiB | 903.62 MiB | +22.78 MiB | 2698 -> 2889 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +20.0 KiB | 6055 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | changed | `3` | `4` |
| `mi_ext` | `ro.ai.os.version.name` | changed | `OS3.0` | `OS3.1` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `mi_ext` | `ro.mi.xms.version.incremental` | added | - | `C07` |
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
| `odm` | `ro.odm.build.date` | `Fri Mar 20 15:37:30 UTC 2026` | `Wed May  6 11:36:16 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1774021050` | `1778067376` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Mar 20 15:37:30 UTC 2026` | `Wed May  6 11:36:16 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1774021050` | `1778067376` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `product` | `ro.build.version.incremental` | - | `OS3.0.301.0.WNETWXM` |
| `product` | `ro.product.build.date` | `Fri Mar 20 23:43:53 CST 2026` | `Wed May  6 19:37:48 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1774021433` | `1778067468` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `system` | `ro.build.date` | `Fri Mar 20 23:43:34 CST 2026` | `Wed May  6 19:37:01 CST 2026` |
| `system` | `ro.build.date.utc` | `1774021414` | `1778067421` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.4.0.WNETWXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.301.0.WNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-498742-jhmtt-jrq7l-rqf0j` | `pangu-build-component-system-1094601-kmc74-qrwx3-j9q8z` |
| `system` | `ro.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `system` | `ro.system.build.date` | `Fri Mar 20 23:43:34 CST 2026` | `Wed May  6 19:37:01 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1774021414` | `1778067421` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Mar 20 15:37:30 UTC 2026` | `Wed May  6 11:36:16 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1774021050` | `1778067376` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Mar 20 23:43:34 CST 2026` | `Wed May  6 19:37:01 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1774021414` | `1778067421` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Mar 20 15:37:30 UTC 2026` | `Wed May  6 11:36:16 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1774021050` | `1778067376` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Mar 20 15:37:30 UTC 2026` | `Wed May  6 11:36:16 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1774021050` | `1778067376` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.4.0.WNETWXM` | `OS3.0.301.0.WNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.4.0.WNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` |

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
<summary>APK & APEX changes (+1 / -2 / ~103)</summary>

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
| apk | `com.android.soundrecorder` | updated | `7.8.3` -> `7.8.6` | +397.6 KiB |
| apk | `com.mi.appfinder` | updated | `1.5.9` -> `1.5.11` | +1.27 MiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.250708` -> `2.0.250811` | +4.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.90` -> `2.4.92` | -8.3 KiB |
| apk | `com.xiaomi.mipicks` | updated | `602-11.2.3.1` -> `602-12.4.5.1` | -810.0 KiB |
| apk | `android.auto_generated_characteristics_rro` | updated | `16` -> `16` | +157.5 KiB |
| apk | `com.android.camera` | updated | `6.4.000320.1` -> `6.4.000420.1` | +137.4 KiB |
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
| apk | `com.mi.globallayout` | updated | `3.1.0.69` -> `3.1.0.70` | 0 B |
| apk | `com.milink.service` | updated | `17.1.3.1.2602042107-global` -> `17.2.0.3.2602061927-global` | +17.6 KiB |
| apk | `com.miui.aod` | updated | `DEV-2327.0.0.1-03022115` -> `DEV-2328.0.0.1-03112240` | +24.4 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.7.3` -> `17.0.7.10` | +3.8 KiB |
| apk | `com.miui.cit` | updated | `1.6.2` -> `1.6.6` | +21.1 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-7` -> `1.20.2.5-8` | 0 B |
| apk | `com.miui.gallery` | updated | `4.3.1.6-global` -> `4.3.1.9-global` | +4.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `2.1.0.6-global` -> `2.3.0.5-global` | +15.32 MiB |
| apk | `com.miui.mishare.connectivity` | updated | `4.11.2.global` -> `4.13.2.global` | +260.1 KiB |
| apk | `com.miui.msa.global` | updated | `2026.02.26.00-release` -> `2026.03.13.00-release` | +368.0 KiB |
| apk | `com.miui.notification` | updated | `2.1.0.35.0` -> `2.1.0.68.0` | +72.9 KiB |
| apk | `com.miui.qr` | updated | `2025_11_04_10_42` -> `2026_03_20_12_30` | +4.0 KiB |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.10.0` -> `4.15.3.0.0` | +56.1 KiB |
| apk | `com.miui.securitycenter` | updated | `12.4.1-260309.1.1` -> `12.4.5-260310.1.1` | +574.6 KiB |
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
<summary>Native ELF binaries & shared libraries (+229 / -15 / 33 DT_NEEDED changed, 495 rebuilt)</summary>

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
| `mi_ext` | 1 | 0 | 11 | 207 | 0 |
| `odm` | 0 | 0 | 37 | 1144 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 12 | 13 | 135 | 1696 | 86 |
| `system` | 117 | 34 | 1022 | 3081 | 700 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 211 | 20 | 691 | 1987 | 453 |
| `vendor` | 1 | 0 | 30 | 6025 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |

> Note: 2 diff hunk/table section(s) were truncated in Markdown/JSON (`init_and_fstab:system/system/etc/init/hw/init.rc, native_binaries:added_md_list`).
