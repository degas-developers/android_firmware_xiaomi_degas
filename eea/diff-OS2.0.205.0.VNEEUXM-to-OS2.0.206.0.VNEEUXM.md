# Firmware Diff: `OS2.0.205.0.VNEEUXM` -> `OS2.0.206.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| Build Date | 2025-08-13 | 2025-09-03 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-08-01 | 2025-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 41 total (41 modified, 0 added, 0 removed; 19 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~32 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +10 / -10 / ~907 (15004 unchanged, 801 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~2 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 2 changed modules (binary updated, vermagic unchanged: `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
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
-ro.bootimage.build.date=Wed Aug 13 13:32:38 UTC 2025
-ro.bootimage.build.date.utc=1755091958
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Wed Sep  3 13:11:50 UTC 2025
+ro.bootimage.build.date.utc=1756905110
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.205.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.206.0.VNEEUXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (41 total: 41 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `ac2fc22e629e` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `8fa975f8566a` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `6a33b5f29be5` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `4fc485222164` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `b805d374a071` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `bad7f79b0944` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `eed9355c9149` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `5119d8643e7d` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `e049fc8805f2` | - |
| `images/crclist.txt` | changed | 579 B | 578 B | -1 B | `3db9c9ae1dd5` | - |
| `images/download_agent/DA_BR.bin` | changed | 1.16 MiB | 1.18 MiB | +23.2 KiB | `8a3ea1c154fa` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 491 B | +95 B | `7cdf2869da97` | - |
| `images/download_agent/flash.xsd` | changed | 715 B | 833 B | +118 B | `fed084825c58` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `7ad13dc3017e` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `07b97dc0ab1d` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `94874b32d318` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `b36d0b639051` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `691fe1383f28` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `760b1e023178` | - |
| `images/lk.img` | changed | 3.50 MiB | 3.51 MiB | +8.0 KiB | `60d7b88c7589` | `34eb61da4_202508131338` -> `54beb40f6_202509031316` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d9427ee9e79d` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `9de600e68ef6` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `48153413beae` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | -1.3 KiB | `81d373593668` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `62a243e1f795` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a45644437d4d` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.1 KiB | +80 B | `a76a8aba15cc` | `20250813-133828` -> `20250903-131636` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `39485917ffae` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `23aacb2e30d7` | - |
| `images/sparsecrclist.txt` | changed | 816 B | 810 B | -6 B | `d26752474972` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `88cee7061e15` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `45d84bbc18c3` | - |
| `images/super.img` | changed | 7.79 GiB | 7.80 GiB | +7.67 MiB | `90c573e0e147` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `067c3931215d` | - |
| `images/userdata.img` | changed | 1.05 GiB | 964.65 MiB | -114.33 MiB | `6dee817d263d` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `6f24723f20f7` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9ac0ad4cd791` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `e5c5a960f0fc` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `3beb50703453` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `9134ee4db48a` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `1a46011d879f` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x62dc0ca8
-init_boot_a 0x96d148f
-mcupm_a 0x268d828
-mcf_ota_a 0x10a87df3
-gz_a 0x3c9d39a8
-spmfw_a 0xf75e25b5
-mvpu_algo_a 0x8c561709
-pi_img_a 0x2949fd0c
-connsys_bt_a 0x4dadd96d
-connsys_gnss_a 0x86ac4aff
-vbmeta_vendor_a 0xbe699cb0
-connsys_wifi_a 0xc1e514a8
-preloader2 0x85ba25b3
-dtbo_a 0xaac14027
-gpueb_a 0x4d432210
-vbmeta_a 0xee2074df
-scp_a 0xa9ab0b1b
-boot_a 0xf15ea263
-preloader1 0x85ba25b3
-lk_a 0xd0ccf5aa
-ccu_a 0x3ee4aad4
-vcp_a 0x524dd509
-apusys_a 0xd80df2e9
-dpm_a 0xa19e9539
-sspm_a 0x7f95c3e6
-tee_a 0x23ed9bd1
-vbmeta_system_a 0x5b47ec8d
-logo_a 0x6e3c42a5
+vendor_boot_a 0x84b49b9a
+init_boot_a 0xcfcff87e
+mcupm_a 0x9336f3c4
+mcf_ota_a 0xc890973d
+gz_a 0x46527ad7
+spmfw_a 0x96899760
+mvpu_algo_a 0x22a892d6
+pi_img_a 0x6c32f66f
+connsys_bt_a 0xc6efd4fd
+connsys_gnss_a 0x8730b1b4
+vbmeta_vendor_a 0x9e481468
+connsys_wifi_a 0xd8874b5b
+preloader2 0x7453346
+dtbo_a 0xb7fa5c87
+gpueb_a 0x35881fc0
+vbmeta_a 0x1e25c7cd
+scp_a 0xea535b71
+boot_a 0x82760114
+preloader1 0x7453346
+lk_a 0xa7eed5f
+ccu_a 0xa2ec7e80
+vcp_a 0x356bef4d
+apusys_a 0x615ee121
+dpm_a 0x40574643
+sspm_a 0x3add0123
+tee_a 0xeb4b0811
+vbmeta_system_a 0x64173f01
+logo_a 0x9d48351b
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0xb5b19720 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xbad840b3 0xd5584607 0x9a0d6b7a 0x29da9e6 0x615a63cc 0xccbc44b2 0xfbb85ae4 0xa2bd8db7 0xc3264e1e 0x46f4fb6f 0xa173a374 0x68088af0 0xd81c823d 0xf08527d 0xf3a9b6b 0x2aad483d 0x601177eb 0xb24b5049 0x7d550247 0x5f7b0c67 0x552f61ec 0xab56afdd 0x3ae788b8 0xd7fef5d1 0x5053c8a4 0x667c2f6a 0x3f8d1575 0xfdf6a 0x9a888d28 0xf16497f9 0x654f1b1c 0xa2e6f0ee 0xab32943b 0xb7f09129 0xc777a73 0x4841aae0 0x6cc7721 0x50de8109 0x2ab048b 0x7d7a3432 0x5ade28ed 0xd6c5c4e1 0x4f955a37 0xdcd8fba5 0x963c6e5 0xafd44014 0x930a0646 0x9215075a 0x3aa46f44 0x8b1a64a5 0xf6aaf510 0x67d1bb75 0x6d344688 0xd5956593 0x78fe1664 0xffc8091c 0xea1dd693
-userdata 9 0x6848940 0xdb32f943 0xd1d35763 0x285028f2 0x33f56848 0xe9f38046 0x480924c4 0x940063a8 0x64834947
+super 63 0xdc1fae69 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xbf33a27c 0x9496fe02 0x9a0d6b7a 0x1dbc6f74 0x55f81814 0x1c198746 0xc03e1861 0xa7ade45b 0x34809349 0x45619854 0x31b24374 0x173dc885 0x57ae47d7 0x170aa039 0x40de05bc 0xf1d690c2 0x6cdf938e 0xa60fc3da 0x47262754 0x8be2bd15 0xeeb587f5 0x3f53a4a9 0xf38e1479 0x58fece06 0x53e60be3 0x28df0564 0x1fc5ed7d 0xd493ef85 0x4d992d0 0x1c5f44fd 0xb32dbf4 0x21dc3c0b 0xcd3a9196 0xb0e07e7 0x7d4cd3cf 0x80366f27 0x6cc7721 0xdc91a8a1 0xfe265c8 0x9f99a9aa 0x1228b59f 0x25d3bf4e 0x25a8fc43 0x330ffe13 0xbfaab617 0x979249e4 0x9b2d995d 0xaeaca61 0xa5bfbb00 0x7ea85eb6 0x21d2a8f4 0x4a762cf6 0x30eb20ee 0x47fe5e16 0xdafbbe6d 0x21bddcc7 0x18a07dc4
+userdata 8 0xb97ed324 0xc0845a57 0x4d1ea5b0 0x873751eb 0x6ec55dee 0xceb28691 0x3d10fcf2 0x39a73d46
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 819.23 MiB | 825.29 MiB | +6.06 MiB | 273 -> 273 |
| `odm` | `main_a` | unchanged | 887.48 MiB | 887.48 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.08 GiB | 3.08 GiB | +1.62 MiB | 1679 -> 1679 |
| `system` | `main_a` | resized | 782.16 MiB | 782.16 MiB | -4.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | unchanged | 701.70 MiB | 701.70 MiB | 0 B | 2415 -> 2415 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.16 MiB | 17.16 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.204.0.VNEEUXM` | `OS2.0.205.0.VNEEUXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `13` | `14` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Aug 13 13:32:38 UTC 2025` | `Wed Sep  3 13:11:50 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1755091958` | `1756905110` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Aug 13 13:32:38 UTC 2025` | `Wed Sep  3 13:11:50 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1755091958` | `1756905110` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Wed Aug 13 21:36:55 CST 2025` | `Wed Sep  3 21:18:57 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1755092215` | `1756905537` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `system` | `ro.build.date` | `Wed Aug 13 21:36:41 CST 2025` | `Wed Sep  3 21:18:41 CST 2025` |
| `system` | `ro.build.date.utc` | `1755092201` | `1756905521` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-732378-b9ztg-013pw-53tdx` | `pangu-build-component-system-524659-9lkg7-tqszh-lcb7k` |
| `system` | `ro.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Wed Aug 13 21:36:41 CST 2025` | `Wed Sep  3 21:18:41 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1755092201` | `1756905521` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Aug 13 13:32:38 UTC 2025` | `Wed Sep  3 13:11:50 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1755091958` | `1756905110` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Aug 13 21:36:41 CST 2025` | `Wed Sep  3 21:18:41 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1755092201` | `1756905521` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Aug 13 13:32:38 UTC 2025` | `Wed Sep  3 13:11:50 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1755091958` | `1756905110` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Aug 13 13:32:38 UTC 2025` | `Wed Sep  3 13:11:50 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1755091958` | `1756905110` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.205.0.VNEEUXM` | `OS2.0.206.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~33)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apk | `com.google.android.apps.bard` | updated | `1.0.667532867` -> `1.0.776555963` | +3.17 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20241120_00_RC07.phone_dynamic` -> `messages.android_20250603_02_RC10.phone_dynamic` | +6.14 MiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.696479765` -> `1.0.release.763775935` | +294.3 KiB |
| apk | `com.google.android.calendar` | updated | `2025.02.0-714751346-release` -> `2025.25.0-774526426-release` | +1.26 MiB |
| apk | `com.google.android.contacts` | updated | `4.40.48.672619802` -> `4.58.27.775291202` | +2.04 MiB |
| apk | `com.google.android.dialer` | updated | `160.0.721057090` -> `180.0.771769344` | +2.52 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.30.4-gn` -> `14.39.0.1-gn` | -5.77 MiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.48` -> `2.4.59` | -241.6 KiB |
| apk | `com.xiaomi.payment` | updated | `1.13.0-global` -> `1.14.0-global` | -44.3 KiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.826` -> `9.10.830` | +240.0 KiB |
| apk | `com.android.camera` | updated | `6.1.000490.0` -> `6.1.000540.0` | +103.6 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | -128 B |
| apk | `com.android.thememanager` | updated | `2.7.8.28-global` -> `2.7.8.31-global` | -4.31 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.54` -> `3.1.0.56` | +112.1 KiB |
| apk | `com.milink.service` | updated | `16.1.6.8.2507071643` -> `16.1.6.9.2508221852` | +5.4 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.22.1` -> `3.23.2` | +1.11 MiB |
| apk | `com.miui.aod` | updated | `RELEASE-2245.0.0.0-08062104` -> `RELEASE-2246.1.0.0-08271547` | -937.0 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.15.3.0-global` -> `2.0.27.1.0-global` | -1.20 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11580-08071937` -> `RELEASE-5.39.40.11647-08251620` | -4 B |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250604` -> `15-3.0-2-20250821` | -1.1 KiB |
| apk | `com.miui.phrase` | updated | `4.0.8` -> `4.0.9` | 0 B |
| apk | `com.miui.player` | updated | `9.20.02.073011i` -> `9.24.01.082915i` | +3.64 MiB |
| apk | `com.miui.securitycenter` | updated | `11.0.2-250806.1.1` -> `11.0.8-250815.1.1` | +602.8 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.9` -> `G-16.0.6.0` | +4.0 KiB |
| apk | `com.xiaomi.misettings` | updated | `15.00.0612.00-phone` -> `15.00.0821.01-phone` | +80.0 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.4.96.0` -> `16.0.4.97.0` | +9.6 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 26 rebuilt)</summary>

- Symbols changed `vendor/lib/nfc_nci.nqx.default.hw.so`: +imports (2): `getpid`, `kill`
- Symbols changed `vendor/lib64/nfc_nci.nqx.default.hw.so`: +imports (2): `getpid`, `kill`
- Symbols changed `vendor/lib64/libmicamera_hal_core.so`: +imports (1): `strcmp`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 4 | 11 | 258 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 6 | 6 | 94 | 1579 | 78 |
| `system` | 0 | 0 | 500 | 3512 | 484 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 250 | 2165 | 239 |
| `vendor` | 0 | 0 | 28 | 6013 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
