# Firmware Diff: `OS2.0.202.0.VNETRXM` -> `OS2.0.203.0.VNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| Build Date | 2025-06-26 | 2025-08-14 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-06-01 | 2025-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 5 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +2 / -2 / ~60 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +4 / -8 / ~434 (15324 unchanged, 296 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Wed Jun 25 14:31:37 UTC 2025
-ro.bootimage.build.date.utc=1750861897
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys
+ro.bootimage.build.date=Wed Aug 13 14:27:06 UTC 2025
+ro.bootimage.build.date.utc=1755095226
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.202.0.VNETRXM
+ro.bootimage.build.version.incremental=OS2.0.203.0.VNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `674d862d9f2b` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `209f1a34913c` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `b4b16ad72412` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `7c54bfe90cd6` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `f7a7b5a2c248` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `df18a415c514` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `6d44ea6fe623` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `b44603b0a554` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `78222f5a7999` | - |
| `images/crclist.txt` | changed | 580 B | 578 B | -2 B | `7a728d42209c` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `c93d16f3ea5a` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `148c8959369f` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `e64626ec13b8` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `836a491ab604` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `36b6bb2829c9` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `418da18b2e85` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `542699e5d539` | - |
| `images/lk.img` | changed | 3.50 MiB | 3.50 MiB | 0 B | `1c1040a2fa27` | `34eb61da4_202506251436` -> `34eb61da4_202508131432` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `7d45912527b9` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `4f788fb00d0b` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `21494deb3680` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.29 MiB | -4.5 KiB | `5baa7fb90f97` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P66_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `416c53d0b3c3` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7b1c53f68130` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `908ed9394548` | `20250625-143612` -> `20250813-143203` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `3c662a1fd743` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `46d1cb7c6785` | - |
| `images/sparsecrclist.txt` | changed | 799 B | 800 B | +1 B | `0d497446883d` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `fe90e6c60a2f` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `17b74936b143` | - |
| `images/super.img` | changed | 7.67 GiB | 7.67 GiB | +7.79 MiB | `1a14971c3aca` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `64af51c04615` | - |
| `images/userdata.img` | changed | 946.60 MiB | 946.60 MiB | 0 B | `fa52e573b2b9` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `b1aaa1598b99` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `3ce40e841582` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `2780bc1d1733` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `c305d1302b57` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `2744071ebcae` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `61d7b2efbc0b` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xacc65329
-init_boot_a 0x943c3f3c
-mcupm_a 0x1e23bb42
-mcf_ota_a 0xf7fa58b9
-gz_a 0x2086b8e1
-spmfw_a 0x845cee2a
-mvpu_algo_a 0xb0026cec
-pi_img_a 0x97a7316b
-connsys_bt_a 0x4366825d
-connsys_gnss_a 0x63c53b92
-vbmeta_vendor_a 0x6626339b
-connsys_wifi_a 0x62740e6
-preloader2 0x94441e97
-dtbo_a 0xf52bd542
-gpueb_a 0x68c26eb2
-vbmeta_a 0x78a70076
-scp_a 0x6ba2f57d
-boot_a 0x2524a0d3
-preloader1 0x94441e97
-lk_a 0xb19e66ee
-ccu_a 0x7b916b3c
-vcp_a 0x76021fa0
-apusys_a 0xa16a3ca1
-dpm_a 0x2dfedce7
-sspm_a 0x881df581
-tee_a 0xf24687df
-vbmeta_system_a 0x9bca8a19
-logo_a 0xd9b8dafc
+vendor_boot_a 0x716c7185
+init_boot_a 0x6f130585
+mcupm_a 0x2f28b29c
+mcf_ota_a 0xc337074
+gz_a 0x7bc47989
+spmfw_a 0x525a5961
+mvpu_algo_a 0xde909d20
+pi_img_a 0x2949fd0c
+connsys_bt_a 0x18944700
+connsys_gnss_a 0x448949a8
+vbmeta_vendor_a 0xd6def3cf
+connsys_wifi_a 0xb9dde16c
+preloader2 0x9e533051
+dtbo_a 0x4712b768
+gpueb_a 0xc68f6227
+vbmeta_a 0x1feea498
+scp_a 0xbd249865
+boot_a 0xd02cc273
+preloader1 0x9e533051
+lk_a 0x2c38c51c
+ccu_a 0x52bea9d1
+vcp_a 0xc0e0630d
+apusys_a 0xbbba7435
+dpm_a 0xeb64a407
+sspm_a 0xadcca0b7
+tee_a 0xa544a8b
+vbmeta_system_a 0x6a65e7a4
+logo_a 0xe4f74e9
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0xddecbb0b 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0xa1379410 0x25a901ca 0x24671caf 0x2ad0cc3c 0x93183286 0xc8582e38 0x9dcadad1 0x8f9c11d6 0x42a9c110 0x52ab8e15 0x4cb7b46 0x4f057812 0x8fb315c3 0x46a59865 0x9d9e978 0xaf6d3f09 0x19026e7a 0x5c485613 0x2b73cf30 0xebbefe6d 0x7c58b325 0x2137ca95 0x1f11173f 0x65a0c8dd 0x2dc3254 0x797b0963 0xc50e8a47 0x8f2c91d5 0x278aba4e 0x92db069a 0xdfcebad1 0x9b251b18 0x50151c3a 0xcca9a927 0x584ffcc4 0xdec2011e 0x4c195a48 0xdfc06129 0x177ffcee 0xd1aafc5e 0x828ecfce 0x242a3c6 0x8b8d6a90 0x2d38843b 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0x5bd01af5 0x71a3c89f 0x62a1cf8c 0xfc8dc3de 0x70102607 0xa6dcc225 0x691239c4 0x9f83087e
-userdata 8 0xc9f0f5a9 0x2e9d2eb0 0x8280cfe4 0x9e893dc7 0x4f43ecf7 0x3eed12cf 0xfaa960ac 0x2f1d421
+super 62 0x1732ce1b 0x5dfa17c1 0x9991ba9b 0xa47a59a4 0xadf614c4 0xd423b2b1 0x9a90782a 0x4b493c3e 0x9a0d6b7a 0x8f786a2a 0x959dd3ad 0xc629c612 0xc4315d09 0xb69054a7 0x4294ff1e 0x4112f2db 0xd7f71cfc 0x6f321fed 0xef6543c8 0x3ad8d1a4 0xab607edb 0x33796715 0xc3133415 0xa413c08 0xe7d68cca 0x63130337 0x2f8cd8d4 0x5c2cdfbc 0x2006a692 0x249d146e 0x3cffbb07 0x45ba54a0 0x7d1ca1f4 0x8cb66e51 0xfea2c8c6 0xb8e88475 0x7c50e979 0x530eb35 0xfc37840a 0xa6255b4 0xb0bdc00f 0x5bf231b3 0xbb13af50 0x9707766d 0x35e225a3 0x267e61e0 0x739981e4 0xb37893df 0xd483d80e 0x55758a0 0x5054b7f1 0x4bcd0c86 0x21c8015d 0x727e892c 0xfd8544d5 0x7449c7d9 0x88bf4166 0x6c6c3e8c 0x80f391ae 0x82090d47 0x959702b2 0x2b4a4d68
+userdata 8 0x732295e9 0x2e9d2eb0 0x8280cfe4 0x9e893dc7 0x4f43ecf7 0x3eed12cf 0xfaa960ac 0x2f1d421
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 849.86 MiB | 805.21 MiB | -44.64 MiB | 135 -> 135 |
| `odm` | `main_a` | unchanged | 887.48 MiB | 887.48 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.93 GiB | 2.98 GiB | +52.58 MiB | 1675 -> 1671 |
| `system` | `main_a` | resized | 782.15 MiB | 782.16 MiB | +16.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 695.83 MiB | 695.83 MiB | -4.0 KiB | 2402 -> 2402 |
| `vendor` | `main_a` | unchanged | 1.59 GiB | 1.59 GiB | 0 B | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +8.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.201.0.VNETRXM` | `OS2.0.202.0.VNETRXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `system` | `ro.build.version.security_patch` | changed | `2025-06-01` | `2025-08-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-06-01` | `2025-08-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Jun 25 14:31:37 UTC 2025` | `Wed Aug 13 14:27:06 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1750861897` | `1755095226` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Jun 25 14:31:37 UTC 2025` | `Wed Aug 13 14:27:06 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1750861897` | `1755095226` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `product` | `ro.product.build.date` | `Wed Jun 25 22:37:01 CST 2025` | `Wed Aug 13 22:29:42 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1750862221` | `1755095382` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `system` | `ro.build.date` | `Wed Jun 25 22:36:42 CST 2025` | `Wed Aug 13 22:29:27 CST 2025` |
| `system` | `ro.build.date.utc` | `1750862202` | `1755095367` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.202.0.VNETRXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.203.0.VNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-246766-d0ggg-4jbx8-lz1p6` | `pangu-build-component-system-219972-h69pt-4vw91-nx5pg` |
| `system` | `ro.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `system` | `ro.system.build.date` | `Wed Jun 25 22:36:42 CST 2025` | `Wed Aug 13 22:29:27 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1750862202` | `1755095367` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Jun 25 14:31:37 UTC 2025` | `Wed Aug 13 14:27:06 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1750861897` | `1755095226` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Jun 25 22:36:42 CST 2025` | `Wed Aug 13 22:29:27 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1750862202` | `1755095367` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.203.0.VNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Jun 25 14:31:37 UTC 2025` | `Wed Aug 13 14:27:06 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1750861897` | `1755095226` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Jun 25 14:31:37 UTC 2025` | `Wed Aug 13 14:27:06 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1750861897` | `1755095226` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.202.0.VNETRXM` | `OS2.0.203.0.VNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.202.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.203.0.VNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+2 / -2 / ~62)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miui.compass` | added (moved from `product`) | `16.1.8.0` | +4.15 MiB |
| apk | `com.miui.notes` | added (moved from `mi_ext`) | `1.3.1.3` | +79.14 MiB |
| apk | `com.miui.notes` | removed (moved to `product`) | `1.3.0.1` | -80.88 MiB |
| apk | `com.miui.compass` | removed (moved to `mi_ext`) | `16.1.7.0` | -3.93 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | +20.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.2.15` -> `6.2.22` | +164.1 KiB |
| apk | `com.google.android.dialer` | updated | `157.0.718039222` -> `160.0.721057090` | +380.9 KiB |
| apk | `com.mi.appfinder` | updated | `1.0.1-Lollipop` -> `1.1.0` | +63.1 KiB |
| apk | `com.mi.global.shop` | updated | `4.18.1` -> `4.24.1` | -1.15 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.20` -> `13.33.38` | +32.2 KiB |
| apk | `com.miui.euicc` | updated | `3.1.5` -> `3.1.6` | +8.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2025033101(MiVideo-GROM)` -> `2025060103(MiVideo-GROM)` | +2.35 MiB |
| apk | `com.miui.yellowpage` | updated | `16.202505080` -> `16.202507020` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.12.0` -> `16.14.0` | +433.5 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.12` -> `3.6.7.14` | +595.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.36` -> `2.4.48` | -3.04 MiB |
| apk | `com.xiaomi.midrop` | updated | `3.44.22` -> `3.45.50` | -2.81 MiB |
| apk | `com.xiaomi.mipicks` | updated | `36.8.6.0` -> `38.6.2.0` | +2.80 MiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.13` -> `13.2204.15` | +20.0 KiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.822` -> `9.10.826` | +84.0 KiB |
| apk | `com.android.camera` | updated | `6.1.000360.0` -> `6.1.000490.0` | +894.3 KiB |
| apk | `com.android.deskclock` | updated | `16.41.0` -> `16.52.0` | +4.2 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | -192 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.109` -> `25.01.20.110` | +4.0 KiB |
| apk | `com.android.thememanager` | updated | `2.7.7.18-global` -> `2.7.8.28-global` | -2.13 MiB |
| apk | `com.android.updater` | updated | `8.9.3` -> `8.9.4` | +60.0 KiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240304` -> `V1-240309` | +104.2 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.51` -> `3.1.0.54` | 0 B |
| apk | `com.milink.service` | updated | `16.1.6.4.2504222021` -> `16.1.6.8.2507071643` | +529.9 KiB |
| apk | `com.miui.accessibility` | updated | `V0.5.4.GL` -> `V0.6.3.GL` | -1 B |
| apk | `com.miui.android.fashiongallery` | updated | `3.15.2` -> `3.22.1` | +1.74 MiB |
| apk | `com.miui.aod` | updated | `RELEASE-2237.1.0.0-06151632` -> `RELEASE-2245.0.0.0-08062104` | +1.59 MiB |
| apk | `com.miui.backup` | updated | `6.5.5.5-OS2` -> `6.5.6.1-OS2` | +36.2 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.2.20` -> `16.0.5.3` | +355.9 KiB |
| apk | `com.miui.calculator` | updated | `15.3.16` -> `15.4.3` | +16.2 KiB |
| apk | `com.miui.cit` | updated | `1.2.4` -> `1.3.1` | +23.0 KiB |
| apk | `com.miui.cleaner` | updated | `815.1.250530.release` -> `818.1.250704.release` | +4.0 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.27.5` -> `1.12.1.6.27.7` | +8.0 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.5.26` -> `1.12.0.5.51` | +1003.0 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-6` -> `1.20.2.5-7` | -1.2 KiB |
| apk | `com.miui.gallery` | updated | `4.2.2.4-global` -> `4.2.2.8-global` | +355.8 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11284-06131502` -> `RELEASE-5.39.40.11580-08071937` | +296.0 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2025053006(MediaViewer-Global-ROM)` -> `v2102250802(MediaViewer-Global-ROM)` | -530 B |
| apk | `com.miui.mishare.connectivity` | updated | `3.7.10.global` -> `3.7.12.global` | +28.1 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.6.2-ALPHA-06111043` -> `4.7.0-ALPHA-08061305` | +25.5 KiB |
| apk | `com.miui.phrase` | updated | `4.0.7` -> `4.0.8` | +4.0 KiB |
| apk | `com.miui.player` | updated | `9.17.04.051315i` -> `9.20.02.073011i` | +5.09 MiB |
| apk | `com.miui.screenrecorder` | updated | `2.14.3.2.0` -> `2.14.4.2.0` | +188.4 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.5.2.27-05221454` -> `RELEASE-1.5.2.35-08101614` | +40.1 KiB |
| apk | `com.miui.securitycenter` | updated | `10.9.4-250619.1.1` -> `11.0.2-250806.1.1` | +85.0 KiB |
| apk | `com.miui.securitycore` | updated | `2.3.5-2-250610` -> `2.3.9-2-250729` | +772.6 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +16.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.4.0.1.0` -> `15.4.0.3.0` | +4.0 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.8` -> `G-16.0.5.9` | 0 B |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.08` -> `R-24.11.05.13` | 0 B |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.5.2.60` -> `5.6.1.60` | -9.11 MiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.2-2025061011` -> `2.3.2-2025072810` | -1.32 MiB |
| apk | `com.xiaomi.mirror` | updated | `global-16.00.35` -> `global-16.00.37` | 0 B |
| apk | `com.xiaomi.misettings` | updated | `15.00.0528.01-phone` -> `15.00.0612.00-phone` | -24.1 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `25.05.14-R` -> `25.08.01-R` | +7.6 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.4.28.1` -> `16.0.4.96.0` | +78.2 KiB |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 23 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 2 | 19 | 114 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 2 | 6 | 88 | 1581 | 42 |
| `system` | 0 | 0 | 225 | 3787 | 209 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 53 | 2349 | 45 |
| `vendor` | 0 | 0 | 25 | 6016 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
