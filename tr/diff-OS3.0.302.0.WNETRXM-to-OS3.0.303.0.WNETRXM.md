# Firmware Diff: `OS3.0.302.0.WNETRXM` -> `OS3.0.303.0.WNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| Build Date | 2026-06-12 | 2026-08-11 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-06-01 | 2026-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 2 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +0 / -0 / ~934 (15822 unchanged, 792 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~2 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 2 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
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
-ro.bootimage.build.date=Fri Jun 12 11:04:43 CST 2026
-ro.bootimage.build.date.utc=1781233483
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys
+ro.bootimage.build.date=Tue Aug 11 19:42:11 CST 2026
+ro.bootimage.build.date.utc=1786448531
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.302.0.WNETRXM
+ro.bootimage.build.version.incremental=OS3.0.303.0.WNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `693c2dfd945f` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `36795f142513` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `98d75074fb17` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `ed41a8a208eb` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `ed899227bcb8` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `6489f331cee8` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `893fed82aa26` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `ecc97c16b049` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `290cd603fe13` | - |
| `images/crclist.txt` | changed | 578 B | 580 B | +2 B | `66b97cd0c0a0` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `e700bc6bb98a` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1a98a6f8297c` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `814f3abad68b` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `51d71ff6166f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0d647271858a` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `2c3c49318f5d` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `4f3dd768b13a` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `918eac878e5d` | `84c6ff760_202606120306` -> `84c6ff760_202608111146` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d00b29ab9304` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `8c176b9d5c63` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `0635e000ca81` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +2.7 KiB | `f994d7742a16` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `6219e1a75c3f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2237018d13a8` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `2a596c235b9c` | `20260612-030600` -> `20260811-114636` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `adc2ad57e50c` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `67f2a601cdca` | - |
| `images/sparsecrclist.txt` | changed | 847 B | 845 B | -2 B | `13dfd01693d9` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ee9507301317` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2ce5edc8ad18` | - |
| `images/super.img` | changed | 8.20 GiB | 8.20 GiB | -12.0 KiB | `ec39a3cfc8eb` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `87ad7bebe327` | - |
| `images/userdata.img` | changed | 918.52 MiB | 918.52 MiB | 0 B | `8cf56ef40a5b` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `c42d1bb09f94` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e6f3ee9e0cb2` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `d0a4ddd5d958` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `59761ca327f4` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `eee49a21ae16` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `26461b605a59` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xba76869d
-init_boot_a 0x626a5b0
-mcupm_a 0x7678a07f
-mcf_ota_a 0xfa7d4572
-gz_a 0x88b607d
-spmfw_a 0x24c5db6
-mvpu_algo_a 0x5af527bf
-pi_img_a 0x24597329
-connsys_bt_a 0x5ee4181a
-connsys_gnss_a 0x7b9dfb76
-vbmeta_vendor_a 0x53832dc6
-connsys_wifi_a 0x61dab289
-preloader2 0xd6960deb
-dtbo_a 0x6700d7bc
-gpueb_a 0x7c5fcadb
-vbmeta_a 0x776699d0
-scp_a 0xfc763a0f
-boot_a 0xe68b51e9
-preloader1 0xd6960deb
-lk_a 0xa0f18a52
-ccu_a 0x61cc3ae6
-vcp_a 0xf9363f14
-apusys_a 0x4bb2491e
-dpm_a 0x86bcb640
-sspm_a 0x246fb123
-tee_a 0x5e05526c
-vbmeta_system_a 0x14a59f2e
-logo_a 0x3388dcf3
+vendor_boot_a 0x72b19cee
+init_boot_a 0xdda62865
+mcupm_a 0xbd3b24fd
+mcf_ota_a 0x74d48f82
+gz_a 0xb9dda77a
+spmfw_a 0xce98fe00
+mvpu_algo_a 0x4f7c8401
+pi_img_a 0x48ee00ce
+connsys_bt_a 0xeeca1428
+connsys_gnss_a 0x76b8ccdb
+vbmeta_vendor_a 0xbe8790a0
+connsys_wifi_a 0x3cba5417
+preloader2 0x6b01012a
+dtbo_a 0x37df7c92
+gpueb_a 0x522bd063
+vbmeta_a 0x641f1d94
+scp_a 0x88f5253e
+boot_a 0xad1a1043
+preloader1 0x6b01012a
+lk_a 0xd95865a3
+ccu_a 0x887535fd
+vcp_a 0x21ff7489
+apusys_a 0xed932c5a
+dpm_a 0xa4eb9619
+sspm_a 0x63773e60
+tee_a 0x61b5d0a8
+vbmeta_system_a 0xc09a8af
+logo_a 0x8a9ff0ee
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0x17a86cdf 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x7659b648 0x89d9706b 0xe91aa896 0x5a646471 0xa09beb74 0xbb881abb 0x7bd785b6 0x68fc6b96 0xd30c2024 0xdf7fe482 0xe163e554 0x23d621e1 0x9f910259 0x2f57feb7 0xf11c9444 0x3a174eda 0xaf257023 0x3b53c2dc 0x5028f6e 0xb94c0fa3 0x55038389 0xa27a2642 0x1ad06da9 0x7c9e53bf 0xa2ad05ea 0x2d33f4ca 0x1f202c51 0x1ce7af53 0xe0e13967 0x838d0f44 0x22089e6f 0xf9a91612 0x44f94d4e 0x6ce88697 0x75cbe708 0x6270802 0x3d74cf3c 0xa05aae41 0x89baea2a 0x6ae609f3 0x28150cc2 0x260efb17 0xafefac78 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0x73000579 0x59fc9b14 0x168813bd 0x4948e401 0xadf9e454 0x75d28484 0x6a2b81fa 0x7d97b546 0x3c74a2c6 0x517e1fd4 0xc56f032b 0x3de1f800 0xc6daeeeb
-userdata 8 0x3e78134c 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
+super 66 0x809bb26e 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xa0737de6 0x88d59436 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0xfc58c844 0x1482772f 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0x74fed2d3 0xc5378201 0x9c4a8a3c 0x23ddb36d 0xc631f4b 0xf070576d 0x32193ba5 0x73818f37 0x970bd2ac 0x4f015c97 0xe0569cc1 0x4bc090b3 0x4389731a 0x95128f31 0xa58aada2 0xc1a402a4 0x4b55a11e 0x4b73ea47 0x7d6d32ae 0x5f3cb255 0x693f9421 0x19901200 0x52fa10d4 0x98f77412 0xcc33a45 0xb2b6f5f8 0x1257507e 0xd05ab884 0xabce8aff 0x34468195 0xdfa8a265 0xbdad98a9 0xc56f032b 0x959366b7 0xe41fe1b7
+userdata 8 0x39c936ca 0x22d40b80 0xe88c0b1a 0x8e38a973 0xe3345dcb 0x9805651c 0xd04580cf 0x8f8e67d6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 853.98 MiB | 853.98 MiB | 0 B | 226 -> 226 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.18 GiB | 3.18 GiB | 0 B | 1843 -> 1843 |
| `system` | `main_a` | unchanged | 839.62 MiB | 839.62 MiB | 0 B | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | -8.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.302.0.WNETRXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `system` | `ro.build.version.security_patch` | changed | `2026-06-01` | `2026-08-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Jun 12 03:00:49 UTC 2026` | `Tue Aug 11 11:41:11 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1781233249` | `1786448471` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Jun 12 03:00:49 UTC 2026` | `Tue Aug 11 11:41:11 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1781233249` | `1786448471` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `product` | `ro.product.build.date` | `Fri Jun 12 11:05:34 CST 2026` | `Tue Aug 11 19:42:58 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1781233534` | `1786448578` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `system` | `ro.build.date` | `Fri Jun 12 11:04:43 CST 2026` | `Tue Aug 11 19:42:11 CST 2026` |
| `system` | `ro.build.date.utc` | `1781233483` | `1786448531` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNETRXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1160387-3dmgt-pqpr3-ktmzv` | `pangu-build-component-system-684975-zq47p-b08bw-qf88k` |
| `system` | `ro.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `system` | `ro.system.build.date` | `Fri Jun 12 11:04:43 CST 2026` | `Tue Aug 11 19:42:11 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1781233483` | `1786448531` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Jun 12 03:00:49 UTC 2026` | `Tue Aug 11 11:41:11 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1781233249` | `1786448471` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Jun 12 11:04:43 CST 2026` | `Tue Aug 11 19:42:11 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1781233483` | `1786448531` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Jun 12 03:00:49 UTC 2026` | `Tue Aug 11 11:41:11 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1781233249` | `1786448471` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Jun 12 03:00:49 UTC 2026` | `Tue Aug 11 11:41:11 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1781233249` | `1786448471` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.302.0.WNETRXM` | `OS3.0.303.0.WNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24887 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~13)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | 0 B |
| apex | `com.android.virt` | updated | `3` -> `3` | 0 B |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.bsp.catchlog` | updated | `1.4.7` -> `1.5.3` | +8.0 KiB |
| apk | `miui.systemui.plugin` | updated | `17.1.5.4.0` -> `17.1.5.51.0` | -1.6 KiB |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.provision` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 74 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 3 | 223 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 76 | 1767 | 68 |
| `system` | 0 | 0 | 433 | 3792 | 418 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 372 | 2524 | 306 |
| `vendor` | 0 | 0 | 26 | 6030 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
