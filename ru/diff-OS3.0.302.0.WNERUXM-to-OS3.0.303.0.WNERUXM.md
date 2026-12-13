# Firmware Diff: `OS3.0.302.0.WNERUXM` -> `OS3.0.303.0.WNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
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
| Functional property changes (metadata churn) | 4 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +0 / -0 / ~936 (15807 unchanged, 792 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Fri Jun 12 11:00:38 CST 2026
-ro.bootimage.build.date.utc=1781233238
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNERUXM:user/release-keys
+ro.bootimage.build.date=Tue Aug 11 19:43:18 CST 2026
+ro.bootimage.build.date.utc=1786448598
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.302.0.WNERUXM
+ro.bootimage.build.version.incremental=OS3.0.303.0.WNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `2eea496697a8` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `36795f142513` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `98d75074fb17` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `7977b84182bd` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `1328abe7500b` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `6489f331cee8` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `893fed82aa26` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `ecc97c16b049` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `401bddcda04d` | - |
| `images/crclist.txt` | changed | 578 B | 579 B | +1 B | `5c0912d72f62` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `bd19c3fa926e` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1a98a6f8297c` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c70d53e558de` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `51d71ff6166f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0d647271858a` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `4d9377ffc2e6` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `9ce53550d8d6` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `7afdf05edd71` | `84c6ff760_202606120300` -> `84c6ff760_202608111143` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d00b29ab9304` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `d0cb6c905cbb` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `0635e000ca81` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +1.2 KiB | `45991d135040` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `bededa633f41` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2237018d13a8` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `47ba0987385e` | `20260612-030048` -> `20260811-114349` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `74962e6eaa51` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `cf10d1ffdf78` | - |
| `images/sparsecrclist.txt` | changed | 899 B | 895 B | -4 B | `11ff3f6e573a` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ee9507301317` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2ce5edc8ad18` | - |
| `images/super.img` | changed | 8.06 GiB | 8.06 GiB | -16.0 KiB | `77ade869426a` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `e5e30dfed845` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `f0d6139c5299` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `2eda763aa254` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `469d44998cae` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `21a6d7237ccd` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `59761ca327f4` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `76de1afec57f` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `95e6bac312a5` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xd2537cb1
-init_boot_a 0x8e0f3bd3
-mcupm_a 0x7678a07f
-mcf_ota_a 0x8a01e4e5
-gz_a 0x88b607d
-spmfw_a 0x24c5db6
-mvpu_algo_a 0x5af527bf
-pi_img_a 0x24597329
-connsys_bt_a 0x5ee4181a
-connsys_gnss_a 0x7b9dfb76
-vbmeta_vendor_a 0xffc1e732
-connsys_wifi_a 0x61dab289
-preloader2 0x593465be
-dtbo_a 0xa3c9f3e4
-gpueb_a 0x7c5fcadb
-vbmeta_a 0x8c8b87b5
-scp_a 0x8b03b19
-boot_a 0xc204b6a6
-preloader1 0x593465be
-lk_a 0x98df8338
-ccu_a 0xd54a9eba
-vcp_a 0xf9363f14
-apusys_a 0x4bb2491e
-dpm_a 0x86bcb640
-sspm_a 0x246fb123
-tee_a 0x62c6f4b1
-vbmeta_system_a 0x4ccb7c0c
-logo_a 0x3388dcf3
+vendor_boot_a 0xc79520ea
+init_boot_a 0xb0bc5caf
+mcupm_a 0xbd3b24fd
+mcf_ota_a 0xca48c16
+gz_a 0x5487c8a
+spmfw_a 0xce98fe00
+mvpu_algo_a 0xb539b307
+pi_img_a 0x48ee00ce
+connsys_bt_a 0xeeca1428
+connsys_gnss_a 0x76b8ccdb
+vbmeta_vendor_a 0x4d32a4ce
+connsys_wifi_a 0x3cba5417
+preloader2 0x28e87642
+dtbo_a 0x5fe9a691
+gpueb_a 0x522bd063
+vbmeta_a 0x9446891d
+scp_a 0xa260caa5
+boot_a 0xbb48aff7
+preloader1 0x28e87642
+lk_a 0x25ddb691
+ccu_a 0xac131537
+vcp_a 0x21ff7489
+apusys_a 0xed932c5a
+dpm_a 0xa4eb9619
+sspm_a 0x63773e60
+tee_a 0x29f9b5bc
+vbmeta_system_a 0x49c8f082
+logo_a 0x8a9ff0ee
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 65 0xb45d8ab1 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x4d7931f 0x9e2827f0 0xe91aa896 0x5a646471 0xa09beb74 0xbb881abb 0x7bd785b6 0x68fc6b96 0xd30c2024 0xdf7fe482 0xe163e554 0x23d621e1 0x9f910259 0xacf148ef 0xf11c9444 0x3a174eda 0xaf257023 0x3b53c2dc 0x5028f6e 0xb94c0fa3 0x55038389 0xa27a2642 0x1ad06da9 0x7c9e53bf 0xa2ad05ea 0x2ef57bf6 0xaffb660 0x2ba15f77 0x35a56833 0x838d0f44 0x5f39b60c 0x6f54212a 0x38ac0b1c 0x3cce7bf9 0xadf537b2 0xb2ffe9f 0xbd0e40b7 0x96a6f5fa 0x89baea2a 0x434f20dd 0xb80ecf57 0x9ab1cd50 0x23f1d54a 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0xf685353a 0x968d035d 0x43831b1c 0xa36cb7ae 0x23d9c3cd 0x9a82a1bc 0x9538ffed 0x9c7feaba 0xf12640b0 0x334ca7f3 0x7e8d5b40 0xe724e846
-userdata 14 0x64237c9 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
+super 65 0xc8af1c9f 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x34bd07a 0xbb92802 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0x7a2c3e0b 0x42206776 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0x91145172 0x5c52956b 0xad730a34 0x4c63ceba 0xc631f4b 0x84bb0c77 0xae8f70d1 0x2874ff1 0xcb8f7037 0x5f2c0c53 0x4be5f078 0x5054dd81 0x508d1ac5 0xd01c471b 0xd00c70a6 0xcbba16af 0xbcf26180 0x27bee5e5 0xcb71a527 0xd076aec7 0xf8043502 0x978d81d2 0x5e8b9d3 0x171b49d1 0xcc33a45 0x612441f3 0x175f45f3 0xc0186445 0x6ad2fc57 0x9ceed64d 0x2270b2c9 0x334ca7f3 0x7e8d5b40 0xa0c4aef
+userdata 14 0x3dda25be 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 715.55 MiB | 715.55 MiB | 0 B | 213 -> 213 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.18 GiB | 3.18 GiB | 0 B | 1843 -> 1843 |
| `system` | `main_a` | unchanged | 839.62 MiB | 839.62 MiB | 0 B | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | -4.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.302.0.WNERUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `16` | `17` |
| `system` | `ro.build.version.security_patch` | changed | `2026-06-01` | `2026-08-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Jun 12 02:54:53 UTC 2026` | `Tue Aug 11 11:37:54 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1781232893` | `1786448274` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Jun 12 02:54:53 UTC 2026` | `Tue Aug 11 11:37:54 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1781232893` | `1786448274` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `product` | `ro.product.build.date` | `Fri Jun 12 11:01:57 CST 2026` | `Tue Aug 11 19:44:04 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1781233317` | `1786448644` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `system` | `ro.build.date` | `Fri Jun 12 11:00:38 CST 2026` | `Tue Aug 11 19:43:18 CST 2026` |
| `system` | `ro.build.date.utc` | `1781233238` | `1786448598` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNERUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-646266-csb49-np4bj-c3jr6` | `pangu-build-component-system-717112-n8wpx-sfplq-5g00r` |
| `system` | `ro.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `system` | `ro.system.build.date` | `Fri Jun 12 11:00:38 CST 2026` | `Tue Aug 11 19:43:18 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1781233238` | `1786448598` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Jun 12 02:54:53 UTC 2026` | `Tue Aug 11 11:37:54 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1781232893` | `1786448274` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Jun 12 11:00:38 CST 2026` | `Tue Aug 11 19:43:18 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1781233238` | `1786448598` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Jun 12 02:54:53 UTC 2026` | `Tue Aug 11 11:37:54 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1781232893` | `1786448274` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Jun 12 02:54:53 UTC 2026` | `Tue Aug 11 11:37:54 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1781232893` | `1786448274` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.302.0.WNERUXM` | `OS3.0.303.0.WNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNERUXM:user/release-keys` |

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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 1 symbol ABI changed, 72 rebuilt)</summary>

- Symbols changed `system/system/bin/dumpsys`: +imports (2): `__write_chk`, `fcntl`; -imports (1): `_ZN7android4base10WriteFullyENS0_11borrowed_fdEPKvm`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 3 | 210 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 76 | 1767 | 68 |
| `system` | 0 | 0 | 433 | 3792 | 418 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 372 | 2524 | 306 |
| `vendor` | 0 | 0 | 25 | 6031 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 247 | 0 |
