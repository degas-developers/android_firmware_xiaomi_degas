# Firmware Diff: `OS3.0.303.0.WNERUXM` -> `OS3.0.304.0.WNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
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
| Functional property changes (metadata churn) | 5 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~33 |
| APEX modules added / removed / updated | +0 / -0 / ~28 |
| Partition filesystem entries | +5 / -0 / ~1298 (15445 unchanged, 1060 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Tue Aug 11 19:43:18 CST 2026
-ro.bootimage.build.date.utc=1786448598
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys
+ro.bootimage.build.date=Tue Oct 20 19:19:17 CST 2026
+ro.bootimage.build.date.utc=1792495157
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNERUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.303.0.WNERUXM
+ro.bootimage.build.version.incremental=OS3.0.304.0.WNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `3e91f4d34589` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b916bb2d3fb9` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `20d9bd32f4bb` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `acfb638e15a9` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `fa6f4dcdf03c` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `07bea577908d` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `52630703c559` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `a108288cda10` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `fc79d78e2cc3` | - |
| `images/crclist.txt` | changed | 579 B | 580 B | +1 B | `69fe29685d04` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `57e09400ff17` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `85e1b4947410` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `054e8810748e` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `a65b75ae7775` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d119bd088ce5` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `29a62a0b4905` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `f1fc7866af15` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | -48 B | `57f47ae3294b` | `84c6ff760_202608111143` -> `dda90dcd5_202610201119` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `2f817e4d1221` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `7b45c05943be` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `f613cee7fc63` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -624 B | `6e1a2a4331e3` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `7185e90ce901` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2f13e44d1716` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | -64 B | `0a76e8e28a9d` | `20260811-114349` -> `20261020-111934` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `a38250222dfd` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `b3de0b41b6d5` | - |
| `images/sparsecrclist.txt` | changed | 895 B | 907 B | +12 B | `5acb65e4692a` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `e25fa393c5f1` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2e000ccaeaa0` | - |
| `images/super.img` | changed | 8.06 GiB | 8.08 GiB | +17.62 MiB | `4c250ae16f33` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2592d1b7aa5e` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `ec2b62660201` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `edc81431c608` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `7bd150476ac9` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `b967a0bc7a0e` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `fc3c7c638ee9` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `af8780e9ac83` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `911dc3cc6ad8` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xc79520ea
-init_boot_a 0xb0bc5caf
-mcupm_a 0xbd3b24fd
-mcf_ota_a 0xca48c16
-gz_a 0x5487c8a
-spmfw_a 0xce98fe00
-mvpu_algo_a 0xb539b307
-pi_img_a 0x48ee00ce
-connsys_bt_a 0xeeca1428
-connsys_gnss_a 0x76b8ccdb
-vbmeta_vendor_a 0x4d32a4ce
-connsys_wifi_a 0x3cba5417
-preloader2 0x28e87642
-dtbo_a 0x5fe9a691
-gpueb_a 0x522bd063
-vbmeta_a 0x9446891d
-scp_a 0xa260caa5
-boot_a 0xbb48aff7
-preloader1 0x28e87642
-lk_a 0x25ddb691
-ccu_a 0xac131537
-vcp_a 0x21ff7489
-apusys_a 0xed932c5a
-dpm_a 0xa4eb9619
-sspm_a 0x63773e60
-tee_a 0x29f9b5bc
-vbmeta_system_a 0x49c8f082
-logo_a 0x8a9ff0ee
+vendor_boot_a 0xc876ced6
+init_boot_a 0xc6bcb5ad
+mcupm_a 0x7dc945fb
+mcf_ota_a 0xb03cfc21
+gz_a 0x518dd4d7
+spmfw_a 0x43562865
+mvpu_algo_a 0xf66c674d
+pi_img_a 0xfa2ac204
+connsys_bt_a 0xf4c1dc75
+connsys_gnss_a 0x1fb505ca
+vbmeta_vendor_a 0xffa26d8c
+connsys_wifi_a 0x5d2835d5
+preloader2 0x1bee0d2a
+dtbo_a 0xca2639d5
+gpueb_a 0xa237f5d2
+vbmeta_a 0x977ef045
+scp_a 0x64c38b98
+boot_a 0x51aad54c
+preloader1 0x1bee0d2a
+lk_a 0xf55e6c77
+ccu_a 0xfdaef263
+vcp_a 0x30c9633e
+apusys_a 0x4edbbab5
+dpm_a 0xae599594
+sspm_a 0x52f74e2d
+tee_a 0xab6a60a
+vbmeta_system_a 0x62b9ca90
+logo_a 0x9cb60f44
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 65 0xc8af1c9f 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x34bd07a 0xbb92802 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0x7a2c3e0b 0x42206776 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0x91145172 0x5c52956b 0xad730a34 0x4c63ceba 0xc631f4b 0x84bb0c77 0xae8f70d1 0x2874ff1 0xcb8f7037 0x5f2c0c53 0x4be5f078 0x5054dd81 0x508d1ac5 0xd01c471b 0xd00c70a6 0xcbba16af 0xbcf26180 0x27bee5e5 0xcb71a527 0xd076aec7 0xf8043502 0x978d81d2 0x5e8b9d3 0x171b49d1 0xcc33a45 0x612441f3 0x175f45f3 0xc0186445 0x6ad2fc57 0x9ceed64d 0x2270b2c9 0x334ca7f3 0x7e8d5b40 0xa0c4aef
-userdata 14 0x3dda25be 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
+super 66 0x27e7bfa8 0x10ad5a47 0x2d571572 0x71054106 0x2f939ec5 0xe3968090 0x4ac66a6c 0xc8c91065 0x7ad31e62 0x8f85294d 0x84282b51 0x3d3663a7 0xf5ad6fe1 0xe98a8467 0x719bbc3b 0xa49db8f1 0xf19063e9 0x23d621e1 0x1ed8734c 0x7d461917 0xed6e5294 0xf38de829 0x83950823 0xc2548b12 0x36a41be1 0x877a2144 0xb2578222 0xa9b32b70 0x234e37d1 0xb2884120 0x9e6673c3 0x1a198c37 0x40d9afa 0xd780e2f6 0xc05fa678 0x89e68b09 0x79dac3f5 0xbcf7291e 0x276af204 0x79564b46 0xc4df31ea 0xb2a80af6 0x952e51ad 0x3d4a8a 0xd871a434 0xfca31ab0 0xf5c8f16a 0xd446b6e9 0xf89321 0xa95d9e6 0x739e3ecb 0xa71bc115 0xc5eaf75 0xabd3462 0x28bc40a7 0x855f1d32 0x9ae05df8 0xf3a055a6 0x803a6fba 0xf9e5438d 0xbe1834d7 0x9672a2f1 0x7c9c5018 0xfac1ccde 0xcc8ce6bd 0x31b2ff98
+userdata 14 0xac3b4343 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 715.55 MiB | 715.55 MiB | 0 B | 213 -> 214 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.01 MiB | -480.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.18 GiB | 3.18 GiB | +5.18 MiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 839.62 MiB | 852.60 MiB | +12.98 MiB | 4225 -> 4229 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.59 MiB | -32.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `17` | `18` |
| `system` | `ro.build.version.security_patch` | changed | `2026-08-01` | `2026-10-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-02-01` | `2026-10-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Aug 11 11:37:54 UTC 2026` | `Tue Oct 20 11:14:19 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1786448274` | `1792494859` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Aug 11 11:37:54 UTC 2026` | `Tue Oct 20 11:14:19 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1786448274` | `1792494859` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `product` | `ro.product.build.date` | `Tue Aug 11 19:44:04 CST 2026` | `Tue Oct 20 19:20:01 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1786448644` | `1792495201` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `system` | `ro.build.date` | `Tue Aug 11 19:43:18 CST 2026` | `Tue Oct 20 19:19:17 CST 2026` |
| `system` | `ro.build.date.utc` | `1786448598` | `1792495157` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNERUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.304.0.WNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-717112-n8wpx-sfplq-5g00r` | `pangu-build-component-system-812528-fhpvs-c5n7c-pf5l2` |
| `system` | `ro.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `system` | `ro.system.build.date` | `Tue Aug 11 19:43:18 CST 2026` | `Tue Oct 20 19:19:17 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1786448598` | `1792495157` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Aug 11 11:37:54 UTC 2026` | `Tue Oct 20 11:14:19 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1786448274` | `1792494859` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Tue Aug 11 19:43:18 CST 2026` | `Tue Oct 20 19:19:17 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1786448598` | `1792495157` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Aug 11 11:37:54 UTC 2026` | `Tue Oct 20 11:14:19 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1786448274` | `1792494859` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Aug 11 11:37:54 UTC 2026` | `Tue Oct 20 11:14:19 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1786448274` | `1792494859` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.303.0.WNERUXM` | `OS3.0.304.0.WNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNERUXM:user/release-keys` |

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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 15 symbol ABI changed, 107 rebuilt)</summary>

- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -libpiex.so
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -exports (1921): `_Z11CheckRawIFDjjj`, `_Z11RefSetArea8Phhjjjiii`, `_Z11ReportErrorPKcS0_`, `_Z11TagTypeSizej`, `_Z12CheckMainIFDjjj`, `_Z12CheckTagTypejjjtttt`, `_Z12RefCopyArea8PKhPhjjjiiiiii`, `_Z12RefCopyBytesPKvPvj` (+1913 more in diff JSON); +exports (1): `_ZN10SkRawCodec14MakeFromStreamENSt3__110unique_ptrI8SkStreamNS0_14default_deleteIS2_EEEEPN7SkCodec6ResultE`; -imports (16): `_ZN4piex19GetPreviewImageDataEPNS_15StreamInterfaceEPNS_16PreviewImageDataEPNS_22image_type_recognition13RawImageTypesE`, `_ZN4piex5IsRawEPNS_15StreamInterfaceE`, `_ZTVN10__cxxabiv121__vmi_class_type_infoE`, `__dynamic_cast`, `android_set_abort_message`, `clock_gettime`, `compress2`, `gettimeofday` (+8 more in diff JSON)
- Symbols changed `system_ext/lib64/libhyper_os_aidl.dylib.so`: -exports (25): `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE14reserve_rehashNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE7reserveNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_8DebugMap7entriesRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlERINtNtB18_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtNtCs9ayzTb0J3Pg_3std11collections4hash3map4IterB13_B1J_EEB2d_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner13drop_elementsTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1f_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2j_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner16drop_inner_tableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1i_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENtNtB1i_5alloc6GlobalEB2m_`, `_RINvMsi_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_12RawIterRangeTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB10_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE9next_implKb0_EB24_`, `_RINvYNtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateNtNtCsfFOaid8y7no_4core4hash11BuildHasher8hash_oneRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEECs1i9ydcgvz0_13hyper_os_aidl`, `_RNvMNtCskdRUI4vCKvA_9hashbrown11rustc_entryINtNtB4_3map7HashMapTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB14_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoENtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE11rustc_entryB28_` (+17 more in diff JSON); +exports (43): `_RINvMs5_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel5writeRINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2n_`, `_RINvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_9DebugList7entriesRINtNtCsbT0JEzhv6Ol_5alloc4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtBa_5slice4iter4IterB14_EEB1O_`, `_RINvMs8_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel4readINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2l_`, `_RINvMs_NtCsbT0JEzhv6Ol_5alloc3vecINtB5_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE11resize_withNvYBF_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEB1t_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters3map3MapINtNtNtBL_5slice4iter4IterINtNtB8_4sync3ArcB1i_EENCNvMs7_NtNtNtNtB1s_3ext7android6widget16remote_views_extNtB4C_20ApplicationInfoCache15write_to_parcel0EEB1u_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters4take4TakeINtNtNtB3g_7sources11repeat_with10RepeatWithNvYBG_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEEEB1u_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect13needs_reallocINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtB6_4sync3ArcB1D_EEB1P_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect18from_iter_in_placeINtNtNtNtCsfFOaid8y7no_4core4iter8adapters10filter_map9FilterMapINtNtB4_9into_iter8IntoIterINtNtB1f_6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENCNvMs7_NtNtNtNtB36_3ext7android6widget16remote_views_extNtB4F_20ApplicationInfoCache16read_from_parcels_0EINtNtB6_4sync3ArcB2W_EEB38_` (+35 more in diff JSON)
- Symbols changed `system_ext/lib64/libmtk_vt_service.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (2): `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEmPNS5_14MemTransactionE`, `_ZNK7android16MessageQueueBaseINS_8hardware12MQDescriptorEhLNS1_8MQFlavorE1EE9beginReadEmPNS4_14MemTransactionE`
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEjPNS5_14MemTransactionE`
- Symbols changed `system/system/lib/libandroid_servers.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEjPNS5_14MemTransactionE`
- Symbols changed `system_ext/lib/libapuwarexrp.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_8hardware12MQDescriptorEhLNS1_8MQFlavorE1EE9beginReadEjPNS4_14MemTransactionE`
- Symbols changed `system_ext/lib/libapuwarexrp_v2.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`; +exports (1): `_ZNK7android16MessageQueueBaseINS_8hardware12MQDescriptorEhLNS1_8MQFlavorE1EE9beginReadEjPNS4_14MemTransactionE`
- Symbols changed `system_ext/lib64/libhyper_os_appwidget_private.dylib.so`: +imports (1): `_RNvMs7_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache17update_and_get_id`; -imports (1): `_RNvMs8_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache3put`
- Symbols changed `system/system/bin/cameraserver`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib/libcamera2ndk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib64/libandroid_servers.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system/system/lib64/libcamera2ndk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system_ext/lib64/libapuwarexrp.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`
- Symbols changed `system_ext/lib64/libapuwarexrp_v2.mtk.so`: +imports (1): `_ZN7android8hardware7details13errorWriteLogEiPKc`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 2 | 211 | 0 |
| `odm` | 0 | 0 | 20 | 1161 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 77 | 1766 | 67 |
| `system` | 4 | 0 | 787 | 3438 | 686 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 389 | 2507 | 307 |
| `vendor` | 0 | 0 | 18 | 6038 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
