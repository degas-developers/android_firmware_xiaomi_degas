# Firmware Diff: `OS2.0.204.0.VNETRXM` -> `OS2.0.205.0.VNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| Build Date | 2025-09-18 | 2025-10-15 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-09-01 | 2025-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~19 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +6 / -0 / ~839 (14923 unchanged, 755 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64`)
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
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Thu Sep 18 13:54:08 UTC 2025
-ro.bootimage.build.date.utc=1758203648
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys
+ro.bootimage.build.date=Tue Oct 14 19:17:32 UTC 2025
+ro.bootimage.build.date.utc=1760469452
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.204.0.VNETRXM
+ro.bootimage.build.version.incremental=OS2.0.205.0.VNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `68f6a9e3a6ff` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b4d1356a1999` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `57a38991bf27` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `3170830d197b` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `672fe410453f` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `5cad2f4fb8da` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `95d71a38c8d9` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8d3275251e2b` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `d9729e02a41f` | - |
| `images/crclist.txt` | changed | 579 B | 578 B | -1 B | `67147d77e0f0` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `08ad51b3b497` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `7f2a7fa867da` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `448669b19aa5` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `418d96b5b7c4` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `a1d35143746f` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `ba4a352c6586` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f3102afad4d7` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `7bbc96c4af83` | `54beb40f6_202509181358` -> `54beb40f6_202510141922` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `874f7823a466` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `fa7d2b6b1883` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `bee013511db2` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | -3.0 KiB | `2d466eaa7914` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `3eab8a88c478` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `f680e1748cb3` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `1374c6c22f46` | `20250918-135857` -> `20251014-192227` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `1bbe88ca8afd` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `1ee35fb419ca` | - |
| `images/sparsecrclist.txt` | changed | 803 B | 797 B | -6 B | `2b256df622c2` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `bbbe5e65767c` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `31baf057e9d7` | - |
| `images/super.img` | changed | 7.68 GiB | 7.68 GiB | +1.08 MiB | `550c3b982fc2` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `218e8c570a26` | - |
| `images/userdata.img` | changed | 946.60 MiB | 946.60 MiB | 0 B | `fc30a44b8bad` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `61f9c44f3d8c` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `409f7d461cdb` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `06a4ab1b654a` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `f8d66d2dbdc0` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `6f8847612a78` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `16547db64076` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x3b3916a3
-init_boot_a 0xd179b922
-mcupm_a 0x19c8bf53
-mcf_ota_a 0x1a068e44
-gz_a 0x3c418f69
-spmfw_a 0x5c9139b8
-mvpu_algo_a 0xd23c908
-pi_img_a 0x55a5c6d8
-connsys_bt_a 0xe2982f1c
-connsys_gnss_a 0xed30a247
-vbmeta_vendor_a 0xa7a171e1
-connsys_wifi_a 0x603a41ff
-preloader2 0x72f7d613
-dtbo_a 0x5f58150b
-gpueb_a 0xf70dd8d4
-vbmeta_a 0xfeddc863
-scp_a 0x1a3728fd
-boot_a 0x4023a70b
-preloader1 0x72f7d613
-lk_a 0xf8f70e50
-ccu_a 0xdc69e15e
-vcp_a 0x508dd0d4
-apusys_a 0x5a09b56
-dpm_a 0x2f04a0c0
-sspm_a 0xc54b7408
-tee_a 0xcfeae4fb
-vbmeta_system_a 0xc1458214
-logo_a 0xca5fca13
+vendor_boot_a 0xe982a39a
+init_boot_a 0xe390440d
+mcupm_a 0xda62a192
+mcf_ota_a 0xe21172e7
+gz_a 0xb7326f1
+spmfw_a 0xe5e9fa5a
+mvpu_algo_a 0x44a44ee4
+pi_img_a 0x2215fd95
+connsys_bt_a 0xac9a7a2a
+connsys_gnss_a 0xa3fe3f28
+vbmeta_vendor_a 0xe46fbb4c
+connsys_wifi_a 0x32dcb35a
+preloader2 0x56d9105a
+dtbo_a 0x2f8ecfad
+gpueb_a 0xd2cf8c5c
+vbmeta_a 0xf2ba3bc1
+scp_a 0x76219b01
+boot_a 0x723325bc
+preloader1 0x56d9105a
+lk_a 0x31e96683
+ccu_a 0x9ccb26c3
+vcp_a 0xc8c89ed4
+apusys_a 0x5aec2326
+dpm_a 0x55caddb5
+sspm_a 0x7be6bfec
+tee_a 0x981583e
+vbmeta_system_a 0x84e698ec
+logo_a 0xcc66114
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0xe358474b 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x15efd41a 0x211c1eb0 0x866d1a4e 0xe3bfb0f7 0x620a3b61 0xdddcdc17 0x51786870 0xc06c45ed 0xf3c26445 0x35280c01 0xfa8ec01c 0x1a930abd 0x7c05ca3b 0xd2bd42e5 0x4ec36c48 0xa0853cdb 0x5cd70a90 0x3969645d 0xafa9c77e 0x53c13764 0x3cb67787 0xef0a0005 0xf46796bb 0xcb25ea4d 0x5d986732 0xde430c83 0xfaa17380 0x42eaa43b 0x40b5e404 0x75440863 0xc31f1390 0x27505675 0x2dc9d8b2 0xb4dfdc1b 0x395569b4 0xa898e8a9 0x4116592f 0xf3333d31 0x380593cc 0xe040bd5b 0x1ec28986 0x1d450527 0x41cef673 0xdbdead81 0x91d06038 0xf2336520 0x4f05fafb 0xefe94700 0x20024ea3 0x791064bd 0x3baa36ba 0x24dd2644 0xb6af4d48 0x81cbf6e 0xdd6a5296 0xa4fc6a99
-userdata 8 0xe3bca633 0x2e9d2eb0 0x8280cfe4 0x9e893dc7 0x4f43ecf7 0x3eed12cf 0xfaa960ac 0x2f1d421
+super 62 0x17f0dd58 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x837cb784 0xac85badd 0x866d1a4e 0x32da749e 0x5acf4e01 0xaad70a21 0x614956df 0xfac68d8f 0xdd01bc9d 0x46cc7399 0xd9b2e33 0x45c62f5b 0x87e2bb8c 0x8fbe2ced 0x4faeadf8 0xd118fe42 0x87f30b97 0x1644e56 0xcb108f5f 0x48f92d5f 0xd91fdf41 0x463f7116 0xe488683 0xe6aa1d06 0xa351ed4a 0xff7626d5 0x3ae5b024 0xc2b1b6af 0x297eecab 0x19af01c9 0xbeb4c5da 0xf21a861 0x36af0d37 0xc89ace80 0xf118e5d9 0xba9d79d0 0x4ba295a4 0x8012f969 0x165d25c4 0x86317e3d 0xab3b8901 0x598f8f8 0x24391ba7 0x420b5226 0x67ba80f7 0x79e66377 0x9dfbf74 0x450ba4f 0xb9dbd269 0x6b6bc11f 0x1c50a0c9 0x827987cc 0xcc74fbdd 0xef5858a9 0x1082f821 0x4c3b2d48
+userdata 8 0xd5491006 0x2e9d2eb0 0x8280cfe4 0x9e893dc7 0x4f43ecf7 0x3eed12cf 0xfaa960ac 0x2f1d421
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 809.95 MiB | 808.73 MiB | -1.22 MiB | 135 -> 135 |
| `odm` | `main_a` | resized | 887.48 MiB | 887.49 MiB | +4.0 KiB | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 2.99 GiB | +1.05 MiB | 1671 -> 1671 |
| `system` | `main_a` | unchanged | 782.15 MiB | 782.15 MiB | 0 B | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 695.84 MiB | 697.09 MiB | +1.26 MiB | 2402 -> 2408 |
| `vendor` | `main_a` | unchanged | 1.59 GiB | 1.59 GiB | 0 B | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.16 MiB | 17.16 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.203.0.VNETRXM` | `OS2.0.204.0.VNETRXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `product` | `debug.extractor.ignore_version` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-09-01` | `2025-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-09-01` | `2025-10-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Sep 18 13:54:08 UTC 2025` | `Tue Oct 14 19:17:32 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1758203648` | `1760469452` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Sep 18 13:54:08 UTC 2025` | `Tue Oct 14 19:17:32 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1758203648` | `1760469452` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `product` | `ro.product.build.date` | `Thu Sep 18 21:55:50 CST 2025` | `Wed Oct 15 03:15:39 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1758203750` | `1760469339` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `system` | `ro.build.date` | `Thu Sep 18 21:55:37 CST 2025` | `Wed Oct 15 03:15:25 CST 2025` |
| `system` | `ro.build.date.utc` | `1758203737` | `1760469325` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.204.0.VNETRXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-275638-lwtg9-lsmt5-tx84p` | `pangu-build-component-system-307806-2xfmg-020fq-p0mgk` |
| `system` | `ro.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `system` | `ro.system.build.date` | `Thu Sep 18 21:55:37 CST 2025` | `Wed Oct 15 03:15:25 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1758203737` | `1760469325` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Sep 18 13:54:08 UTC 2025` | `Tue Oct 14 19:17:32 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1758203648` | `1760469452` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Sep 18 21:55:37 CST 2025` | `Wed Oct 15 03:15:25 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1758203737` | `1760469325` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Sep 18 13:54:08 UTC 2025` | `Tue Oct 14 19:17:32 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1758203648` | `1760469452` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Sep 18 13:54:08 UTC 2025` | `Tue Oct 14 19:17:32 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1758203648` | `1760469452` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.204.0.VNETRXM` | `OS2.0.205.0.VNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.204.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~20)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.1-gn` -> `14.39.0.3-gn` | +8.0 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.39` -> `13.33.42` | +8.0 KiB |
| apk | `com.miui.euicc` | updated | `3.1.6` -> `3.2.2.1` | -671.3 KiB |
| apk | `com.miui.huanji` | updated | `4.5.2.2` -> `4.5.2.4` | +8.1 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.0` -> `16.14.1` | -527.9 KiB |
| apk | `com.android.deskclock` | updated | `16.52.0` -> `16.53.0` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240312` -> `V1-240314` | +1 B |
| apk | `com.miui.android.fashiongallery` | updated | `3.23.2` -> `3.23.4` | -578.6 KiB |
| apk | `com.miui.backup` | updated | `6.5.6.1-OS2` -> `6.5.6.2-OS2` | 0 B |
| apk | `com.miui.gallery` | updated | `4.2.2.8-global` -> `4.2.3.1-global` | +1.58 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11691-09151857` -> `RELEASE-5.39.40.11735-10030227` | +12.2 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.7.0-ALPHA-08061305` -> `4.7.1-ALPHA-09241622` | -686 B |
| apk | `com.miui.notification` | updated | `1.1.6.99` -> `1.1.8.18` | +16.1 KiB |
| apk | `com.miui.player` | updated | `9.24.01.082915i` -> `9.24.05.091817i` | +276.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.4.0.3.0` -> `15.4.0.6.0` | 0 B |
| apk | `miui.systemui.plugin` | updated | `16.0.5.13.0` -> `16.0.5.18.0` | -2.6 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.mediatek.ims` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+4 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 15 rebuilt)</summary>

- Added `system_ext/lib/extractors/libglmidiextractor.so` (arm)
- Added `system_ext/lib/extractors/libglmp4extractor.so` (arm)
- Added `system_ext/lib64/extractors/libglmidiextractor.so` (aarch64)
- Added `system_ext/lib64/extractors/libglmp4extractor.so` (aarch64)

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 6 | 129 | 0 |
| `odm` | 0 | 0 | 20 | 1155 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 84 | 1587 | 71 |
| `system` | 0 | 0 | 459 | 3553 | 452 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 6 | 0 | 239 | 2163 | 232 |
| `vendor` | 0 | 0 | 23 | 6018 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
