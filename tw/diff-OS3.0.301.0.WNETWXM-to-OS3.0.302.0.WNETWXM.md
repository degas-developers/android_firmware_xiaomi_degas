# Firmware Diff: `OS3.0.301.0.WNETWXM` -> `OS3.0.302.0.WNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| Build Date | 2026-05-06 | 2026-06-11 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-04-01 | 2026-06-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (40 build-metadata props) |
| VINTF HAL changes | 1 |
| APKs added / removed / updated | +0 / -1 / ~125 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +23 / -13 / ~1580 (15144 unchanged, 1053 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~2 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~4 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 4 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/binder_prio.ko`
- Changed: `vendor_dlkm/lib/modules/mtk_fpsgo.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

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
-ro.bootimage.build.date=Wed May  6 19:37:01 CST 2026
-ro.bootimage.build.date.utc=1778067421
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys
+ro.bootimage.build.date=Thu Jun 11 21:40:17 CST 2026
+ro.bootimage.build.date.utc=1781185217
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.301.0.WNETWXM
+ro.bootimage.build.version.incremental=OS3.0.302.0.WNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `242ad7ab85a1` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `7fdd73376b31` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `6adaad09d4ef` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e288940b0f24` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `643f8e46dff3` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `d0d1c560ba77` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `12289e29ead3` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `f4996573bb82` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `1f6259175498` | - |
| `images/crclist.txt` | changed | 578 B | 576 B | -2 B | `0b8cb747978f` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `d67cde3b268c` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `87fa87aaaef3` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `cbdfbd4e6a32` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `5e3fa7b0a956` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `71401c8b6e61` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `bfbab0bf13e7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `108626d31862` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `c58e337dad0f` | `84c6ff760_202605061144` -> `84c6ff760_202606111340` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `ccd246a4724c` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `db28482cadf6` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `c47811503264` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +1.5 KiB | `b34b5d888ff3` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `704530bca841` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `0c12f3aea820` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `cfcb5e65a9c5` | `20260506-114436` -> `20260611-134009` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `371c2a54e42b` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `f5d0fa74ee56` | - |
| `images/sparsecrclist.txt` | changed | 792 B | 801 B | +9 B | `4ada53cf5a07` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `b4a984191220` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `3a1c46fc1e39` | - |
| `images/super.img` | changed | 7.98 GiB | 8.02 GiB | +38.37 MiB | `af496677eb39` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `01b108aa7a9e` | - |
| `images/userdata.img` | changed | 515.34 MiB | 515.34 MiB | 0 B | `848adc364917` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `925b7672e91c` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f89907aabcff` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f843545adb55` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `2175da89d949` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `7f3e3d72ce1d` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `ac8a6be39735` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x39c8d5f8
-init_boot_a 0x3382505f
-mcupm_a 0xd31c4efc
-mcf_ota_a 0xfbc32324
-gz_a 0xd3512d15
-spmfw_a 0xb7ca34d2
-mvpu_algo_a 0xcec41f79
-pi_img_a 0xfb24a165
-connsys_bt_a 0x86190558
-connsys_gnss_a 0xa12eb8b7
-vbmeta_vendor_a 0xce3c9bfa
-connsys_wifi_a 0xcf2c1d57
-preloader2 0xac35606c
-dtbo_a 0x98ce97b
-gpueb_a 0x39111d5
-vbmeta_a 0x9243e672
-scp_a 0xf7305f36
-boot_a 0xa68d25cd
-preloader1 0xac35606c
-lk_a 0xfb3f9c88
-ccu_a 0x6faa36ea
-vcp_a 0xe5321e94
-apusys_a 0x697dc79
-dpm_a 0xaf07be3e
-sspm_a 0x933ea649
-tee_a 0xe3e96d23
-vbmeta_system_a 0xe3ce47b9
-logo_a 0x4bdc4627
+vendor_boot_a 0x41405824
+init_boot_a 0xbb2be0ba
+mcupm_a 0x73ddb317
+mcf_ota_a 0x854c0e46
+gz_a 0x360f34
+spmfw_a 0xd6d202d
+mvpu_algo_a 0x4574435e
+pi_img_a 0x24597329
+connsys_bt_a 0x2e0c89ee
+connsys_gnss_a 0xf8fbdc20
+vbmeta_vendor_a 0xc25ace44
+connsys_wifi_a 0x57c445f9
+preloader2 0x472c63ef
+dtbo_a 0xd0d919e9
+gpueb_a 0x6252ee08
+vbmeta_a 0x620f3156
+scp_a 0x8d250d69
+boot_a 0x4d8f36fc
+preloader1 0x472c63ef
+lk_a 0xa9f2fc90
+ccu_a 0xdc43d6be
+vcp_a 0xe7a5d6ab
+apusys_a 0xb4ffa70c
+dpm_a 0x462f14ae
+sspm_a 0x898562e
+tee_a 0x95b0a30
+vbmeta_system_a 0xe5dced6d
+logo_a 0x70105157
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 64 0xaef6735d 0x10ad5a47 0x2d571572 0xf54af942 0xb4bcae4d 0x3efa2400 0x9d560be0 0x88e5ea44 0x73e69516 0xf79ef9fb 0x32fe46f1 0xdce50a59 0xa50b774c 0x55a1e9f0 0xaf970b30 0x75fdbaa7 0xf876592e 0x6e868df4 0xc2f4bfde 0x557b9f76 0x3211536b 0xb3d85a93 0x5c31c92a 0x1ddcecd 0xed8ffd78 0xf3721877 0x40e3ec76 0x6579742a 0x391f4785 0x984e5594 0x49c7e03f 0x15cc45f5 0xb02bb943 0x116292e0 0x8904a747 0x72af6746 0x5607065a 0x700d4866 0xf01b2ac9 0xdc35f1d5 0xf57d585 0x322e5ecc 0x6edd407c 0x5bf40009 0xccb0c35d 0x2029294d 0x68a30d19 0x591b1c92 0x79f00bb4 0x30909190 0x65fed2f3 0x438d2b90 0x3a90df58 0x394d59dd 0x399fbc11 0xb919193f 0xb15b20d8 0x96dcc4dc 0x9ae0632c 0x26c3679c 0xe9bc29b0 0x5dc651b4 0x4c8e1be1 0xe4506d53
-userdata 5 0x2d76ec06 0x79295f72 0xe59a7adc 0x1eb51f33 0x5363fb35
+super 65 0x9d94ba66 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xaf0cbd8 0xb3b3baf5 0xe91aa896 0x5a646471 0xa09beb74 0xbb881abb 0x7bd785b6 0x68fc6b96 0xd30c2024 0xdf7fe482 0xe163e554 0x23d621e1 0x9f910259 0xfc5601e3 0xf11c9444 0x3a174eda 0xaf257023 0x3b53c2dc 0x5028f6e 0xb94c0fa3 0x55038389 0xa27a2642 0x1ad06da9 0x7c9e53bf 0xa2ad05ea 0x2b53c6f7 0x5c90ae44 0xe69d02c4 0xe6d7e279 0x838d0f44 0x793ca258 0xa869ddd 0xa119a849 0xc64f121e 0x59e4b338 0xa40b5d3e 0x800d7dc 0x1099be96 0x89baea2a 0xa133b093 0x817f8fab 0xb30a99dd 0xda8698b2 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0xccabe8fa 0xc7b8fc82 0x168813bd 0x834238ab 0x655e478a 0x731b5673 0x353ed6c3 0xceacbd7d 0x6009fe40 0xab201c2f 0xceb608df 0x77662ee1
+userdata 5 0xe63989ab 0x79295f72 0xe59a7adc 0x1eb51f33 0x5363fb35
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 655.32 MiB | 669.82 MiB | +14.49 MiB | 219 -> 217 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.48 MiB | +4.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.16 GiB | 3.18 GiB | +18.17 MiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 838.84 MiB | 839.62 MiB | +800.0 KiB | 4220 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 903.62 MiB | 908.62 MiB | +5.01 MiB | 2889 -> 2896 |
| `vendor` | `main_a` | unchanged | 1.60 GiB | 1.60 GiB | 0 B | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.beta` | added | - | `false` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `mi_ext` | `ro.mi.xms.version.incremental` | changed | `C07` | `C09` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202512` | `16_202603` |
| `system` | `ro.build.version.security_patch` | changed | `2026-04-01` | `2026-06-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed May  6 11:36:16 UTC 2026` | `Thu Jun 11 13:34:42 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1778067376` | `1781184882` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed May  6 11:36:16 UTC 2026` | `Thu Jun 11 13:34:42 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1778067376` | `1781184882` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `product` | `ro.product.build.date` | `Wed May  6 19:37:48 CST 2026` | `Thu Jun 11 21:41:09 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1778067468` | `1781185269` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `system` | `ro.build.date` | `Wed May  6 19:37:01 CST 2026` | `Thu Jun 11 21:40:17 CST 2026` |
| `system` | `ro.build.date.utc` | `1778067421` | `1781185217` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.301.0.WNETWXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1094601-kmc74-qrwx3-j9q8z` | `pangu-build-component-system-656694-2b5vk-gm2cc-7gqkr` |
| `system` | `ro.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `system` | `ro.system.build.date` | `Wed May  6 19:37:01 CST 2026` | `Thu Jun 11 21:40:17 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1778067421` | `1781185217` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed May  6 11:36:16 UTC 2026` | `Thu Jun 11 13:34:42 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1778067376` | `1781184882` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed May  6 19:37:01 CST 2026` | `Thu Jun 11 21:40:17 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1778067421` | `1781185217` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Wed May  6 11:36:16 UTC 2026` | `Thu Jun 11 13:34:42 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1778067376` | `1781184882` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed May  6 11:36:16 UTC 2026` | `Thu Jun 11 13:34:42 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1778067376` | `1781184882` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.301.0.WNETWXM` | `OS3.0.302.0.WNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.301.0.WNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:com.google.android.moseyservice` (format=aidl;transport=;versions=;fqnames=)
- Init `.rc` & `fstab`: +1 / -0 / ~7 files
- SELinux policy: types +5/-0, attributes +5/-0, allow rules 24832 -> 24887 (+55), contexts +6/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~7)</summary>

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

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -11,9 +11,6 @@
     task_profiles DisplayPerformance
     # END Performance_PerformanceEnhance
-    # MIUI ADD: Performance_UnfairMem
-    writepid /proc/mi_mem_engine/sf_pid
-    # END Performance_UnfairMem
     # MIUI ADD: Performance_TurboSched
-    writepid /sys/module/metis/parameters/common_persist_vip_task
+    writepid /sys/module/metis/parameters/common_persist_vip_task /proc/mi_mem_engine/sf_pid
     # END Performance_TurboSched
 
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
<summary>APK & APEX changes (+0 / -1 / ~127)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.payment` | removed | `1.15.0-global` | -15.39 MiB |
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | +12.0 KiB |
| apk | `com.android.contacts` | updated | `17.20.10.36` -> `17.20.10.44` | +52.0 KiB |
| apk | `com.android.incallui` | updated | `31.01.02` -> `31.01.05` | 0 B |
| apk | `com.android.mms` | updated | `17.0.1.46-gl` -> `17.0.2.32-gl` | -430.8 KiB |
| apk | `com.android.soundrecorder` | updated | `7.8.6` -> `7.8.9.3-bc34f3e22` | +356.9 KiB |
| apk | `com.google.android.as` | updated | `B.9.playstore.oemfull.791909054` -> `B.19.playstore.oemfull.836618692` | +454.9 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.811839831` -> `1.0.release.836669443` | +6.32 MiB |
| apk | `com.mi.global.bbs` | updated | `5.4.23` -> `5.4.37` | +2.25 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.47.1.2-gn` -> `14.54.0.1-gn` | +27.18 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.47` -> `13.33.48` | +80.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.7.0` -> `16.2.8.0` | +16.0 KiB |
| apk | `com.miui.euicc` | updated | `4.0.7.1` -> `4.0.8.1` | 0 B |
| apk | `com.miui.huanji` | updated | `4.5.5.5` -> `4.5.6.2` | +393.3 KiB |
| apk | `com.miui.tsmclient` | updated | `25.05.27.1.g` -> `26.04.07.1.g` | +1.94 MiB |
| apk | `com.miui.yellowpage` | updated | `23.0.260309` -> `23.0.260506` | -163.8 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.1.4` -> `G-17.1.8` | +208.2 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.92` -> `2.5.03` | +8.0 KiB |
| apk | `com.android.camera` | updated | `6.4.000420.1` -> `6.4.000470.0` | +1.24 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.chrome` | updated | `140.0.7339.207` -> `143.0.7499.192` | +5.09 MiB |
| apk | `com.android.deskclock` | updated | `17.45.0` -> `17.61.0` | +128.6 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | -6.4 KiB |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `3.0.4.32-global` -> `3.0.5.14-global` | +1.48 MiB |
| apk | `com.android.updater` | updated | `9.3.1` -> `9.3.5` | +42.7 KiB |
| apk | `com.android.vending` | updated | `48.9.30-31 [0] [PR] 834517506` -> `50.1.33-29 [0] [PR] 867780628` | +2.69 MiB |
| apk | `com.bsp.catchlog` | updated | `1.3.7` -> `1.4.7` | +210.9 KiB |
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
| apk | `com.miui.securitycenter` | updated | `12.4.5-260310.1.1` -> `12.6.1-260422.1.1` | +34.3 KiB |
| apk | `com.miui.securitycore` | updated | `3.2.9-3-260224` -> `3.3.9-3-260514` | +348.8 KiB |
| apk | `com.miui.thirdappassistant` | updated | `5.6-global` -> `5.8-global` | -570.7 KiB |
| apk | `com.miui.touchassistant` | updated | `16.0.1.8.0` -> `16.0.1.9.0` | 0 B |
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
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | +40.6 KiB |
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
<summary>Native ELF binaries & shared libraries (+12 / -3 / 34 DT_NEEDED changed, 252 rebuilt)</summary>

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
| `mi_ext` | 2 | 4 | 22 | 193 | 0 |
| `odm` | 0 | 0 | 21 | 1160 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 6 | 173 | 1664 | 99 |
| `system` | 5 | 0 | 770 | 3450 | 595 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 10 | 3 | 567 | 2319 | 359 |
| `vendor` | 0 | 0 | 20 | 6036 | 0 |
| `vendor_dlkm` | 0 | 0 | 5 | 248 | 0 |
