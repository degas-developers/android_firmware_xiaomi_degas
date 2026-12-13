# Firmware Diff: `OS2.0.4.0.VNERUXM` -> `OS2.0.101.0.VNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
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
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 6 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +2 / -2 / ~66 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +5 / -12 / ~1086 (14613 unchanged, 885 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~2 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 2 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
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
-ro.bootimage.build.date=Mon Feb 10 08:31:55 UTC 2025
-ro.bootimage.build.date.utc=1739176315
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys
+ro.bootimage.build.date=Wed Mar 26 09:33:24 UTC 2025
+ro.bootimage.build.date.utc=1742981604
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.4.0.VNERUXM
+ro.bootimage.build.version.incremental=OS2.0.101.0.VNERUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `9f7a6427d1f5` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `60cfe6de0775` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `9e0262ba0ec1` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `7317bf1435a7` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `e7b8edaf4df8` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `7b4387e7f89a` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `c836f58bc046` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `b99bff0fbd2c` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `53bef64520bb` | - |
| `images/crclist.txt` | changed | 577 B | 580 B | +3 B | `c1d09590c131` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `2ea4f2fdc65b` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `6820c1b62f9f` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `717dd18805f2` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `f7c922878410` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `1c4e5c290afe` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `b636cdc1c5db` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `af33517300b6` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `b3e6d8b747ec` | `b2e4d41_202502100836` -> `b2e4d4181_202503260938` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `05ff0d98441e` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `cae3d10eb06b` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `db051df8eade` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.24 MiB | +12.8 KiB | `580db7eea688` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `5f2a072e385d` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `04784a658c3b` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `bfed03291898` | `20250210-083656` -> `20250326-093848` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `f54ca2c1eb48` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `111067d9feb2` | - |
| `images/sparsecrclist.txt` | changed | 867 B | 865 B | -2 B | `a53de4e85998` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `5d58e7eb3184` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `83372412749a` | - |
| `images/super.img` | changed | 7.50 GiB | 7.50 GiB | -444.0 KiB | `c2720631914a` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `1ab2e956e0cf` | - |
| `images/userdata.img` | changed | 1.82 GiB | 1.82 GiB | 0 B | `a1f6eeb225fd` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `ebc309d1b39b` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `daa81baf001e` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8446c6e15a73` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `faff007483eb` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `774c4b7cf6dd` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `031a4d7b1b42` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xa04bd01
-init_boot_a 0x7c54053f
-mcupm_a 0xd44c9651
-mcf_ota_a 0xfe60d5a4
-gz_a 0x59a738b3
-spmfw_a 0x46098ef4
-mvpu_algo_a 0x9eeb983
-pi_img_a 0x3bcc77b2
-connsys_bt_a 0x50c191c
-connsys_gnss_a 0x1f956db5
-vbmeta_vendor_a 0x97b5bb90
-connsys_wifi_a 0x36785e91
-preloader2 0x4de1bb6c
-dtbo_a 0xa291565d
-gpueb_a 0x63d58944
-vbmeta_a 0x8d2f7b7a
-scp_a 0xd5134d71
-boot_a 0x99aabcef
-preloader1 0x4de1bb6c
-lk_a 0x43e6d26c
-ccu_a 0x3f47b9c6
-vcp_a 0x4f67b6bb
-apusys_a 0xeb2abcc3
-dpm_a 0x4ef36f13
-sspm_a 0xe9fe8862
-tee_a 0x51b28491
-vbmeta_system_a 0x54744011
-logo_a 0x27897fc
+vendor_boot_a 0x2276ecf5
+init_boot_a 0x95e4530d
+mcupm_a 0xad8e93d4
+mcf_ota_a 0x710a3a9
+gz_a 0xf4c72d8d
+spmfw_a 0x49385503
+mvpu_algo_a 0xb46e200b
+pi_img_a 0xa8b48980
+connsys_bt_a 0x6188cb2e
+connsys_gnss_a 0xfffc4adf
+vbmeta_vendor_a 0x476d2257
+connsys_wifi_a 0xbe27b258
+preloader2 0xcd612905
+dtbo_a 0xffaf13a0
+gpueb_a 0x6f0d6de3
+vbmeta_a 0xf6b34d21
+scp_a 0xb00ce1d8
+boot_a 0x86c1b260
+preloader1 0xcd612905
+lk_a 0xe1bc82a3
+ccu_a 0x74a061a0
+vcp_a 0x5d38684b
+apusys_a 0xd215ec39
+dpm_a 0x8b8f9661
+sspm_a 0x80986ef6
+tee_a 0x8479b7b2
+vbmeta_system_a 0x2da3c968
+logo_a 0x93c7b728
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0x479797e0 0x5dfa17c1 0x9991ba9b 0x8d2f5d6 0x2f496486 0xb8e41fe5 0xeca8d816 0xb2cb4ae6 0x32da629a 0xb2b32d39 0xb07cc09b 0xea219bb1 0x28698163 0x82209d8f 0x98efceca 0xe000f00a 0xeb757aab 0x1dcf336c 0xd30da601 0xd13fc877 0xf6ad0f68 0x8e4d0122 0xbb6fc7fd 0x3f34ffab 0x8deff440 0x4f587313 0xe51c1a65 0x1bbc5e6b 0x3398ce27 0x9296389f 0x9ffab2ff 0x268ff889 0xd2bd01d1 0xc5246c9c 0x4c58a6fc 0x935d202c 0xae407717 0xac2b4dc5 0x6a01cfd5 0xf1bb2f8b 0x7474109 0x29b810a4 0x5b17ec67 0x9d22eff 0x57d257d6 0xf8e36914 0x71a59bcb 0x5891c2cf 0xaeddcfd9 0x664d99c0 0xafd44014 0x930a0646 0x9215075a 0x3aa46f44 0x6ebc4dc 0xefc71c35 0x88ba2a84 0x60fdd240 0x2754257d 0x48681e79 0xf9ec85cd
-userdata 15 0xb2222898 0x5820f567 0x6f7b7947 0xdbff4830 0xae05ad2b 0x4d14453e 0xba632b36 0x2662afc 0x69d06ae4 0x536af632 0x5694100c 0x5c04148f 0x4b8805fd 0xe8674fa3 0xa6dbdae4
+super 61 0xa659d2d3 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0xaff411c1 0x8b503b35 0xfe3fece5 0x744cb895 0xfd023f83 0x92ae7b0a 0x95741560 0x90ee5433 0xd422d88 0x2a0a4e4e 0x45d5756b 0x212f557b 0x94ed9783 0x10f117b4 0x720ab5f7 0x775bb3e 0xfe540b0c 0x67738188 0x2fa3018d 0x56566233 0x51f4f8fd 0x922fa045 0x91369b7 0xf2758506 0xd8bcd22 0x6cd1358b 0x2a2ba63c 0x64b85eef 0x7e3104b5 0x1839b409 0x159350cf 0xd6926193 0xf0e32be7 0xd76973a3 0xdd90c08 0x2f459c5 0xa61c21d9 0x3b9899c3 0xac772882 0x51bdf753 0xc3be65a9 0xd6c1d785 0x32edfacc 0xcb54a4fd 0x6afdff22 0xf6c46b97 0x1dded2ea 0x8c4d768 0x8fedf4d1 0xd6d14090 0x1a3d8b7a 0x7c4d9e5d 0x3fff3632 0xbdae63e8 0x5b69ff34 0x48e09979
+userdata 15 0xc129f6bb 0x1e65a208 0x7c90127c 0x79bcc32f 0xffaf00a8 0x90f849e1 0x5adf09c2 0xfecb230f 0x58d2979d 0xf0d3b81a 0x497d9cf5 0xa05b97f9 0xfff7ffa4 0xa6b0fd7b 0x3c65630a
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 643.86 MiB | 706.06 MiB | +62.21 MiB | 111 -> 115 |
| `odm` | `main_a` | unchanged | 885.24 MiB | 885.24 MiB | 0 B | 1166 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.97 GiB | 2.91 GiB | -62.89 MiB | 1679 -> 1668 |
| `system` | `main_a` | resized | 782.78 MiB | 782.84 MiB | +60.0 KiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.88 MiB | 692.87 MiB | -4.0 KiB | 2377 -> 2377 |
| `vendor` | `main_a` | unchanged | 1.59 GiB | 1.59 GiB | 0 B | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `05` | `06` |
| `product` | `persist.sys.hyper_transition_v` | added | - | `2` |
| `system` | `persist.hyper.barfollow_anim` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-01-01` | `2025-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-01-01` | `2025-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Mon Feb 10 08:31:55 UTC 2025` | `Wed Mar 26 09:33:24 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1739176315` | `1742981604` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Mon Feb 10 08:31:55 UTC 2025` | `Wed Mar 26 09:33:24 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1739176315` | `1742981604` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `product` | `ro.product.build.date` | `Mon Feb 10 16:29:51 CST 2025` | `Wed Mar 26 17:35:48 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1739176191` | `1742981748` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `system` | `ro.build.date` | `Mon Feb 10 16:29:36 CST 2025` | `Wed Mar 26 17:35:17 CST 2025` |
| `system` | `ro.build.date.utc` | `1739176176` | `1742981717` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.4.0.VNERUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.101.0.VNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-475294-1lr39-d0jnd-v5771` | `pangu-build-component-system-32326-7nw09-gfgk1-5htkd` |
| `system` | `ro.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `system` | `ro.system.build.date` | `Mon Feb 10 16:29:36 CST 2025` | `Wed Mar 26 17:35:17 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1739176176` | `1742981717` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Mon Feb 10 08:31:55 UTC 2025` | `Wed Mar 26 09:33:24 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1739176315` | `1742981604` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Feb 10 16:29:36 CST 2025` | `Wed Mar 26 17:35:17 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1739176176` | `1742981717` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.101.0.VNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Mon Feb 10 08:31:55 UTC 2025` | `Wed Mar 26 09:33:24 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1739176315` | `1742981604` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Mon Feb 10 08:31:55 UTC 2025` | `Wed Mar 26 09:33:24 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1739176315` | `1742981604` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.4.0.VNERUXM` | `OS2.0.101.0.VNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.4.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.101.0.VNERUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23994 -> 23995 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+2 / -2 / ~68)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.android.soundrecorder` | added (moved from `product`) | `6.1.2.3` | +14.88 MiB |
| apk | `com.miui.notes` | added (moved from `product`) | `1.1.5.5` | +64.65 MiB |
| apk | `com.android.soundrecorder` | removed (moved to `mi_ext`) | `6.1.2.3` | -14.88 MiB |
| apk | `com.miui.notes` | removed (moved to `mi_ext`) | `1.1.5.3` | -64.76 MiB |
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.google.android.as.oss` | updated | `1.0.release.650247599` -> `1.0.release.696479765` | +534.7 KiB |
| apk | `com.mi.global.shop` | updated | `4.13.0` -> `4.15.2` | -2.86 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.8-gn` -> `14.17.0.10-gn` | -3 B |
| apk | `com.mi.globalminusscreen` | updated | `13.33.10` -> `13.33.14` | +201.1 KiB |
| apk | `com.miui.videoplayer` | updated | `2025022506(MiVideo-GROM)` -> `2025022507(MiVideo-GROM)` | +29.1 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202409140` -> `16.202503170` | 0 B |
| apk | `com.xiaomi.calendar` | updated | `16.4.0` -> `16.6.0` | +56.3 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.0.2.0` -> `36.6.2.0` | -683.7 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.10` -> `13.2204.12` | +129.3 KiB |
| apk | `android.aosp.overlay.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.camera` | updated | `5.3.001120.2` -> `5.3.001190.1` | +16.5 KiB |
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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 12 symbol ABI changed, 29 rebuilt)</summary>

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
| `mi_ext` | 4 | 0 | 13 | 98 | 0 |
| `odm` | 0 | 0 | 23 | 1143 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 1 | 12 | 155 | 1512 | 93 |
| `system` | 0 | 0 | 570 | 3441 | 531 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 299 | 2078 | 261 |
| `vendor` | 0 | 0 | 21 | 6020 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 247 | 0 |
