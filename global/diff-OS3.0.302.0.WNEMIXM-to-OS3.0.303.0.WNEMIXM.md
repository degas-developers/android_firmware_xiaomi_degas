# Firmware Diff: `OS3.0.302.0.WNEMIXM` -> `OS3.0.303.0.WNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| Build Date | 2026-06-08 | 2026-08-06 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-06-01 | 2026-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 3 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~12 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +0 / -0 / ~934 (15863 unchanged, 793 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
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
@@ -9,11 +9,11 @@
 ro.product.bootimage.name=missi
 ro.product.exaid.supported=false
-ro.bootimage.build.date=Mon Jun  8 10:35:26 CST 2026
-ro.bootimage.build.date.utc=1780886126
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEMIXM:user/release-keys
+ro.bootimage.build.date=Thu Aug  6 10:17:07 CST 2026
+ro.bootimage.build.date.utc=1785982627
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.302.0.WNEMIXM
+ro.bootimage.build.version.incremental=OS3.0.303.0.WNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `cf57088ab14e` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `fba1e1fd82ff` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `c6cc04f1683d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `72ffc297b5f7` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `684088b35ba1` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `3b597fa9eddd` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `527d9435d215` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `55801e84cfd5` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `5767cb17b65f` | - |
| `images/crclist.txt` | changed | 581 B | 580 B | -1 B | `b70b7449637f` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `4d4b277dfff3` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `2cefc7d68b5c` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `3c240e0462bd` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `ad4da8cce0cb` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `c3a9f2ae05ec` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `49297d9646d8` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `1f9602abfa99` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `f9a9c2ca1ffb` | `84c6ff760_202606080228` -> `84c6ff760_202608060218` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `c9fab8866467` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `ba29151e78a6` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `91605bb22d50` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +1.6 KiB | `0613541dea3d` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `a2f5d0eca62d` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `b94fe21a3145` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `f827498a0673` | `20260608-022836` -> `20260806-021833` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `331f53cbdee3` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `f97bff65c6b5` | - |
| `images/sparsecrclist.txt` | changed | 899 B | 898 B | -1 B | `f4b41dbc496d` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `bc8569b26a99` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `1d9f4e6ee2dc` | - |
| `images/super.img` | changed | 8.24 GiB | 8.24 GiB | -20.0 KiB | `17b21daac230` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `a0540e929353` | - |
| `images/userdata.img` | changed | 1.60 GiB | 1.58 GiB | -22.06 MiB | `40a281c09dfa` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `9d7c4b32924e` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9b9cdf88126b` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `3dd2c401e5c0` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `30a95e512dca` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `f7dab63281c2` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `b04aa126c9cc` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x49064617
-init_boot_a 0xd1cae1d4
-mcupm_a 0x7a6ed218
-mcf_ota_a 0xcbd19863
-gz_a 0xf151c3fa
-spmfw_a 0x76608308
-mvpu_algo_a 0xa0962062
-pi_img_a 0x4c297d17
-connsys_bt_a 0x234fc83b
-connsys_gnss_a 0xbf3390b3
-vbmeta_vendor_a 0x48d37685
-connsys_wifi_a 0x10ef2a48
-preloader2 0x27dee8ae
-dtbo_a 0xa11aa64e
-gpueb_a 0x99019a65
-vbmeta_a 0x5a10f786
-scp_a 0x5c407a6b
-boot_a 0xe9e3f01c
-preloader1 0x27dee8ae
-lk_a 0x33e1cd13
-ccu_a 0x6ec825c2
-vcp_a 0x35de0a9b
-apusys_a 0x13d1b4e7
-dpm_a 0x19ad12e5
-sspm_a 0x35da3291
-tee_a 0x7bac4df3
-vbmeta_system_a 0xe6342a0d
-logo_a 0xfc24bba6
+vendor_boot_a 0x9110e8e2
+init_boot_a 0x35870339
+mcupm_a 0xa614246e
+mcf_ota_a 0x6bdd6ec6
+gz_a 0xd0196940
+spmfw_a 0x42247b7f
+mvpu_algo_a 0xe0d08bc2
+pi_img_a 0x878efcfe
+connsys_bt_a 0x22330aa5
+connsys_gnss_a 0xf4750ccd
+vbmeta_vendor_a 0xbe8ccec1
+connsys_wifi_a 0xfdc4c5ad
+preloader2 0x451a1741
+dtbo_a 0xb8ef878f
+gpueb_a 0xb40e6980
+vbmeta_a 0x8169f30
+scp_a 0xae19e3cf
+boot_a 0xba65d0ca
+preloader1 0x451a1741
+lk_a 0xda69d800
+ccu_a 0x2093cf16
+vcp_a 0x680c622b
+apusys_a 0x2ce4acb1
+dpm_a 0x8eb08fb2
+sspm_a 0x7a6cbbd2
+tee_a 0x5d4400fd
+vbmeta_system_a 0x8302c9ab
+logo_a 0xd77418a1
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x5e976047 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x7232890a 0x21e49b15 0x730fb1f3 0x5a646471 0x2cf94308 0xbb881abb 0x7bd785b6 0x68fc6b96 0xd30c2024 0xdf7fe482 0xe163e554 0x23d621e1 0x9f910259 0x4aefc4d 0xf11c9444 0x3a174eda 0xaf257023 0x3b53c2dc 0x5028f6e 0xb94c0fa3 0x55038389 0xa27a2642 0x1ad06da9 0x7c9e53bf 0xa2ad05ea 0xbc000d1f 0x93417c89 0x9883514f 0x4dd99a51 0x838d0f44 0xc2e45a74 0x471ed8d6 0xa7347bce 0xafd3ef73 0xe2281189 0x44d8e87 0xe1b1fd5d 0xf0fa225e 0xc6bba067 0x51cf232c 0xb65c2120 0xc229464a 0xf3de9b5 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0x21273268 0x8e16b730 0x168813bd 0xfa9f031f 0x4804e89f 0x9238ffaa 0xa750a98f 0xcdfd69cd 0x8b8e4e1e 0x17472732 0x4af0aa16 0xfbbdfd8 0xd5821a2a
-userdata 13 0x2165015 0x3f85a3c6 0xc9afebcf 0xca9e2357 0xdcef4d63 0x205c4e5a 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x95f9b404 0x693e56d7
+super 66 0xb8018a13 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x41852f91 0x3b527042 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0x6e4a0b12 0x3b26818e 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0xa1b16ef4 0x5aa050a4 0x74799cfa 0xcb3f0202 0xc631f4b 0xa859b5ce 0x4d432fea 0x6ea0b35f 0x25bbe167 0xefe56f59 0x98b2f2b8 0xd65a48b1 0x9079c929 0xbf814928 0x2e4c0e3 0xc623ac50 0xab0b5a39 0xbd05bdf7 0x7d6d32ae 0x5f3cb255 0x693f9421 0x19901200 0x649a85a6 0x84140e11 0xcc33a45 0x559d2c41 0x1257507e 0x2a6ad89a 0x39cc8369 0xfc897ca 0x35d98605 0x17472732 0x4af0aa16 0x48293e52 0x78177df4
+userdata 13 0x2b650f30 0x22f5f044 0xdc356e38 0x37963662 0x7ad9b68 0xd6d6e228 0x5aab83d0 0x7191739c 0x8f87f392 0x13ae15a8 0xe6f1b58c 0x6b5be9d7 0xbb665f30
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 894.65 MiB | 894.65 MiB | 0 B | 267 -> 267 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.18 GiB | 3.18 GiB | 0 B | 1843 -> 1843 |
| `system` | `main_a` | resized | 839.62 MiB | 839.62 MiB | -8.0 KiB | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | -8.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.302.0.WNEMIXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `19` | `20` |
| `system` | `ro.build.version.security_patch` | changed | `2026-06-01` | `2026-08-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Jun  8 02:22:36 UTC 2026` | `Thu Aug  6 02:13:18 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1780885356` | `1785982398` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Jun  8 02:22:36 UTC 2026` | `Thu Aug  6 02:13:18 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1780885356` | `1785982398` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `product` | `ro.product.build.date` | `Mon Jun  8 10:36:28 CST 2026` | `Thu Aug  6 10:17:57 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1780886188` | `1785982677` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `system` | `ro.build.date` | `Mon Jun  8 10:35:26 CST 2026` | `Thu Aug  6 10:17:07 CST 2026` |
| `system` | `ro.build.date.utc` | `1780886126` | `1785982627` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNEMIXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1151786-40kz8-gb04l-pwt26` | `pangu-build-component-system-1242568-x0nsn-jrk5c-s1gtk` |
| `system` | `ro.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `system` | `ro.system.build.date` | `Mon Jun  8 10:35:26 CST 2026` | `Thu Aug  6 10:17:07 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1780886126` | `1785982627` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Jun  8 02:22:36 UTC 2026` | `Thu Aug  6 02:13:18 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1780885356` | `1785982398` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Jun  8 10:35:26 CST 2026` | `Thu Aug  6 10:17:07 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1780886126` | `1785982627` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Jun  8 02:22:36 UTC 2026` | `Thu Aug  6 02:13:18 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1780885356` | `1785982398` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Jun  8 02:22:36 UTC 2026` | `Thu Aug  6 02:13:18 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1780885356` | `1785982398` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24887 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~14)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | 0 B |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.bsp.catchlog` | updated | `1.4.7` -> `1.5.3` | +8.0 KiB |
| apk | `miui.systemui.plugin` | updated | `17.1.4.75.0` -> `17.1.5.51.0` | +1.7 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.downloads` | updated | `25.11.20.101` -> `25.11.20.102` | -16.0 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.provision` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 1 symbol ABI changed, 68 rebuilt)</summary>

- Symbols changed `system/system/bin/dumpsys`: +imports (2): `__write_chk`, `fcntl`; -imports (1): `_ZN7android4base10WriteFullyENS0_11borrowed_fdEPKvm`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 3 | 264 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 76 | 1767 | 68 |
| `system` | 0 | 0 | 436 | 3789 | 419 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 372 | 2524 | 306 |
| `vendor` | 0 | 0 | 20 | 6036 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
