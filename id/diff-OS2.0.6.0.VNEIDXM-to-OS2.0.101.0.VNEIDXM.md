# Firmware Diff: `OS2.0.6.0.VNEIDXM` -> `OS2.0.101.0.VNEIDXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Indonesia (`id`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| Build Date | 2025-02-10 | 2025-03-26 |
| HyperOS | 2.0 | 2.1 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-01-01 | 2025-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 6 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +2 / -2 / ~67 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +5 / -12 / ~1095 (14627 unchanged, 884 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~5 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 5 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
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
-ro.bootimage.build.date=Mon Feb 10 12:45:26 UTC 2025
-ro.bootimage.build.date.utc=1739191526
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys
+ro.bootimage.build.date=Wed Mar 26 09:29:22 UTC 2025
+ro.bootimage.build.date.utc=1742981362
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.6.0.VNEIDXM
+ro.bootimage.build.version.incremental=OS2.0.101.0.VNEIDXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `686df5bb8644` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b96238ea79ed` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `63f996065c9a` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `075ce3ef030d` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `e649e166550d` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `250d8912fa98` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `3ad24e0efaec` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `dc4defb6d3b7` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `c3b4ea635a6c` | - |
| `images/crclist.txt` | changed | 581 B | 580 B | -1 B | `3b38c51dcfa6` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `d41cc555f37d` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `fd78ebb076f2` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `50b18cc6066f` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `5d4f09bd6a0e` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `cf76e3ea8732` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `fb5326bc47fb` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `a56a61fddea4` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `60d6461e51a6` | `b2e4d41_202502101250` -> `b2e4d4181_202503260935` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `4466754a0b92` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `1d1e16593ccb` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `d2409b07886d` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | +3.0 KiB | `b1f19ea46a46` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `2809e97c3686` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `c0607841fdd3` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `b61019bf9afc` | `20250210-125011` -> `20250326-093536` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `75a524f7a4a5` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `728bf6a30c46` | - |
| `images/sparsecrclist.txt` | changed | 800 B | 798 B | -2 B | `0596b9a6ce41` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `8c38f17f2e46` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `b26b14ae8050` | - |
| `images/super.img` | changed | 7.64 GiB | 7.64 GiB | +1.22 MiB | `6cf34fe399c9` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `0b95da61e57b` | - |
| `images/userdata.img` | changed | 964.65 MiB | 940.58 MiB | -24.07 MiB | `f0dd2915cca6` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `58ab9b540e46` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `750aab2e1745` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `b6474d46e9ae` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `11999de2b96a` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b02eefae57fc` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `399ffecc28ca` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x2991e61f
-init_boot_a 0x510c3213
-mcupm_a 0x790c1e53
-mcf_ota_a 0x63d8aee9
-gz_a 0x23185cfa
-spmfw_a 0x62e2177c
-mvpu_algo_a 0x1fc5028f
-pi_img_a 0x45170ea5
-connsys_bt_a 0x8c103271
-connsys_gnss_a 0xf5089b5c
-vbmeta_vendor_a 0xd775ff5d
-connsys_wifi_a 0x91533cd2
-preloader2 0x6b832aba
-dtbo_a 0xbae9529d
-gpueb_a 0x85d02748
-vbmeta_a 0xd66cefa2
-scp_a 0x7a014ba3
-boot_a 0xd8446fea
-preloader1 0x6b832aba
-lk_a 0x398085a8
-ccu_a 0xaf1742a8
-vcp_a 0x406ba96b
-apusys_a 0x2a4562e7
-dpm_a 0x6f959411
-sspm_a 0x72ae01b8
-tee_a 0xe8000607
-vbmeta_system_a 0x1c6aafbe
-logo_a 0xf823434b
+vendor_boot_a 0x81c7f582
+init_boot_a 0x36d6cd97
+mcupm_a 0x17800f9a
+mcf_ota_a 0x3ee23eae
+gz_a 0x87892e18
+spmfw_a 0x9ccda48f
+mvpu_algo_a 0x2764a950
+pi_img_a 0x237a1366
+connsys_bt_a 0xe6b7dd16
+connsys_gnss_a 0x5c27fd38
+vbmeta_vendor_a 0x5e767831
+connsys_wifi_a 0xf01fb2c6
+preloader2 0x3bfad3c9
+dtbo_a 0x4c75c3b1
+gpueb_a 0x81930f49
+vbmeta_a 0x63aeeb27
+scp_a 0x8c207c16
+boot_a 0x73edc94f
+preloader1 0x3bfad3c9
+lk_a 0xc02a77c2
+ccu_a 0x8a74d0ee
+vcp_a 0x69caccc
+apusys_a 0xbe2b6f8c
+dpm_a 0x5d5b8d8f
+sspm_a 0x38a958ae
+tee_a 0xafb32be2
+vbmeta_system_a 0x6bd4dc13
+logo_a 0x3359d1c9
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0xe0d783eb 0x5dfa17c1 0x9991ba9b 0x8d2f5d6 0x2f496486 0xb8e41fe5 0xe819e8ba 0xb9460c14 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8b95d9ba 0xa5c93e11 0x7b54d768 0x724b0969 0x8cea1663 0xe3ef2564 0xc1c0896b 0xdc32b730 0x5c138375 0x9d09eacc 0xf491c060 0xfb000326 0xe352817a 0xe132502c 0x81809bd9 0xf1bb2f8b 0x7474109 0x29b810a4 0x8b6059d6 0xb969ab1f 0x9f99a9aa 0x9c206a48 0x893b25be 0x1f5a01b4 0xa2861576 0x791a9ac4 0x544158a7 0x6bf4056 0x3b92d8e 0x17af4fb9 0x1ff96cb4 0x46f3b1e7 0xa3340d8f 0x48edc9dd 0x32ff608 0x79174503 0xe985f9e9 0x27c41855
-userdata 8 0x274bf49d 0x35d28760 0xb6b5e3b3 0x6d93c187 0x77353ae9 0xe6d3b590 0xa0641821 0xcaa6dfc8
+super 62 0xd97769e3 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0xaff411c1 0x58d85888 0xa9549fbb 0x744cb895 0xfd023f83 0x92ae7b0a 0x95741560 0x90ee5433 0xd422d88 0x2a0a4e4e 0x45d5756b 0x212f557b 0x94ed9783 0x10f117b4 0x720ab5f7 0x775bb3e 0xfe540b0c 0x67738188 0x2fa3018d 0x56566233 0x51f4f8fd 0x922fa045 0x91369b7 0xf2758506 0x7ec2af91 0xb0bd4872 0x2a2ba63c 0x64b85eef 0x4494b0c0 0x7d4680e8 0x375fe81c 0x291c52ca 0x574f7d7d 0x7cf80d90 0x66eb2a22 0xa4333de1 0xba200045 0x14b2af94 0xfdb13b66 0x11c3c0d5 0xb44c467a 0x2369cad 0xc9daa86a 0x2f31a57e 0x33efa3d5 0xb54548b1 0x76815f8f 0x9630fdb1 0x4c95ffb0 0xf8460c6 0x32ba1baf 0x4f634f9d 0x5064a155 0x8ae45c84 0x8c9d3301 0x95ae7118 0x8e337e
+userdata 8 0x48442e7e 0x45700ba3 0xe9146d3f 0xc8654e12 0x3d03b592 0xc2f20b17 0xa0bc7dce 0x9fbf912b
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 790.87 MiB | 854.75 MiB | +63.88 MiB | 134 -> 138 |
| `odm` | `main_a` | unchanged | 885.24 MiB | 885.24 MiB | 0 B | 1166 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.97 GiB | 2.91 GiB | -62.91 MiB | 1679 -> 1668 |
| `system` | `main_a` | resized | 782.78 MiB | 782.84 MiB | +68.0 KiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.88 MiB | 692.87 MiB | -8.0 KiB | 2377 -> 2377 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.13 MiB | 17.13 MiB | -4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | removed | `OS2.0.4.0.VNEIDXM` | - |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `product` | `persist.sys.hyper_transition_v` | added | - | `2` |
| `system` | `persist.hyper.barfollow_anim` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-01-01` | `2025-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-01-01` | `2025-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Feb 10 12:45:26 UTC 2025` | `Wed Mar 26 09:29:22 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1739191526` | `1742981362` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Feb 10 12:45:26 UTC 2025` | `Wed Mar 26 09:29:22 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1739191526` | `1742981362` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `product` | `ro.product.build.date` | `Mon Feb 10 20:43:17 CST 2025` | `Wed Mar 26 17:33:01 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1739191397` | `1742981581` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `system` | `ro.build.date` | `Mon Feb 10 20:43:01 CST 2025` | `Wed Mar 26 17:32:43 CST 2025` |
| `system` | `ro.build.date.utc` | `1739191381` | `1742981563` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.6.0.VNEIDXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.101.0.VNEIDXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-477172-grs4z-gckdx-vj70x` | `pangu-build-component-system-547280-93q6t-93jjn-n83w2` |
| `system` | `ro.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `system` | `ro.system.build.date` | `Mon Feb 10 20:43:01 CST 2025` | `Wed Mar 26 17:32:43 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1739191381` | `1742981563` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Feb 10 12:45:26 UTC 2025` | `Wed Mar 26 09:29:22 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1739191526` | `1742981362` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Feb 10 20:43:01 CST 2025` | `Wed Mar 26 17:32:43 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1739191381` | `1742981563` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Feb 10 12:45:26 UTC 2025` | `Wed Mar 26 09:29:22 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1739191526` | `1742981362` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Feb 10 12:45:26 UTC 2025` | `Wed Mar 26 09:29:22 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1739191526` | `1742981362` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.6.0.VNEIDXM` | `OS2.0.101.0.VNEIDXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.6.0.VNEIDXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNEIDXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23994 -> 23995 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+2 / -2 / ~69)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.android.soundrecorder` | added (moved from `product`) | `6.1.43` | +13.77 MiB |
| apk | `com.miui.notes` | added (moved from `product`) | `1.2.6.5` | +64.99 MiB |
| apk | `com.android.soundrecorder` | removed (moved to `mi_ext`) | `6.1.2.3` | -14.88 MiB |
| apk | `com.miui.notes` | removed (moved to `mi_ext`) | `1.1.5.3` | -64.76 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20241029_00_RC01.phone_dynamic` -> `messages.android_20241120_00_RC07.phone_dynamic` | -1005.3 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.650247599` -> `1.0.release.696479765` | +534.7 KiB |
| apk | `com.google.android.dialer` | updated | `141.0.666893082` -> `157.0.718039222` | +3.71 MiB |
| apk | `com.mi.global.shop` | updated | `4.13.0` -> `4.15.2` | -2.86 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.8-gn` -> `14.17.0.10-gn` | -3 B |
| apk | `com.mi.globalminusscreen` | updated | `13.33.10` -> `13.33.14` | +201.1 KiB |
| apk | `com.miui.videoplayer` | updated | `2025022506(MiVideo-GROM)` -> `2025022507(MiVideo-GROM)` | +29.1 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202409140` -> `16.202503170` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.4.0` -> `16.6.0` | +56.3 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.0.2.0` -> `36.6.2.0` | -683.7 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.10` -> `13.2204.12` | +129.3 KiB |
| apk | `android.aosp.overlay.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `16.24.0` -> `16.25.0` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | +53.8 KiB |
| apk | `com.android.providers.downloads.ui` | updated | `24.09.06.106` -> `25.01.20.104` | +80.8 KiB |
| apk | `com.android.thememanager` | updated | `2.7.3.39-global` -> `2.7.3.54-global` | +933.4 KiB |
| apk | `com.android.updater` | updated | `8.8.4` -> `8.8.8` | +137.6 KiB |
| apk | `com.facebook.appmanager` | updated | `113.0.31` -> `115.0.13` | -24.1 KiB |
| apk | `com.facebook.services` | updated | `113.0.31` -> `115.0.13` | +36.0 KiB |
| apk | `com.facebook.system` | updated | `113.0.31` -> `115.0.13` | 0 B |
| apk | `com.google.android.apps.photos` | updated | `6.96.0.664905419` -> `7.11.0.705590205` | +7.07 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240018` -> `V1-240037` | +120.4 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.26` -> `3.1.0.35` | +305.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.20.0` -> `1.0.21.0` | 0 B |
| apk | `com.microsoft.appmanager` | updated | `1.24064.31.0` -> `1.24112.176.0` | +1.72 MiB |
| apk | `com.microsoft.deviceintegrationservice` | updated | `2.24064.7.25.0` -> `2.24064.7.45.0` | +9.1 KiB |
| apk | `com.milink.service` | updated | `16.1.3.0.2501081010` -> `16.1.4.0.2502081200` | +53.8 KiB |
| apk | `com.miui.accessibility` | updated | `V0.4.0.GL` -> `V0.4.6.GL` | +328.5 KiB |
| apk | `com.miui.aod` | updated | `DEV-2220.3.0.1-01031708` -> `RELEASE-2226.0.0.0-03141620` | +953.2 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.1.2` -> `16.0.2.8` | +399.3 KiB |
| apk | `com.miui.cit` | updated | `0.8.9` -> `1.0.0` | -171.0 KiB |
| apk | `com.miui.cleaner` | updated | `808.1.241108.release` -> `811.1.250220.release` | +52.9 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.4.15` -> `1.12.0.4.59` | +1.09 MiB |
| apk | `com.miui.core` | updated | `1.20.2.5-3` -> `1.20.2.5-4` | 0 B |
| apk | `com.miui.gallery` | updated | `3.8.0.10-global` -> `3.8.0.13-global` | +2.75 MiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10629-01212034` -> `RELEASE-5.39.35.10824-03172144` | +680.6 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.3.6-ALPHA-01211513` -> `4.4.4-ALPHA-03171014` | +2.81 MiB |
| apk | `com.miui.notification` | updated | `1.1.6.70` -> `1.1.6.77` | +56.0 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.2.128-12042055` -> `RELEASE-1.5.2.20-02131755` | +1.64 MiB |
| apk | `com.miui.securityadd` | updated | `9.11.82-241112.1.1` -> `9.11.91-250312.1.1` | +93.0 KiB |
| apk | `com.miui.securitycenter` | updated | `10.4.1-241206.1.1` -> `10.7.0-250314.1.1` | +905.4 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.1-2-241231` -> `2.2.5-2-250225` | +180.3 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | -6 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.touchassistant` | updated | `15.2.0.4.0` -> `15.2.2.0.0` | -184.0 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.4.5` -> `G-16.0.5.0` | +16.0 KiB |
| apk | `com.xiaomi.account` | updated | `R-24.11.05.02` -> `R-24.11.05.06` | +185.4 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.6` -> `2.1.1` | +693.6 KiB |
| apk | `com.xiaomi.discover` | updated | `24.09.04.810` -> `24.12.13.816` | -6.27 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.96.147.4872-phone` -> `14.234.37.1480-phone` | +130.5 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `24.07.03-R` -> `25.02.18-R` | +5.04 MiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.89.0` -> `16.0.3.44.0` | +220.5 KiB |
| apk | `com.android.htmlviewer` | updated | `15` -> `15` | 0 B |
| apk | `com.android.phone` | updated | `15` -> `15` | +20.0 KiB |
| apk | `com.android.providers.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `15` -> `15` | 0 B |
| apk | `com.android.stk` | updated | `15` -> `15` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.provision` | updated | `15` -> `15` | -212.3 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `15` -> `15` | 0 B |
| apk | `com.android.settings` | updated | `15` -> `15` | -20.9 KiB |
| apk | `com.android.systemui` | updated | `20240808.0` -> `20240808.0` | -108.3 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.miui.daemon` | updated | `2.1` -> `2.1` | 0 B |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +96.5 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 12 symbol ABI changed, 35 rebuilt)</summary>

- Symbols changed `system_ext/bin/mtk_plpath_utils`: +imports (10): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__18ios_base4initEPv`, `_ZNSt3__19basic_iosIcNS_11char_traitsIcEEED2Ev`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+2 more in diff JSON)
- Symbols changed `system/system/lib/libbinder.so`: -exports (2): `_ZN7android6Parcel20closeFileDescriptorsEv`, `_ZN7android8BpBinder6createEi`; +exports (2): `_ZN7android6Parcel20closeFileDescriptorsEj`, `_ZN7android8BpBinder6createEiPNSt3__18functionIFvvEEE`
- Symbols changed `system/system/lib64/libbinder.so`: -exports (2): `_ZN7android6Parcel20closeFileDescriptorsEv`, `_ZN7android8BpBinder6createEi`; +exports (2): `_ZN7android6Parcel20closeFileDescriptorsEm`, `_ZN7android8BpBinder6createEiPNSt3__18functionIFvvEEE`
- Symbols changed `system/system/bin/dmctl`: +imports (2): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `memchr`
- Symbols changed `system_ext/lib64/libcameraopt.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `strrchr`
- Symbols changed `vendor/lib64/libmicamera_adapter.so`: -exports (1): `_ZN7adapter20AdapterDeviceSession14getMemPressureEv`; +exports (1): `_ZN7adapter20AdapterDeviceSession14getMemPressureENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`
- Symbols changed `system/system/bin/otapreopt_chroot`: +imports (1): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`
- Symbols changed `odm/lib64/libmt_mitee.so`: -imports (1): `_ZN7android7String85setToERKS0_`
- Symbols changed `system/system/lib64/lib_cust_mount_helper.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libfs_mgr.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libfs_mgr_binder.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libsnapshot.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 4 | 0 | 15 | 119 | 0 |
| `odm` | 0 | 0 | 23 | 1143 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 1 | 12 | 153 | 1514 | 92 |
| `system` | 0 | 0 | 570 | 3441 | 531 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 299 | 2078 | 261 |
| `vendor` | 0 | 0 | 27 | 6014 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
