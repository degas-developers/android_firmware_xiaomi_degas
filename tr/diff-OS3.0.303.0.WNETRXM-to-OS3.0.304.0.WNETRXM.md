# Firmware Diff: `OS3.0.303.0.WNETRXM` -> `OS3.0.304.0.WNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| Build Date | 2026-08-11 | 2026-10-20 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-08-01 | 2026-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~33 |
| APEX modules added / removed / updated | +0 / -0 / ~28 |
| Partition filesystem entries | +5 / -0 / ~1308 (15448 unchanged, 1060 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Tue Aug 11 19:42:11 CST 2026
-ro.bootimage.build.date.utc=1786448531
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys
+ro.bootimage.build.date=Tue Oct 20 19:44:07 CST 2026
+ro.bootimage.build.date.utc=1792496647
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNETRXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.303.0.WNETRXM
+ro.bootimage.build.version.incremental=OS3.0.304.0.WNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `261499483bc0` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b916bb2d3fb9` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `20d9bd32f4bb` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `332393d99f0c` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `ffa30c6ef5f5` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `07bea577908d` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `52630703c559` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `a108288cda10` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `57b0bc344e27` | - |
| `images/crclist.txt` | changed | 580 B | 581 B | +1 B | `242cc9d52fb0` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `ab02294601af` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `85e1b4947410` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `dfa5b0f58e7e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `a65b75ae7775` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d119bd088ce5` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `29a62a0b4905` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `045349d7c8c7` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | -48 B | `292e265954f6` | `84c6ff760_202608111146` -> `dda90dcd5_202610201147` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `2f817e4d1221` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `c1866b7d9a65` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `f613cee7fc63` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -3.4 KiB | `34588521e2f3` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `174f3af5e096` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2f13e44d1716` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | -64 B | `93f9556d0d8a` | `20260811-114636` -> `20261020-114706` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `37b74b991a11` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `3cff109a2961` | - |
| `images/sparsecrclist.txt` | changed | 845 B | 857 B | +12 B | `4821a9827185` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `e25fa393c5f1` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2e000ccaeaa0` | - |
| `images/super.img` | changed | 8.20 GiB | 8.21 GiB | +17.62 MiB | `51cf8cb472cd` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `1e54d354e207` | - |
| `images/userdata.img` | changed | 918.52 MiB | 918.52 MiB | 0 B | `9f38e213de24` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `2b02149a13a5` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `3c1ba6bf2be9` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8048df55f4fe` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `fc3c7c638ee9` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1a912d11afc7` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `80317721ffb8` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x72b19cee
-init_boot_a 0xdda62865
-mcupm_a 0xbd3b24fd
-mcf_ota_a 0x74d48f82
-gz_a 0xb9dda77a
-spmfw_a 0xce98fe00
-mvpu_algo_a 0x4f7c8401
-pi_img_a 0x48ee00ce
-connsys_bt_a 0xeeca1428
-connsys_gnss_a 0x76b8ccdb
-vbmeta_vendor_a 0xbe8790a0
-connsys_wifi_a 0x3cba5417
-preloader2 0x6b01012a
-dtbo_a 0x37df7c92
-gpueb_a 0x522bd063
-vbmeta_a 0x641f1d94
-scp_a 0x88f5253e
-boot_a 0xad1a1043
-preloader1 0x6b01012a
-lk_a 0xd95865a3
-ccu_a 0x887535fd
-vcp_a 0x21ff7489
-apusys_a 0xed932c5a
-dpm_a 0xa4eb9619
-sspm_a 0x63773e60
-tee_a 0x61b5d0a8
-vbmeta_system_a 0xc09a8af
-logo_a 0x8a9ff0ee
+vendor_boot_a 0x8693a677
+init_boot_a 0x39652ed4
+mcupm_a 0x7dc945fb
+mcf_ota_a 0xdc522de3
+gz_a 0x518dd4d7
+spmfw_a 0x43562865
+mvpu_algo_a 0x2949e1a9
+pi_img_a 0xfa2ac204
+connsys_bt_a 0xf4c1dc75
+connsys_gnss_a 0x1fb505ca
+vbmeta_vendor_a 0x97d8168f
+connsys_wifi_a 0x5d2835d5
+preloader2 0x11c3e4c4
+dtbo_a 0x3bd5e0b5
+gpueb_a 0xa237f5d2
+vbmeta_a 0xc13bb039
+scp_a 0x87a5dcac
+boot_a 0xd96b59db
+preloader1 0x11c3e4c4
+lk_a 0x11b00b02
+ccu_a 0xb5b44f45
+vcp_a 0x30c9633e
+apusys_a 0x4edbbab5
+dpm_a 0xae599594
+sspm_a 0x52f74e2d
+tee_a 0x7a4722e4
+vbmeta_system_a 0xbc896241
+logo_a 0x9cb60f44
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x809bb26e 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xa0737de6 0x88d59436 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0xfc58c844 0x1482772f 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0x74fed2d3 0xc5378201 0x9c4a8a3c 0x23ddb36d 0xc631f4b 0xf070576d 0x32193ba5 0x73818f37 0x970bd2ac 0x4f015c97 0xe0569cc1 0x4bc090b3 0x4389731a 0x95128f31 0xa58aada2 0xc1a402a4 0x4b55a11e 0x4b73ea47 0x7d6d32ae 0x5f3cb255 0x693f9421 0x19901200 0x52fa10d4 0x98f77412 0xcc33a45 0xb2b6f5f8 0x1257507e 0xd05ab884 0xabce8aff 0x34468195 0xdfa8a265 0xbdad98a9 0xc56f032b 0x959366b7 0xe41fe1b7
-userdata 8 0x39c936ca 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
+super 67 0xd8de0cbc 0x10ad5a47 0x2d571572 0x71054106 0x2f939ec5 0xe3968090 0xf3f14e61 0xce41c9a0 0x7ad31e62 0x8f85294d 0x84282b51 0x3d3663a7 0xf5ad6fe1 0xe98a8467 0x719bbc3b 0xa49db8f1 0xf19063e9 0x23d621e1 0x8ccab01a 0x7bc95d8b 0xed6e5294 0xf38de829 0x83950823 0xc2548b12 0x36a41be1 0x877a2144 0xb2578222 0xa9b32b70 0x234e37d1 0xb2884120 0x9e6673c3 0x2a94cbae 0xc6ee3c16 0x5ed2bb1a 0xb851bd80 0x89e68b09 0xc465fea4 0xa6a68a0 0x276af204 0x1b745927 0xb81a7ef6 0xebaf6f0a 0xc3289540 0xdc8e9402 0x710d82f7 0xfca31ab0 0x54f5c6bf 0xcd6098d0 0x7619454b 0xa95d9e6 0x739e3ecb 0xa71bc115 0xc5eaf75 0x1acd5903 0x96173a96 0xd03266c1 0xda99d96f 0xc9defc5b 0xc29fe2e8 0xf033fb4e 0xf597f227 0xb1d72466 0x2b6d0176 0xfc679c1a 0x14d5758a 0xd7051d7e 0x4399474c
+userdata 8 0xe5ba160e 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 853.98 MiB | 853.98 MiB | 0 B | 226 -> 227 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.01 MiB | -480.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.18 GiB | 3.18 GiB | +5.18 MiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 839.62 MiB | 852.60 MiB | +12.98 MiB | 4225 -> 4229 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.59 MiB | -28.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `system` | `ro.build.version.security_patch` | changed | `2026-08-01` | `2026-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-02-01` | `2026-10-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Aug 11 11:41:11 UTC 2026` | `Tue Oct 20 11:39:42 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1786448471` | `1792496382` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Aug 11 11:41:11 UTC 2026` | `Tue Oct 20 11:39:42 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1786448471` | `1792496382` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `product` | `ro.product.build.date` | `Tue Aug 11 19:42:58 CST 2026` | `Tue Oct 20 19:44:55 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1786448578` | `1792496695` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `system` | `ro.build.date` | `Tue Aug 11 19:42:11 CST 2026` | `Tue Oct 20 19:44:07 CST 2026` |
| `system` | `ro.build.date.utc` | `1786448531` | `1792496647` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNETRXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.304.0.WNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-684975-zq47p-b08bw-qf88k` | `pangu-build-component-system-1345776-7tk1f-t8n1m-k1h0b` |
| `system` | `ro.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `system` | `ro.system.build.date` | `Tue Aug 11 19:42:11 CST 2026` | `Tue Oct 20 19:44:07 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1786448531` | `1792496647` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Aug 11 11:41:11 UTC 2026` | `Tue Oct 20 11:39:42 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1786448471` | `1792496382` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Aug 11 19:42:11 CST 2026` | `Tue Oct 20 19:44:07 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1786448531` | `1792496647` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Aug 11 11:41:11 UTC 2026` | `Tue Oct 20 11:39:42 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1786448471` | `1792496382` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Aug 11 11:41:11 UTC 2026` | `Tue Oct 20 11:39:42 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1786448471` | `1792496382` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.303.0.WNETRXM` | `OS3.0.304.0.WNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- System features: +1 / -0 (+`com.google.android.feature.qsb_at_bottom`)
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24887 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~61)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | -8.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | -8.0 KiB |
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
| apk | `com.android.nfc` | updated | `16` -> `16` | -1.4 KiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-09-01S+` -> `2026-06-01S+` | +4.0 KiB |
| apk | `com.google.mainline.adservices` | updated | `2025-09-01T+` -> `2026-06-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2025-09-01S+` -> `2026-06-01S+` | 0 B |
| apk | `com.xiaomi.aicr` | updated | `3.17.3` -> `3.63.2` | +7.40 MiB |
| apk | `com.android.phone` | updated | `16` -> `16` | +24.0 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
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
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 128 rebuilt)</summary>

- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -libpiex.so

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 2 | 224 | 0 |
| `odm` | 0 | 0 | 20 | 1161 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 77 | 1766 | 67 |
| `system` | 4 | 0 | 787 | 3438 | 686 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 389 | 2507 | 307 |
| `vendor` | 0 | 0 | 25 | 6031 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
