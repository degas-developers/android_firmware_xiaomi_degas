# Firmware Diff: `OS3.0.302.0.WNETWXM` -> `OS3.0.303.0.WNETWXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Taiwan (`tw`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| Build Date | 2026-06-11 | 2026-08-11 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-06-01 | 2026-08-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 3 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +0 / -0 / ~933 (15814 unchanged, 792 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Jun 11 21:40:17 CST 2026
-ro.bootimage.build.date.utc=1781185217
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys
+ro.bootimage.build.date=Tue Aug 11 19:55:47 CST 2026
+ro.bootimage.build.date.utc=1786449347
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETWXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.302.0.WNETWXM
+ro.bootimage.build.version.incremental=OS3.0.303.0.WNETWXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `9fba5ca36b33` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `36795f142513` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `98d75074fb17` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `3b222cb658bb` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `35016e44bf10` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `6489f331cee8` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `893fed82aa26` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `ecc97c16b049` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `f61365e3d526` | - |
| `images/crclist.txt` | changed | 576 B | 579 B | +3 B | `a2b035786f64` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `12826737c57d` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `1a98a6f8297c` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `ee73e2d79651` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `51d71ff6166f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `0d647271858a` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `2c3c49318f5d` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `ceec8e6b5db1` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `14f66c395f33` | `84c6ff760_202606111340` -> `84c6ff760_202608111147` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d00b29ab9304` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `c43005c30dad` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `0635e000ca81` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | +4.4 KiB | `e98daf3a99ac` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `6219e1a75c3f` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2237018d13a8` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `df7ae55caf7b` | `20260611-134009` -> `20260811-114709` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `1a66dc57f521` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `36fb175235fa` | - |
| `images/sparsecrclist.txt` | changed | 801 B | 800 B | -1 B | `3b43b036d400` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `ee9507301317` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2ce5edc8ad18` | - |
| `images/super.img` | changed | 8.02 GiB | 8.02 GiB | -8.0 KiB | `e2e8883620da` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `e8f369cae006` | - |
| `images/userdata.img` | changed | 515.34 MiB | 515.34 MiB | 0 B | `a3d2cca956d4` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `47cdf3770cb6` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `4f3b8ac361db` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8387a84626a4` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `59761ca327f4` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `d49701976b82` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `90022e1f51cd` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x41405824
-init_boot_a 0xbb2be0ba
-mcupm_a 0x73ddb317
-mcf_ota_a 0x854c0e46
-gz_a 0x360f34
-spmfw_a 0xd6d202d
-mvpu_algo_a 0x4574435e
-pi_img_a 0x24597329
-connsys_bt_a 0x2e0c89ee
-connsys_gnss_a 0xf8fbdc20
-vbmeta_vendor_a 0xc25ace44
-connsys_wifi_a 0x57c445f9
-preloader2 0x472c63ef
-dtbo_a 0xd0d919e9
-gpueb_a 0x6252ee08
-vbmeta_a 0x620f3156
-scp_a 0x8d250d69
-boot_a 0x4d8f36fc
-preloader1 0x472c63ef
-lk_a 0xa9f2fc90
-ccu_a 0xdc43d6be
-vcp_a 0xe7a5d6ab
-apusys_a 0xb4ffa70c
-dpm_a 0x462f14ae
-sspm_a 0x898562e
-tee_a 0x95b0a30
-vbmeta_system_a 0xe5dced6d
-logo_a 0x70105157
+vendor_boot_a 0x40d58f02
+init_boot_a 0x288ea46f
+mcupm_a 0xbd3b24fd
+mcf_ota_a 0xca457c4f
+gz_a 0xb9dda77a
+spmfw_a 0xce98fe00
+mvpu_algo_a 0x4f7c8401
+pi_img_a 0x48ee00ce
+connsys_bt_a 0xeeca1428
+connsys_gnss_a 0x76b8ccdb
+vbmeta_vendor_a 0xdb604b14
+connsys_wifi_a 0x3cba5417
+preloader2 0x1970b6f1
+dtbo_a 0xd0220e2d
+gpueb_a 0x522bd063
+vbmeta_a 0xe44f2687
+scp_a 0x2109180d
+boot_a 0x8a13af83
+preloader1 0x1970b6f1
+lk_a 0x84ded0f5
+ccu_a 0xdd6951
+vcp_a 0x21ff7489
+apusys_a 0xed932c5a
+dpm_a 0xa4eb9619
+sspm_a 0x63773e60
+tee_a 0x1380114c
+vbmeta_system_a 0x703c72ba
+logo_a 0x8a9ff0ee
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 65 0x9d94ba66 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xaf0cbd8 0xb3b3baf5 0xe91aa896 0x5a646471 0xa09beb74 0xbb881abb 0x7bd785b6 0x68fc6b96 0xd30c2024 0xdf7fe482 0xe163e554 0x23d621e1 0x9f910259 0xfc5601e3 0xf11c9444 0x3a174eda 0xaf257023 0x3b53c2dc 0x5028f6e 0xb94c0fa3 0x55038389 0xa27a2642 0x1ad06da9 0x7c9e53bf 0xa2ad05ea 0x2b53c6f7 0x5c90ae44 0xe69d02c4 0xe6d7e279 0x838d0f44 0x793ca258 0xa869ddd 0xa119a849 0xc64f121e 0x59e4b338 0xa40b5d3e 0x800d7dc 0x1099be96 0x89baea2a 0xa133b093 0x817f8fab 0xb30a99dd 0xda8698b2 0x950b3ceb 0xafd78132 0x97763a4c 0x860e1de3 0xccabe8fa 0xc7b8fc82 0x168813bd 0x834238ab 0x655e478a 0x731b5673 0x353ed6c3 0xceacbd7d 0x6009fe40 0xab201c2f 0xceb608df 0x77662ee1
-userdata 5 0xe63989ab 0x79295f72 0xe59a7adc 0x1eb51f33 0x5363fb35
+super 65 0xefbe811e 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xff598bb0 0xd5d96911 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0xfc58c844 0x1a402399 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0xde314f23 0x8ccd52f9 0xc23a3bb8 0xf8be5382 0xc631f4b 0xb0fcd369 0x5d7c8a73 0x39dd09a 0xcb26efcc 0x1e88df9f 0x45e66a20 0x4ac36ad2 0x3988fddb 0x95128f31 0x117f2664 0x96b7c478 0xb8c6a32e 0x97273460 0x7d6d32ae 0x5f3cb255 0x693f9421 0x19901200 0x7b38d526 0x37c0429c 0xcc33a45 0x903a5546 0x6bf08a03 0xb0fbd367 0xba40a155 0x6076751d 0xe7c6b990 0xab201c2f 0xceb608df 0xd7bd3844
+userdata 5 0x86ad5a1b 0x79295f72 0xe59a7adc 0x1eb51f33 0x5363fb35
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 669.82 MiB | 669.82 MiB | 0 B | 217 -> 217 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | unchanged | 3.18 GiB | 3.18 GiB | 0 B | 1843 -> 1843 |
| `system` | `main_a` | unchanged | 839.62 MiB | 839.62 MiB | 0 B | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | -8.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | -4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.20 MiB | +4.0 KiB | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.302.0.WNETWXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `system` | `ro.build.version.security_patch` | changed | `2026-06-01` | `2026-08-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Jun 11 13:34:42 UTC 2026` | `Tue Aug 11 11:42:08 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1781184882` | `1786448528` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Jun 11 13:34:42 UTC 2026` | `Tue Aug 11 11:42:08 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1781184882` | `1786448528` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `product` | `ro.product.build.date` | `Thu Jun 11 21:41:09 CST 2026` | `Tue Aug 11 19:57:08 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1781185269` | `1786449428` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETWXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `system` | `ro.build.date` | `Thu Jun 11 21:40:17 CST 2026` | `Tue Aug 11 19:55:47 CST 2026` |
| `system` | `ro.build.date.utc` | `1781185217` | `1786449347` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.302.0.WNETWXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNETWXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-656694-2b5vk-gm2cc-7gqkr` | `pangu-build-component-system-825488-vkrjk-prmb3-xbf0s` |
| `system` | `ro.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `system` | `ro.system.build.date` | `Thu Jun 11 21:40:17 CST 2026` | `Tue Aug 11 19:55:47 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1781185217` | `1786449347` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETWXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Jun 11 13:34:42 UTC 2026` | `Tue Aug 11 11:42:08 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1781184882` | `1786448528` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Jun 11 21:40:17 CST 2026` | `Tue Aug 11 19:55:47 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1781185217` | `1786449347` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNETWXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Jun 11 13:34:42 UTC 2026` | `Tue Aug 11 11:42:08 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1781184882` | `1786448528` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Jun 11 13:34:42 UTC 2026` | `Tue Aug 11 11:42:08 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1781184882` | `1786448528` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.302.0.WNETWXM` | `OS3.0.303.0.WNETWXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.302.0.WNETWXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNETWXM:user/release-keys` |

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
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 73 rebuilt)</summary>


</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 3 | 214 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 76 | 1767 | 68 |
| `system` | 0 | 0 | 433 | 3792 | 418 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 372 | 2524 | 306 |
| `vendor` | 0 | 0 | 25 | 6031 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
