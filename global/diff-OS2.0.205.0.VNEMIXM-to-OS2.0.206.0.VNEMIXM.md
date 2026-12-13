# Firmware Diff: `OS2.0.205.0.VNEMIXM` -> `OS2.0.206.0.VNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| Build Date | 2025-10-15 | 2025-11-13 |
| HyperOS | 2.2 | 2.2 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-10-01 | 2025-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~20 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +1 / -0 / ~296 (15497 unchanged, 214 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Tue Oct 14 18:53:29 UTC 2025
-ro.bootimage.build.date.utc=1760468009
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys
+ro.bootimage.build.date=Thu Nov 13 03:16:49 UTC 2025
+ro.bootimage.build.date.utc=1763003809
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.205.0.VNEMIXM
+ro.bootimage.build.version.incremental=OS2.0.206.0.VNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `068531277f0a` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `22540b58cf73` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `bdb45643a90d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e60519ebcea0` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `eab533826326` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `c92f767bbabd` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `3db6ffaf4bb4` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `42f04c3714b2` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `663ca90b3bce` | - |
| `images/crclist.txt` | changed | 578 B | 580 B | +2 B | `ce8c6c39efe4` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `f7393759bbb9` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `d6bad6f27c39` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `fdcf1a7901bc` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `16bb41ec48e9` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `dd967d9c6609` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `4479f783f5e2` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `e5909aa15e1e` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `7d00d102c92e` | `54beb40f6_202510141858` -> `54beb40f6_202511130325` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `6e3edd9fd593` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `a5b55db3247b` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `19e2ccccc4d9` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.29 MiB | +384 B | `dc198fe4bfe7` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `362510f2f355` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `c78c09b01def` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.1 KiB | 0 B | `afab0dfec4a2` | `20251014-185844` -> `20251113-032519` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `48ef8ce215ce` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `a7ae17872570` | - |
| `images/sparsecrclist.txt` | changed | 856 B | 859 B | +3 B | `252b08f1ce1c` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `7c530616a8a7` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2e3fdb595343` | - |
| `images/super.img` | changed | 7.69 GiB | 7.69 GiB | -400.0 KiB | `5208ab8b4f66` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `217d3efc21d6` | - |
| `images/userdata.img` | changed | 1.60 GiB | 1.60 GiB | 0 B | `87310ade6bf0` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `6abe6c6b35b5` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `d89f9fcdc196` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `5c80a49d0bfb` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `5e809ae57e77` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `03c065ff9b2e` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `07c20ca85247` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x16b89145
-init_boot_a 0xa1a8b61b
-mcupm_a 0xda62a192
-mcf_ota_a 0x5b7acc7d
-gz_a 0xb7326f1
-spmfw_a 0xe5e9fa5a
-mvpu_algo_a 0xccf9eef2
-pi_img_a 0x2215fd95
-connsys_bt_a 0xac9a7a2a
-connsys_gnss_a 0xa3fe3f28
-vbmeta_vendor_a 0xc18e9ae9
-connsys_wifi_a 0x32dcb35a
-preloader2 0xea963562
-dtbo_a 0xe8465b3c
-gpueb_a 0xd2cf8c5c
-vbmeta_a 0x5845a2e
-scp_a 0x14b62f19
-boot_a 0xdf63a5a6
-preloader1 0xea963562
-lk_a 0x7ba4a0ed
-ccu_a 0x511ae32d
-vcp_a 0xc8c89ed4
-apusys_a 0x5aec2326
-dpm_a 0x55caddb5
-sspm_a 0x7be6bfec
-tee_a 0x5691013b
-vbmeta_system_a 0xf4584711
-logo_a 0xcc66114
+vendor_boot_a 0xdd2edbc7
+init_boot_a 0xfc158f5c
+mcupm_a 0x9c36e3d0
+mcf_ota_a 0xf8536322
+gz_a 0x21df801d
+spmfw_a 0x5a0c71e1
+mvpu_algo_a 0x42c1a844
+pi_img_a 0xc456822b
+connsys_bt_a 0x6ee80312
+connsys_gnss_a 0xb2d5b7ad
+vbmeta_vendor_a 0x2c3cf441
+connsys_wifi_a 0x126b3013
+preloader2 0x95fd9c76
+dtbo_a 0xa21d0f9b
+gpueb_a 0x16c1b842
+vbmeta_a 0x6ae42ace
+scp_a 0x63f7fb0b
+boot_a 0x2d127be1
+preloader1 0x95fd9c76
+lk_a 0x801072fc
+ccu_a 0x2532208f
+vcp_a 0x9bd12735
+apusys_a 0xd3e28a71
+dpm_a 0xc46c2ce9
+sspm_a 0xb55862a8
+tee_a 0x3cf9f2e7
+vbmeta_system_a 0xf60a79bf
+logo_a 0x3cda697
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0xcb2748cb 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x581b4284 0x8cddf4d 0x866d1a4e 0x32da749e 0x5acf4e01 0xaad70a21 0x614956df 0xfac68d8f 0xdd01bc9d 0x46cc7399 0xd9b2e33 0x45c62f5b 0x87e2bb8c 0x8fbe2ced 0x4faeadf8 0xd118fe42 0x87f30b97 0x1644e56 0xcb108f5f 0x48f92d5f 0xd91fdf41 0x463f7116 0xe488683 0xe6aa1d06 0x481ff7de 0xff7626d5 0x3ae5b024 0xc2b1b6af 0x530f1556 0x19af01c9 0x93e6dac4 0xf7feb6b9 0xbeb97f73 0x416960b3 0xdc63d870 0xdd2ec65b 0xb36ac588 0x47f6e83c 0xd94f177f 0x6d6dba39 0x655293c3 0x4eac08a 0x8da9ce8f 0x5aac1527 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0xfec8569e 0xb9de6ec8 0x30ee5474 0xab651286 0x895241ae 0xac9b0c99 0x987f685d 0x4df3ea2c
-userdata 13 0x441b4f37 0x3f85a3c6 0x487c2c8b 0xf6ddd1dd 0xdcef4d63 0x8a8286af 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x391d7443 0x78bc7219
+super 62 0x917e696b 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0xc71d39b9 0xd1382a10 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0x903ed544 0x21a7b774 0x2d3f6fa2 0xcdbfc433 0x828f2190 0xbce60cee 0x880a08b2 0x22973aaa 0x516eb4f9 0x6acbb587 0x66a3534d 0xe6e6d74d 0x2554958 0x34df2793 0xb778bb0 0x3b7d207c 0x4b32a30b 0x271df04e 0x9d9d12b2 0xcf0456cb 0xe894e7a8 0xf12019e5 0xd3f0f06e 0xc18ea3e5 0xf118e5d9 0xba9d79d0 0xee76b34b 0xf3b74480 0xd94f177f 0x6d6dba39 0x4155d658 0x7aa4533a 0x67b81eee 0x47b72115 0x4c2fa869 0x5938e8e2 0x32e84c21 0xf2724634 0x2793e0b3 0x6a9a54e3 0x2c8fb982 0x5bd7865a 0x5d5ed1e2 0x6f6d32d0 0x30268d75 0x15b725f4
+userdata 13 0xf43c36b5 0x3f85a3c6 0x487c2c8b 0xf6ddd1dd 0xdcef4d63 0x8a8286af 0x8628fed8 0xee8f1172 0x37951833 0xafe941d4 0x5199d9cd 0x391d7443 0x78bc7219
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 811.60 MiB | 811.72 MiB | +120.0 KiB | 160 -> 161 |
| `odm` | `main_a` | unchanged | 887.49 MiB | 887.49 MiB | 0 B | 1175 -> 1175 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 2.99 GiB | -524.0 KiB | 1671 -> 1671 |
| `system` | `main_a` | resized | 782.15 MiB | 782.14 MiB | -8.0 KiB | 4012 -> 4012 |
| `system_dlkm` | `main_a` | unchanged | 7.11 MiB | 7.11 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 697.09 MiB | 697.09 MiB | +4.0 KiB | 2408 -> 2408 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.15 MiB | 17.16 MiB | +4.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS2.0.204.0.VNEMIXM` | `OS2.0.205.0.VNEMIXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `13` | `14` |
| `system` | `ro.build.version.security_patch` | changed | `2025-10-01` | `2025-11-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-10-01` | `2025-11-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Tue Oct 14 18:53:29 UTC 2025` | `Thu Nov 13 03:16:49 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1760468009` | `1763003809` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Tue Oct 14 18:53:29 UTC 2025` | `Thu Nov 13 03:16:49 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1760468009` | `1763003809` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `product` | `ro.product.build.date` | `Wed Oct 15 02:56:23 CST 2025` | `Thu Nov 13 11:18:57 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1760468183` | `1763003937` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `system` | `ro.build.date` | `Wed Oct 15 02:56:08 CST 2025` | `Thu Nov 13 11:18:41 CST 2025` |
| `system` | `ro.build.date.utc` | `1760468168` | `1763003921` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.205.0.VNEMIXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.206.0.VNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-820687-hl3m6-gjdml-gd3dv` | `pangu-build-component-system-861187-tvn5c-blmv8-h6432` |
| `system` | `ro.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `system` | `ro.system.build.date` | `Wed Oct 15 02:56:08 CST 2025` | `Thu Nov 13 11:18:41 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1760468168` | `1763003921` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Tue Oct 14 18:53:29 UTC 2025` | `Thu Nov 13 03:16:49 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1760468009` | `1763003809` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Oct 15 02:56:08 CST 2025` | `Thu Nov 13 11:18:41 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1760468168` | `1763003921` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Tue Oct 14 18:53:29 UTC 2025` | `Thu Nov 13 03:16:49 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1760468009` | `1763003809` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Tue Oct 14 18:53:29 UTC 2025` | `Thu Nov 13 03:16:49 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1760468009` | `1763003809` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.205.0.VNEMIXM` | `OS2.0.206.0.VNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.205.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.206.0.VNEMIXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24006 -> 24006 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~22)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | -8.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.2.22` -> `6.2.24` | +219.8 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.39.0.3-gn` -> `14.39.0.6-gn` | -12.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.1` -> `16.14.2` | +52.1 KiB |
| apk | `com.android.thememanager` | updated | `2.7.8.31-global` -> `2.7.9.15-global` | +3.92 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.56` -> `3.1.0.60` | -15.5 KiB |
| apk | `com.milink.service` | updated | `16.1.6.9.2508221852` -> `16.1.7.0.2509111903-global` | +49.4 KiB |
| apk | `com.miui.accessibility` | updated | `V0.6.6.GL` -> `V0.6.7.GL` | +4.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.40.11735-10030227` -> `RELEASE-5.39.40.11770-11031659` | +12.0 KiB |
| apk | `com.miui.misound` | updated | `15-3.0-2-20250821` -> `15-3.0-2-20251027` | +10.0 KiB |
| apk | `com.miui.msa.global` | updated | `2024.01.02.00-release` -> `2025.09.19.00-release` | +78.1 KiB |
| apk | `com.miui.notes` | updated | `1.3.1.3` -> `1.3.2.7` | +2.37 MiB |
| apk | `com.miui.player` | updated | `9.24.05.091817i` -> `9.27.02.103122i` | -6.71 MiB |
| apk | `com.miui.securitycore` | updated | `2.4.1-2-250826` -> `2.4.4-2-251014` | +50.6 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.6.0` -> `G-16.0.6.1` | +73.2 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.6.1.60` -> `5.8.1.60` | +2.00 MiB |
| apk | `com.xiaomi.barrage` | updated | `1.1.9` -> `1.1.12` | -93.2 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `4.2.146.10` -> `4.2.193.10` | +42.7 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.5.18.0` -> `16.0.5.44.0` | -1.8 KiB |
| apk | `com.android.phone` | updated | `15` -> `15` | -12.0 KiB |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 0 symbol ABI changed, 16 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 5 | 155 | 0 |
| `odm` | 0 | 0 | 19 | 1156 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 37 | 1634 | 20 |
| `system` | 0 | 0 | 163 | 3849 | 158 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 40 | 2368 | 36 |
| `vendor` | 0 | 0 | 24 | 6017 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
