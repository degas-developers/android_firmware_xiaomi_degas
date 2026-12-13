# Firmware Diff: `OS2.0.206.0.VNETRXM` -> `OS2.0.207.0.VNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| Build Date | 2025-11-17 | 2025-12-18 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-11-01 | 2025-12-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 4 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~1 |
| Partition filesystem entries | +0 / -0 / ~917 (14852 unchanged, 826 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Mon Nov 17 06:18:08 UTC 2025
-ro.bootimage.build.date.utc=1763360288
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys
+ro.bootimage.build.date=Thu Dec 18 08:43:37 UTC 2025
+ro.bootimage.build.date.utc=1766047417
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.206.0.VNETRXM
+ro.bootimage.build.version.incremental=OS2.0.207.0.VNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `d50fee0d1dfc` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `d881e1789bf2` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `ca0e25f80944` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `1d6395edc42f` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `a7360f7f680a` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `d1669e4288f7` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `ab4ab9e3647f` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `35f2075f5480` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `eed2166898d6` | - |
| `images/crclist.txt` | changed | 580 B | 580 B | 0 B | `4b5f1da22c76` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `2359cf57a72f` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `91709957fe81` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `876a15a05628` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `3a6d9fd8c82d` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `c1d5fca353c2` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `05e3c0be07f7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `85f26797becf` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `2147498c1f5c` | `54beb40f6_202511170622` -> `54beb40f6_202512180851` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `103a9a5bc232` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `dfcc901ffdb5` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `a8a31ae6554c` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | -3.9 KiB | `93882f54b47f` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `8673030129dc` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `a72a84560a72` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `2366eec64456` | `20251117-062255` -> `20251218-085116` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `670959e3db25` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `dc21cf51a7cb` | - |
| `images/sparsecrclist.txt` | changed | 803 B | 802 B | -1 B | `0cbbf41da4bb` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ea7839058aca` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `0bb910faf002` | - |
| `images/super.img` | changed | 7.68 GiB | 7.68 GiB | +1.01 MiB | `1d9b54f27133` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `8bb3c04b90ca` | - |
| `images/userdata.img` | changed | 918.52 MiB | 918.52 MiB | 0 B | `b6ab579040d8` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `246630f619e6` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `97d5b413ca5b` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `6fdbfc3122aa` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `46e87fd65f64` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `06c4075c370a` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `f8dc855fa04a` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x3d1d178f
-init_boot_a 0x3cf5a341
-mcupm_a 0xcb1a4fcf
-mcf_ota_a 0x320d3683
-gz_a 0xf4bc2437
-spmfw_a 0xebe8a816
-mvpu_algo_a 0xb1181f48
-pi_img_a 0xcd472d09
-connsys_bt_a 0x8d18efa4
-connsys_gnss_a 0x151e58a1
-vbmeta_vendor_a 0xeea72bec
-connsys_wifi_a 0x908285f4
-preloader2 0x55ca0a5c
-dtbo_a 0xf696599a
-gpueb_a 0x23ebb86c
-vbmeta_a 0x30539037
-scp_a 0xeefc828d
-boot_a 0xd9f52b7a
-preloader1 0x55ca0a5c
-lk_a 0x24372085
-ccu_a 0x999dc25c
-vcp_a 0x3c768a76
-apusys_a 0x633eb039
-dpm_a 0x7e0cdc26
-sspm_a 0x26189d93
-tee_a 0x785b1d3
-vbmeta_system_a 0x1f55881a
-logo_a 0x7a9193f0
+vendor_boot_a 0xa0077a19
+init_boot_a 0xac502dc5
+mcupm_a 0x230c1197
+mcf_ota_a 0x7abc34fd
+gz_a 0x61e9429a
+spmfw_a 0x8d78a8a4
+mvpu_algo_a 0x16a4d636
+pi_img_a 0xdcdecd5d
+connsys_bt_a 0x60113917
+connsys_gnss_a 0xf7e56c89
+vbmeta_vendor_a 0x86d462f6
+connsys_wifi_a 0x59d35924
+preloader2 0x80877e2e
+dtbo_a 0x38d633da
+gpueb_a 0x534d5d2e
+vbmeta_a 0xede90a0
+scp_a 0x28b78e72
+boot_a 0xa34207b4
+preloader1 0x80877e2e
+lk_a 0x2de8f1c1
+ccu_a 0xe3117d56
+vcp_a 0x44018305
+apusys_a 0x59bf89ec
+dpm_a 0x91304802
+sspm_a 0x62b5c1fe
+tee_a 0x1455da20
+vbmeta_system_a 0x97e31633
+logo_a 0xce31b389
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x7222a9bc 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x278739c3 0x7283982f 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x2dd99c5f 0x71a66a3e 0xd86ebc78 0xdc6e649d 0x7687b7b2 0xb04e4049 0x7ebc8b4f 0x46a61cfe 0xed51ece2 0x49febf49 0x7151d5b1 0x3004cca6 0xdc63d870 0xdd2ec65b 0xc73383c0 0x961c0fa 0xd94f177f 0x6d6dba39 0x71571bb8 0xe0f08719 0x21d27ea2 0x9514e150 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0x3700d7f8 0xeb032897 0xec252a68 0x67913a62 0xe71e35e6 0x4178582c 0xc5326adc 0xb4cc3b5c
-userdata 8 0x5ee36745 0x4e5067f9 0x6105598 0x6978fe36 0xe3345dcb 0x38de1877 0xd04580cf 0xcf4502d2
+super 62 0x1bdc02c 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x50006fa3 0xd3b6ff14 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x91f985c1 0x50656bcc 0x9c8917ed 0x1b8e3a32 0xd0270f38 0x4152ef09 0xb63bf2ea 0x9f58fbc3 0x2efce222 0xfeeec026 0x3ec0c50c 0xc18ea3e5 0x125d49f5 0x2da67bce 0xfbe3c5e 0xc593b9a5 0x54336d21 0xf6fec75a 0xaeca3fd0 0x994d8ad9 0x25437022 0xf5375d40 0x4fa0557e 0x91a2564f 0x3bfacfd5 0x40e5e852 0xe85adc35 0x2dbf235c 0x96e444c1 0xf05e3165 0x99c9bc08 0x50458b6d 0x16481616 0xdb11ccdb
+userdata 8 0xf886f604 0x4e5067f9 0x6105598 0x6978fe36 0xe3345dcb 0x38de1877 0xd04580cf 0xcf4502d2
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 808.02 MiB | 808.02 MiB | 0 B | 136 -> 136 |
| `odm` | `main_a` | unchanged | 887.49 MiB | 887.49 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 2.99 GiB | 2.99 GiB | 0 B | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.14 MiB | 783.14 MiB | +1016.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 697.09 MiB | 697.10 MiB | +8.0 KiB | 2408 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.205.0.VNETRXM` | `OS2.0.206.0.VNETRXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `system` | `ro.build.version.security_patch` | changed | `2025-11-01` | `2025-12-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-11-01` | `2025-12-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Nov 17 06:18:08 UTC 2025` | `Thu Dec 18 08:43:37 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1763360288` | `1766047417` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Nov 17 06:18:08 UTC 2025` | `Thu Dec 18 08:43:37 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1763360288` | `1766047417` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `product` | `ro.product.build.date` | `Mon Nov 17 14:19:32 CST 2025` | `Thu Dec 18 16:42:51 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1763360372` | `1766047371` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `system` | `ro.build.date` | `Mon Nov 17 14:19:13 CST 2025` | `Thu Dec 18 16:42:35 CST 2025` |
| `system` | `ro.build.date.utc` | `1763360353` | `1766047355` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNETRXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.207.0.VNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-353765-5rwvz-xbc66-7b7rf` | `pangu-build-component-system-908288-4tbh9-d1f27-fdspd` |
| `system` | `ro.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `system` | `ro.system.build.date` | `Mon Nov 17 14:19:13 CST 2025` | `Thu Dec 18 16:42:35 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1763360353` | `1766047355` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Nov 17 06:18:08 UTC 2025` | `Thu Dec 18 08:43:37 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1763360288` | `1766047417` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Nov 17 14:19:13 CST 2025` | `Thu Dec 18 16:42:35 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1763360353` | `1766047355` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Nov 17 06:18:08 UTC 2025` | `Thu Dec 18 08:43:37 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1763360288` | `1766047417` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Nov 17 06:18:08 UTC 2025` | `Thu Dec 18 08:43:37 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1763360288` | `1766047417` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.206.0.VNETRXM` | `OS2.0.207.0.VNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNETRXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~12)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.certinstaller` | updated | `15` -> `15` | 0 B |
| apk | `com.android.mms.service` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.server.telecom` | updated | `15` -> `15` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +73 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | 0 B |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 25 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 135 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 71 | 1600 | 66 |
| `system` | 0 | 0 | 550 | 3462 | 526 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 252 | 2156 | 234 |
| `vendor` | 0 | 0 | 19 | 6022 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
