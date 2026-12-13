# Firmware Diff: `OS2.0.103.0.VNEEUXM` -> `OS2.0.105.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| Build Date | 2025-03-13 | 2025-04-18 |
| HyperOS | 2.1 | 2.1 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-02-01 | 2025-04-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~125 |
| APEX modules added / removed / updated | +0 / -0 / ~27 |
| Partition filesystem entries | +62 / -44 / ~1393 (14437 unchanged, 1022 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~9 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 9 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/camera_eeprom_v4l2.ko`
- Changed: `vendor_dlkm/lib/modules/flashlight.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor-glue.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/lm3644.ko`
- Changed: `vendor_dlkm/lib/modules/metis.ko`
- Changed: `vendor_dlkm/lib/modules/mi_schedule.ko`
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
-ro.bootimage.build.date=Thu Mar 13 12:50:22 UTC 2025
-ro.bootimage.build.date.utc=1741870222
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Thu Apr 17 16:19:22 UTC 2025
+ro.bootimage.build.date.utc=1744906762
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.103.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.105.0.VNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `25d11039c8e8` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `e035ba5fba64` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | -5.0 KiB | `5582e1548202` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `cc0818a7e179` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `2f6e7b5a1105` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `4ee633cfce41` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `7aa858267dc5` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `579f5dbd9a2a` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `aaec57b336d6` | - |
| `images/crclist.txt` | changed | 580 B | 575 B | -5 B | `9f739adbe6e2` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `6510a71a5c42` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `b38f10ebd0cd` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `eca5b09842ab` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `a5c49b9fcd18` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `8ebcc2f8a779` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `18794c89fa70` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `a8f67e2e1ac8` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `ed5369fcdedc` | `b2e4d4181_202503131257` -> `b2e4d4181_202504171623` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `36711fed2fa1` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `6fc4cbf0f590` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `06df40304817` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.24 MiB | +6.6 KiB | `78877bc7a5b6` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `63936fab1a3f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `1790ad204786` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `a73de99434cc` | `20250313-125727` -> `20250417-162358` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `b4a065299e3f` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `aab65bde55f0` | - |
| `images/sparsecrclist.txt` | changed | 824 B | 835 B | +11 B | `efe94c1ffdcb` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `9a55e9b2b287` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `8fe9520b78ae` | - |
| `images/super.img` | changed | 7.70 GiB | 7.72 GiB | +26.43 MiB | `e6e0e4794f54` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2d8572c9fa62` | - |
| `images/userdata.img` | changed | 1.18 GiB | 1.18 GiB | 0 B | `e86f30dd2147` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `2de61b875315` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `13b56f03e46f` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `7a132fbe470b` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `a5d9ef4ca8bb` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `2c43ef156c04` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `7ba635fc9821` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xe361ff24
-init_boot_a 0xb0b25197
-mcupm_a 0x20889128
-mcf_ota_a 0x85fd4d0e
-gz_a 0x5be974f1
-spmfw_a 0x30fe0882
-mvpu_algo_a 0x5dc716bd
-pi_img_a 0x22bc39e2
-connsys_bt_a 0x266d700b
-connsys_gnss_a 0x209549f
-vbmeta_vendor_a 0x56aed392
-connsys_wifi_a 0xebccc44a
-preloader2 0x64cf2fb0
-dtbo_a 0x4eca4ed0
-gpueb_a 0x24997ae7
-vbmeta_a 0x8e586f8c
-scp_a 0xb88ef48f
-boot_a 0x89e32956
-preloader1 0x64cf2fb0
-lk_a 0x896655d3
-ccu_a 0xf199d91d
-vcp_a 0xe5522efb
-apusys_a 0xfa3e1e25
-dpm_a 0xee79a04e
-sspm_a 0xef76e9c6
-tee_a 0xee61172f
-vbmeta_system_a 0xa8eacf06
-logo_a 0x9e1d35fc
+vendor_boot_a 0xa638cf7
+init_boot_a 0x838d27ab
+mcupm_a 0x7dd16ee7
+mcf_ota_a 0xbdd99e3f
+gz_a 0xdbbd3ef6
+spmfw_a 0x51dfcd7a
+mvpu_algo_a 0x43534488
+pi_img_a 0x93591f6b
+connsys_bt_a 0xe349900a
+connsys_gnss_a 0x9f6cca56
+vbmeta_vendor_a 0x36d45c6f
+connsys_wifi_a 0x6971c6b2
+preloader2 0xec2dba3
+dtbo_a 0xd41e6037
+gpueb_a 0xbb2cf83c
+vbmeta_a 0x9bdf5a40
+scp_a 0x9e11108c
+boot_a 0x52d1cc
+preloader1 0xec2dba3
+lk_a 0xbf0e1c1b
+ccu_a 0x27d84f0f
+vcp_a 0x6213a6c4
+apusys_a 0xed00b01f
+dpm_a 0x5bb99af
+sspm_a 0x85523637
+tee_a 0x101499ca
+vbmeta_system_a 0xdee1a051
+logo_a 0xf40fcfdf
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x434b2f93 0x5dfa17c1 0x9991ba9b 0xacdc310a 0x558077f4 0xaff411c1 0x3c7819e9 0x48b66fb1 0x50dc4251 0x7b353583 0x5dafbd4 0xcd29d03d 0xa92120c4 0x6fde3b42 0x9e237c4f 0xc38e10d4 0x64856122 0xf3a62290 0x7cd8fc7b 0x83e35338 0x8b19743e 0xc9008c5a 0x9a2bd6b0 0xb52f26f1 0xdea1e357 0x8e54cecd 0x41ba1e7a 0x679f6121 0x322115de 0xcafff9e2 0x4b451e6d 0x79e009a3 0x71c3287a 0x1cf5aa82 0x69098953 0xbf4e724a 0x159350cf 0xbb9af372 0xd2826e52 0xd76973a3 0x9533c69 0xf7275135 0xaf9db6cb 0xecf5d453 0xac772882 0x51bdf753 0x9cc8f895 0xe1921a39 0x38462689 0xec73747b 0x2b95a706 0xf6c46b97 0x1dded2ea 0x8c4d768 0x8fedf4d1 0x1cce7d45 0xd8c727f 0xf7f843b6 0xa23f5a4e 0x443fdea2 0xb9c200c3 0xd2f39daf
-userdata 10 0x26e5e326 0x283be443 0x23dd9513 0x45121b7c 0xc1dfa31a 0x63f7426a 0xc248794c 0x83f94dee 0xfe1a78e3 0x7aad42b5
+super 63 0x175baea 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0x1e81d96f 0xaec204a1 0x89d04c6d 0xf8bad7f5 0xf01cd534 0x8dbd36ca 0x2c788a15 0xab461b79 0x736d4985 0x14e0c7db 0xe1d31ef7 0x4417b975 0x82dacbfc 0xef20f278 0x156fb6ac 0x73000476 0x7413e811 0xef188fe3 0xdd80366d 0x6a3897b6 0x25491dbd 0x41de9707 0x3be4a6c8 0x449d1406 0xf37479d6 0x484e3026 0x1f6d092d 0xdd25c2ac 0x6e821534 0xfc758319 0x6590d7fe 0x70a445b5 0xc4b73955 0x68200aaf 0x48510fe 0x648bf242 0x5082fa95 0xc04125f7 0x78cf5a4a 0x6d56d477 0x75373bbf 0x8f9553d7 0xfbbb80c1 0x5431d87e 0xb01fc275 0xd1e2340f 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0xd80165c 0xfc66344c 0xe3b4a723 0xc4a6a897 0x7b576162 0x55838f8f 0x5591d650 0x8b37bf83
+userdata 10 0x915c0259 0x283be443 0x23dd9513 0x45121b7c 0xc1dfa31a 0x63f7426a 0xc248794c 0x83f94dee 0xfe1a78e3 0x7aad42b5
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 780.01 MiB | 777.01 MiB | -3.00 MiB | 267 -> 267 |
| `odm` | `main_a` | resized | 885.24 MiB | 885.24 MiB | +4.0 KiB | 1166 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.03 GiB | 3.05 GiB | +25.82 MiB | 1673 -> 1678 |
| `system` | `main_a` | resized | 782.84 MiB | 785.55 MiB | +2.71 MiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 698.73 MiB | 699.72 MiB | +1008.0 KiB | 2390 -> 2403 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -12.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.13 MiB | 17.14 MiB | +8.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `09` | `10` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202411` | `15_202501` |
| `system` | `ro.build.version.security_patch` | changed | `2025-02-01` | `2025-04-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-02-01` | `2025-04-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Mar 13 12:50:22 UTC 2025` | `Thu Apr 17 16:19:22 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1741870222` | `1744906762` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Mar 13 12:50:22 UTC 2025` | `Thu Apr 17 16:19:22 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1741870222` | `1744906762` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Thu Mar 13 20:52:41 CST 2025` | `Fri Apr 18 00:20:46 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1741870361` | `1744906846` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `system` | `ro.build.date` | `Thu Mar 13 20:52:28 CST 2025` | `Fri Apr 18 00:20:33 CST 2025` |
| `system` | `ro.build.date.utc` | `1741870348` | `1744906833` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.103.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.105.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-17030-v15bv-zz6vq-6hwnk` | `pangu-build-component-system-460141-08k4l-92s9z-065pm` |
| `system` | `ro.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Thu Mar 13 20:52:28 CST 2025` | `Fri Apr 18 00:20:33 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1741870348` | `1744906833` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Mar 13 12:50:22 UTC 2025` | `Thu Apr 17 16:19:22 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1741870222` | `1744906762` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Mar 13 20:52:28 CST 2025` | `Fri Apr 18 00:20:33 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1741870348` | `1744906833` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Mar 13 12:50:22 UTC 2025` | `Thu Apr 17 16:19:22 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1741870222` | `1744906762` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Mar 13 12:50:22 UTC 2025` | `Thu Apr 17 16:19:22 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1741870222` | `1744906762` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.103.0.VNEEUXM` | `OS2.0.105.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.105.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~1 files
- SELinux policy: types +1/-0, attributes +0/-0, allow rules 23995 -> 23995 (+0), contexts +5/-1

<details>
<summary>Init `.rc` & `fstab` details (+0 / -0 / ~1)</summary>


**`system_ext/etc/init/init.miui.cameraopt.rc`**

```diff
--- a/system_ext/etc/init/init.miui.cameraopt.rc
+++ b/system_ext/etc/init/init.miui.cameraopt.rc
@@ -87,6 +87,4 @@
     chmod 0666 /dev/memcg/memory.reclaim_once
 
-    chmod 0666 /dev/memcg/memory.reclaim_once
-
 on late-init
     write /dev/cpuset/camera-daemon/limit-level0/cpus 0-1
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~152)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | +8.0 KiB |
| apex | `com.android.uwb` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.google.android.adbd` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.adservices` | updated | `351017080` -> `351312060` | +264.0 KiB |
| apex | `com.google.android.appsearch` | updated | `351010000` -> `351311040` | +16.0 KiB |
| apex | `com.google.android.art` | updated | `351011240` -> `351310060` | +52.0 KiB |
| apex | `com.google.android.cellbroadcast` | updated | `351011020` -> `351310040` | +52.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `351010000` -> `351110000` | +52.0 KiB |
| apex | `com.google.android.extservices` | updated | `350912023` -> `351312063` | +8.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `351016140` -> `351314220` | +208.0 KiB |
| apex | `com.google.android.ipsec` | updated | `351010000` -> `351310000` | +24.0 KiB |
| apex | `com.google.android.media` | updated | `350914000` -> `351311020` | -68.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `350914020` -> `351311020` | +20.0 KiB |
| apex | `com.google.android.mediaprovider` | updated | `351013100` -> `351311140` | +1.18 MiB |
| apex | `com.google.android.neuralnetworks` | updated | `351010000` -> `351010040` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `351020000` -> `351313000` | +32.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `350911020` -> `351311000` | -244.0 KiB |
| apex | `com.google.android.permission` | updated | `351014000` -> `351310020` | +324.0 KiB |
| apex | `com.google.android.resolv` | updated | `351011000` -> `351111040` | +8.0 KiB |
| apex | `com.google.android.scheduling` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `350910000` -> `351110000` | -36.0 KiB |
| apex | `com.google.android.tethering` | updated | `351010220` -> `351314160` | -32.0 KiB |
| apex | `com.google.android.tzdata6` | updated | `351010000` -> `351010000` | 0 B |
| apex | `com.google.android.wifi` | updated | `351010040` -> `351310060` | +392.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `351061000` -> `351165000` | 0 B |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20241029_00_RC01.phone_dynamic` -> `messages.android_20241120_00_RC07.phone_dynamic` | -1005.3 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.650247599` -> `1.0.release.696479765` | +534.7 KiB |
| apk | `com.google.android.calendar` | updated | `2024.33.1-668425156-release` -> `2025.02.0-714751346-release` | +427.4 KiB |
| apk | `com.google.android.dialer` | updated | `141.0.666893082` -> `157.0.718039222` | +3.71 MiB |
| apk | `com.mi.global.shop` | updated | `4.13.0` -> `4.15.2` | -2.86 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.11` -> `13.33.17` | -2.07 MiB |
| apk | `com.miui.euicc` | updated | `3.1.1` -> `3.1.3` | +144.8 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202412050` -> `16.202503170` | 0 B |
| apk | `com.xiaomi.joyose` | updated | `2.3.92` -> `2.4.16` | +28.3 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.0.2.0` -> `36.6.2.0` | -683.7 KiB |
| apk | `com.android.camera` | updated | `5.3.001170.0` -> `5.3.001190.1` | +3.2 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.chrome` | updated | `130.0.6723.86` -> `131.0.6778.260` | +368.2 KiB |
| apk | `com.android.deskclock` | updated | `16.24.0` -> `16.25.0` | 0 B |
| apk | `com.android.imsserviceentitlement` | updated | `15` -> `15` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.overlay.gmssettingprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.101` -> `25.01.20.106` | +128.7 KiB |
| apk | `com.android.server.telecom.overlay.miui` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.soundrecorder` | updated | `6.1.2.3` -> `6.2.5` | -981.5 KiB |
| apk | `com.android.thememanager` | updated | `2.7.3.39-global` -> `2.7.4.7-global` | +30.45 MiB |
| apk | `com.android.updater` | updated | `8.8.5` -> `8.8.8` | +129.4 KiB |
| apk | `com.android.vending` | updated | `43.5.26-31 [0] [PR] 693462648` -> `44.5.23-31 [0] [PR] 715840561` | +2.47 MiB |
| apk | `com.google.android.apps.docs` | updated | `2.24.337.1.all.alldpi` -> `2.25.007.3.all.alldpi` | +1002.1 KiB |
| apk | `com.google.android.apps.photos` | updated | `7.11.0.705590205` -> `7.13.0.716414472` | +217.3 KiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.655144737` -> `1.0.695429499` | +643.6 KiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2024.06.27.647248839.release_gms` -> `2024.11.28.700966009.0-release_gms` | -2.51 MiB |
| apk | `com.google.android.apps.tachyon` | updated | `259.0.664552474.duo.android_20240818.16_p0` -> `283.0.713749631.duo.android_20241208.16_p6` | +4.04 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.15.657317133 (643127)` -> `1.20.694338799 (674697)` | +1.24 MiB |
| apk | `com.google.android.gm` | updated | `2024.08.18.666993204.Release` -> `2025.01.05.715468168.Release` | +8.81 MiB |
| apk | `com.google.android.gms` | updated | `24.33.33 (260400-666381490)` -> `24.50.34 (260400-713002902)` | +8.04 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `14.4.07.646482735-release-arm64-v8a` -> `14.8.05.686567880-release-arm64-v8a` | -2.32 MiB |
| apk | `com.google.android.marvin.talkback` | updated | `15.0.0.639625893` -> `15.1.0.693631415` | +4.24 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-10-01S+` -> `2025-01-01S+` | 0 B |
| apk | `com.google.android.trichromelibrary` | updated | `130.0.6723.86` -> `131.0.6778.260` | -4.68 MiB |
| apk | `com.google.android.videos` | updated | `4.39.2590.678247678.4-release` -> `4.39.2835.701168117.6-release` | +534.2 KiB |
| apk | `com.google.android.webview` | updated | `130.0.6723.86` -> `131.0.6778.260` | +319.6 KiB |
| apk | `com.google.android.youtube` | updated | `19.20.33` -> `20.02.40` | -1.41 MiB |
| apk | `com.google.mainline.adservices` | updated | `2024-10-01T+` -> `2025-01-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2024-10-01S+` -> `2025-01-01S+` | 0 B |
| apk | `com.mi.globallayout` | updated | `3.1.0.26` -> `3.1.0.35` | +305.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.20.0` -> `1.0.22.0` | +12.0 KiB |
| apk | `com.microsoft.appmanager` | updated | `1.24064.31.0` -> `1.24112.176.0` | +1.72 MiB |
| apk | `com.microsoft.deviceintegrationservice` | updated | `2.24064.7.25.0` -> `2.24064.7.45.0` | +9.1 KiB |
| apk | `com.milink.service` | updated | `16.1.3.0.2501081010` -> `16.1.4.0.2502081200` | +53.8 KiB |
| apk | `com.miui.accessibility` | updated | `V0.4.6.GL` -> `V0.5.3.GL` | +56.9 KiB |
| apk | `com.miui.aod` | updated | `DEV-2222.2.0.1-01102027` -> `RELEASE-2228.4.0.0-04081751` | +1.38 MiB |
| apk | `com.miui.bugreport` | updated | `16.0.1.10` -> `16.0.2.8` | -177.0 KiB |
| apk | `com.miui.calculator` | updated | `15.2.13` -> `15.3.5` | +53.5 KiB |
| apk | `com.miui.cit` | updated | `0.9.1` -> `1.0.0` | -172.6 KiB |
| apk | `com.miui.cleaner` | updated | `808.1.241108.release` -> `811.1.250220.release` | +52.9 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.4.15` -> `1.12.0.5.05` | +1.22 MiB |
| apk | `com.miui.compass` | updated | `16.0.6.0` -> `16.1.2.0` | -725.7 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-3` -> `1.20.2.5-4` | 0 B |
| apk | `com.miui.gallery` | updated | `3.8.0.10-global` -> `3.8.0.13-global` | +2.75 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.35.10727-03071547` -> `RELEASE-5.39.35.10927-04031820` | +844.9 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.15` -> `1.12.0.1.20` | 0 B |
| apk | `com.miui.mishare.connectivity` | updated | `3.1.3.global` -> `3.1.4.global` | +40.1 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +122.2 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.3.7-ALPHA-01221059` -> `4.4.7-ALPHA-04031611` | +3.13 MiB |
| apk | `com.miui.notes` | updated | `1.1.5.3` -> `1.2.7.0` | +9.24 MiB |
| apk | `com.miui.qr` | updated | `2024_12_04_11_05` -> `2025_03_12_17_10` | +80.1 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.2.128-12042055` -> `RELEASE-1.5.2.20-02131755` | +1.64 MiB |
| apk | `com.miui.securityadd` | updated | `9.11.84-241217.1.1` -> `9.11.91-250312.1.1` | +60.8 KiB |
| apk | `com.miui.securitycenter` | updated | `10.6.0-250116.1.1` -> `10.7.4-250331.1.1` | +972.7 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.2-2-250114` -> `2.2.7-2-250325` | +543.5 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.2.0.6.0` -> `15.2.5.0.0` | -179.7 KiB |
| apk | `com.miui.videoplayer` | updated | `2025022506(MiVideo-GROM)` -> `2025022507(MiVideo-GROM)` | +25.1 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.4.6` -> `G-16.0.5.2` | +16.0 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.02` -> `R-24.11.05.06` | +185.4 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.6` -> `2.1.1` | +693.6 KiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2025010621` -> `2.3.2-2025032817` | -4.04 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.96.147.4872-phone` -> `14.235.447.8176-phone` | +179.3 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.10` -> `13.2204.12` | +129.3 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `24.07.03-R` -> `25.02.18-R` | +5.04 MiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.241023` -> `1.2.241025` | +485.5 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.89.0` -> `16.0.3.44.0` | +220.5 KiB |
| apk | `com.android.devicediagnostics` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | +12.1 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | +169.8 KiB |
| apk | `com.android.providers.contacts` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.downloads` | updated | `24.04.12.102` -> `24.04.12.103` | 0 B |
| apk | `com.android.providers.partnerbookmarks` | updated | `15` -> `15` | +52.0 KiB |
| apk | `com.android.providers.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `351010020` -> `351310100` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `15` -> `15` | +4.8 KiB |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `351012120` -> `351311000` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `15` -> `15` | -91.3 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `351010000` -> `351310100` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `15` -> `15` | +48.0 KiB |
| apk | `com.google.android.packageinstaller` | updated | `15-12154782` -> `15-12973341` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +4.1 KiB |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.printspooler` | updated | `15` -> `15` | +149.4 KiB |
| apk | `com.android.provision` | updated | `15` -> `15` | +153.5 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | +832.4 KiB |
| apk | `com.android.storagemanager` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | +333.7 KiB |
| apk | `com.android.systemui.accessibility.accessibilitymenu` | updated | `15` -> `15` | 0 B |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.5` | +44.3 KiB |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.misightservice` | updated | `0.9.5` -> `0.9.5` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| ... | `... and 2 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 11 symbol ABI changed, 105 rebuilt)</summary>

- Dependencies changed `system_ext/lib64/libcameraopt_jni.so`: +libcutils.so,libmeminfo.so
- Symbols changed `system_ext/lib64/libcameraopt_jni.so`: +imports (31): `_ZN7android4base10LogMessage6streamEv`, `_ZN7android4base10LogMessageC1EPKcjNS0_11LogSeverityES3_i`, `_ZN7android4base10LogMessageD1Ev`, `_ZN7android4base12StringPrintfEPKcz`, `_ZN7android4base17WriteStringToFileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_b`, `_ZN7android4base9ShouldLogENS0_11LogSeverityEPKc`, `_ZN7android7meminfo11ProcMemInfo10ForEachVmaERKNSt3__18functionIFbRNS0_3VmaEEEEb`, `_ZN7android7meminfo11ProcMemInfoC1Eibmm` (+23 more in diff JSON); +exports (4): `_Z12consumeBytesR8VmaBatchm`, `_Z20madviseVmasFromBatchRN7android4base14unique_fd_implINS0_13DefaultCloserEEER8VmaBatchiPm`, `_Z42register_camopt_booster_CachedAppOptimizerP7_JNIEnv`, `_ZTVNSt3__110__function6__funcIPFiRKN7android7meminfo3VmaEENS_9allocatorIS8_EES7_EE`
- Symbols changed `vendor/lib64/APUWareApusysAidlServer.so`: -exports (4): `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys15handleAidlDeathEi`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipient10BinderDiedEi`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipient11serviceDiedEPv`, `_ZTVN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipientE`; +imports (2): `AIBinder_getCallingUid`, `_ZNSt3__112__next_primeEm`; +exports (8): `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys18isRegisteredLockedEPK8AIBinder`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys18onClientBinderDiedEPv`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys23handleClientBinderDeathEPK8AIBinder`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys14lookupCallbackERKNSt3__16vectorINS4_12CallbackInfoENS5_9allocatorIS7_EEEEPK8AIBinder`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE25__emplace_unique_key_argsIS4_JRKNS_21piecewise_construct_tENS_5tupleIJRKS4_EEENSX_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISH_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE6removeENS_21__hash_const_iteratorIPNS_11__hash_nodeISH_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE8__rehashEm`, `_ZNSt3__16vectorIN4aidl6vendor8mediatek8hardware7apuware6apusys12CallbackInfoENS_9allocatorIS7_EEE24__emplace_back_slow_pathIJRN3ndk10SpAIBinderERiEEEvDpOT_`; -imports (10): `AIBinder_unlinkToDeath`, `_ZN7android14sp_report_raceEv`, `_ZN7android7RefBase10onFirstRefEv`, `_ZN7android7RefBase13onLastWeakRefEPKv`, `_ZN7android7RefBase15onLastStrongRefEPKv`, `_ZN7android7RefBase20onIncStrongAttemptedEjPKv`, `_ZN7android7RefBaseC2Ev`, `_ZN7android7RefBaseD2Ev` (+2 more in diff JSON)
- Symbols changed `system_ext/lib/libaudioflingerimpl.so`: -exports (2): `_ZN7android16AudioFlingerImpl20downmixInputToStereoE20audio_channel_mask_tPKvRNS_19AudioBufferProvider6BufferE14audio_format_tj`, `_ZTVN7android11audio_utils8channels10ChannelMixIL20audio_channel_mask_t3EEE`; -imports (22): `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb1EEEbPKfPfj` (+14 more in diff JSON)
- Symbols changed `system_ext/lib64/libaudioflingerimpl.so`: -exports (2): `_ZN7android16AudioFlingerImpl20downmixInputToStereoE20audio_channel_mask_tPKvRNS_19AudioBufferProvider6BufferE14audio_format_tm`, `_ZTVN7android11audio_utils8channels10ChannelMixIL20audio_channel_mask_t3EEE`; -imports (22): `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb1EEEbPKfPfm` (+14 more in diff JSON)
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (2): `_ZN7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`, `_ZThn32_N7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`; +exports (4): `_ZN7android14SurfaceFlinger15checkLayerLeaksEv`, `_ZN7android14SurfaceFlinger21onCommitNotCompositedEv`, `_ZNK7android14surfaceflinger8frontend18TransactionHandler26getPendingTransactionCountEv`, `_ZThn32_N7android14SurfaceFlinger21onCommitNotCompositedEv`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (2): `_ZN7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`, `_ZThn64_N7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`; +exports (4): `_ZN7android14SurfaceFlinger15checkLayerLeaksEv`, `_ZN7android14SurfaceFlinger21onCommitNotCompositedEv`, `_ZNK7android14surfaceflinger8frontend18TransactionHandler26getPendingTransactionCountEv`, `_ZThn64_N7android14SurfaceFlinger21onCommitNotCompositedEv`
- Symbols changed `vendor/lib64/libmicamera_adapter.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_`, `atof`; +exports (1): `_ZN7adapter20AdapterDeviceSession14getMemPressureENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`
- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `system/system/bin/servicemanager`: +imports (1): `_ZN7android7BBinder16setRequestingSidEb`
- Symbols changed `vendor/lib64/mt6897/libcam.halsensor.so`: +imports (1): `property_get_int32`
- Symbols changed `vendor/lib64/mt6897/libcam.hal3a.v3.strobe.so`: +exports (8): `_ZN12StrobeDrvLed14getHwFlashInfoEPi`, `_ZN12StrobeDrvLed15setcust_currentEi`, `_ZN13StrobeDrvV4l214getHwFlashInfoEPi`, `_ZN13StrobeDrvV4l215setcust_currentEi`, `_ZN19StrobeDrvFlashlight14getHwFlashInfoEPi`, `_ZN19StrobeDrvFlashlight15setcust_currentEi`, `_ZN9StrobeHal18cust_remap_currentEi`, `_ZN9StrobeHal21NeedDisableTorchCheckEi`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 12 | 255 | 0 |
| `odm` | 0 | 0 | 40 | 1126 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 43 | 38 | 200 | 1435 | 92 |
| `system` | 6 | 6 | 744 | 3261 | 657 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 13 | 0 | 312 | 2078 | 273 |
| `vendor` | 0 | 0 | 73 | 5968 | 0 |
| `vendor_dlkm` | 0 | 0 | 10 | 240 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `packages:updated_md_table`.
