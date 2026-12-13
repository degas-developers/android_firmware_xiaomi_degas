# Firmware Diff: `OS3.0.303.0.WNEMIXM` -> `OS3.0.305.0.WNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| Build Date | 2026-08-06 | 2026-09-16 |
| HyperOS | 3.1 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-08-01 | 2026-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 4 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (40 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~11 |
| APEX modules added / removed / updated | +0 / -0 / ~3 |
| Partition filesystem entries | +0 / -0 / ~1074 (15723 unchanged, 913 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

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
-ro.bootimage.build.date=Thu Aug  6 10:17:07 CST 2026
-ro.bootimage.build.date.utc=1785982627
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys
+ro.bootimage.build.date=Wed Sep 16 21:51:35 CST 2026
+ro.bootimage.build.date.utc=1789566695
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.303.0.WNEMIXM
+ro.bootimage.build.version.incremental=OS3.0.305.0.WNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `94f6ea54ac2d` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `34d5602d3110` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `c2e6952e72ee` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `f4728c0d7106` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `4d15843d1a43` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `934b05ca9714` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `c6cc62b1444d` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `95512317e85d` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `b6336af1d45e` | - |
| `images/crclist.txt` | changed | 580 B | 579 B | -1 B | `0839a3734711` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `1d7d34d01e56` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `70c684f584a5` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `ee13c13c4fdb` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `dd46fa7e1e38` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d09bbb3b95f1` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `b3881a2fded7` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `a69ec6061355` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `8282370b7889` | `84c6ff760_202608060218` -> `84c6ff760_202609161353` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `039f784c174a` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `948a430dd2bf` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `558258142360` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -1.2 KiB | `4fec1cb28e7a` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `1275b8f390aa` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `7dd12d8762f2` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | 0 B | `aa54ab2b6b3d` | `20260806-021833` -> `20260916-135353` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `465eea670def` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `2020147f0af4` | - |
| `images/sparsecrclist.txt` | changed | 898 B | 912 B | +14 B | `53e3185f2cad` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `645600a47129` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `6418967fbccb` | - |
| `images/super.img` | changed | 8.24 GiB | 8.24 GiB | +5.17 MiB | `1e8cf2764c74` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `31e520319d55` | - |
| `images/userdata.img` | changed | 1.58 GiB | 1.58 GiB | 0 B | `0094608308cb` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `e54f4eaf29ab` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `4a5d976ca2c7` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `9f0889c28c7c` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `1437ee952291` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e96f1d6e2555` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `0013c9c3ffb6` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x9110e8e2
-init_boot_a 0x35870339
-mcupm_a 0xa614246e
-mcf_ota_a 0x6bdd6ec6
-gz_a 0xd0196940
-spmfw_a 0x42247b7f
-mvpu_algo_a 0xe0d08bc2
-pi_img_a 0x878efcfe
-connsys_bt_a 0x22330aa5
-connsys_gnss_a 0xf4750ccd
-vbmeta_vendor_a 0xbe8ccec1
-connsys_wifi_a 0xfdc4c5ad
-preloader2 0x451a1741
-dtbo_a 0xb8ef878f
-gpueb_a 0xb40e6980
-vbmeta_a 0x8169f30
-scp_a 0xae19e3cf
-boot_a 0xba65d0ca
-preloader1 0x451a1741
-lk_a 0xda69d800
-ccu_a 0x2093cf16
-vcp_a 0x680c622b
-apusys_a 0x2ce4acb1
-dpm_a 0x8eb08fb2
-sspm_a 0x7a6cbbd2
-tee_a 0x5d4400fd
-vbmeta_system_a 0x8302c9ab
-logo_a 0xd77418a1
+vendor_boot_a 0xbe78f52e
+init_boot_a 0x7adc643
+mcupm_a 0xb9845e6f
+mcf_ota_a 0xc4358b38
+gz_a 0x8bff66c1
+spmfw_a 0x271059f
+mvpu_algo_a 0x53fe4da4
+pi_img_a 0x36e553eb
+connsys_bt_a 0x2925cb57
+connsys_gnss_a 0x8315b7d2
+vbmeta_vendor_a 0xd183a67d
+connsys_wifi_a 0x945615f3
+preloader2 0xe696b373
+dtbo_a 0x88aca074
+gpueb_a 0x45027be7
+vbmeta_a 0x39193a55
+scp_a 0xba8147c4
+boot_a 0xfa709246
+preloader1 0xe696b373
+lk_a 0x71457c51
+ccu_a 0x41cc4876
+vcp_a 0xfdf7e87e
+apusys_a 0x568a8045
+dpm_a 0xc4f10d2f
+sspm_a 0x25855796
+tee_a 0x9342abfc
+vbmeta_system_a 0x5af9d6c4
+logo_a 0xf5f0c42e
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 66 0xb8018a13 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0x41852f91 0x3b527042 0xca259171 0x9090c78 0x58747011 0xc56c32b 0xb590e75b 0x5e313350 0x4c0d8b4e 0xc897521d 0xe163e554 0x23d621e1 0x6e4a0b12 0x3b26818e 0xf11c9444 0x119a050f 0xf8b2e461 0x27c67ff8 0x90b4b111 0xa594c3b0 0xbd1b1471 0xa27a2642 0x3fbd509d 0xdf4ed41f 0x98c112f9 0xa1b16ef4 0x5aa050a4 0x74799cfa 0xcb3f0202 0xc631f4b 0xa859b5ce 0x4d432fea 0x6ea0b35f 0x25bbe167 0xefe56f59 0x98b2f2b8 0xd65a48b1 0x9079c929 0xbf814928 0x2e4c0e3 0xc623ac50 0xab0b5a39 0xbd05bdf7 0x7d6d32ae 0x5f3cb255 0x693f9421 0x19901200 0x649a85a6 0x84140e11 0xcc33a45 0x559d2c41 0x1257507e 0x2a6ad89a 0x39cc8369 0xfc897ca 0x35d98605 0x17472732 0x4af0aa16 0x48293e52 0x78177df4
-userdata 13 0x2b650f30 0x22f5f044 0xdc356e38 0x37963662 0x7ad9b68 0xd6d6e228 0x5aab83d0 0x7191739c 0x8f87f392 0x13ae15a8 0xe6f1b58c 0x6b5be9d7 0xbb665f30
+super 67 0x9fb705e0 0x10ad5a47 0x2d571572 0x5e40d7be 0x2f939ec5 0xe3968090 0xae617c5b 0x33af4d4a 0x715d86d1 0xdf1a1564 0x36dc1c8f 0x5a4b614d 0x3e458ecf 0x2518ceb6 0x1c2bb4c0 0xe4f02a03 0xe163e554 0x23d621e1 0xe017611b 0x54367f35 0xac34bc06 0x5145ddf2 0xc086b567 0xf0129829 0x8a758576 0x16a170df 0x7f659d1b 0xcb992af2 0x8108b792 0x25f24974 0xdc900c84 0xd7ab8c76 0xc613b67a 0xef143374 0x1dad06d9 0x28e9fe1e 0x3e01edf0 0xdd87aae1 0x99cd334a 0x486cc12b 0x5badab00 0x4c75a66c 0x6300edd9 0xe9b4406c 0xc2684d5c 0xb587d56 0x555e63cc 0xb078356c 0xd79248a9 0xda622c3f 0xdc8cc0bd 0x737ffe06 0xcc4a340f 0x4cdabe0f 0x55e6bcc5 0x34c158c5 0xb04bc55e 0xd23565bc 0xdcaf835a 0x88364869 0xbf985f3c 0xb47adda4 0xb3aad57c 0xa87eddd 0xd170076c 0x91e7a3d6 0x7ce9bfb
+userdata 13 0x6d7fe9a1 0x22f5f044 0xdc356e38 0x37963662 0x7ad9b68 0xd6d6e228 0x5aab83d0 0x7191739c 0x8f87f392 0x13ae15a8 0xe6f1b58c 0x6b5be9d7 0xbb665f30
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | unchanged | 894.65 MiB | 894.65 MiB | 0 B | 267 -> 267 |
| `odm` | `main_a` | unchanged | 895.48 MiB | 895.48 MiB | 0 B | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.18 GiB | 3.18 GiB | +5.17 MiB | 1843 -> 1843 |
| `system` | `main_a` | resized | 839.62 MiB | 839.61 MiB | -4.0 KiB | 4225 -> 4225 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 908.62 MiB | +4.0 KiB | 2896 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +4.0 KiB | 6056 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | changed | `OS3.0.302.0.WNEMIXM` | `OS3.0.303.0.WNEMIXM` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `20` | `21` |
| `system` | `ro.build.version.security_patch` | changed | `2026-08-01` | `2026-09-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-02-01` | `2026-09-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Aug  6 02:13:18 UTC 2026` | `Wed Sep 16 13:48:50 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1785982398` | `1789566530` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Aug  6 02:13:18 UTC 2026` | `Wed Sep 16 13:48:50 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1785982398` | `1789566530` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `product` | `ro.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `product` | `ro.product.build.date` | `Thu Aug  6 10:17:57 CST 2026` | `Wed Sep 16 21:52:42 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1785982677` | `1789566762` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `system` | `ro.build.date` | `Thu Aug  6 10:17:07 CST 2026` | `Wed Sep 16 21:51:35 CST 2026` |
| `system` | `ro.build.date.utc` | `1785982627` | `1789566695` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.303.0.WNEMIXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.305.0.WNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-1242568-x0nsn-jrk5c-s1gtk` | `pangu-build-component-system-702535-h1hs6-ndr5s-pb04j` |
| `system` | `ro.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `system` | `ro.system.build.date` | `Thu Aug  6 10:17:07 CST 2026` | `Wed Sep 16 21:51:35 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1785982627` | `1789566695` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Aug  6 02:13:18 UTC 2026` | `Wed Sep 16 13:48:50 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1785982398` | `1789566530` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Aug  6 10:17:07 CST 2026` | `Wed Sep 16 21:51:35 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1785982627` | `1789566695` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Aug  6 02:13:18 UTC 2026` | `Wed Sep 16 13:48:50 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1785982398` | `1789566530` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Aug  6 02:13:18 UTC 2026` | `Wed Sep 16 13:48:50 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1785982398` | `1789566530` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.303.0.WNEMIXM` | `OS3.0.305.0.WNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.303.0.WNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.305.0.WNEMIXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 24887 -> 24887 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~14)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +4.0 KiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | -8.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | -8.0 KiB |
| apk | `com.android.nfc` | updated | `16` -> `16` | -876 B |
| apk | `com.xiaomi.aicr` | updated | `3.17.3` -> `3.63.2` | +7.40 MiB |
| apk | `com.android.phone` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.contacts` | updated | `16` -> `16` | 0 B |
| apk | `com.android.providers.telephony` | updated | `16` -> `16` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `16` -> `16` | 0 B |
| apk | `com.android.server.telecom` | updated | `16` -> `16` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `16` -> `16` | 0 B |
| apk | `com.android.settings` | updated | `16` -> `16` | 0 B |
| apk | `com.android.systemui` | updated | `16.03.251211.r` -> `16.03.251211.r` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 2 symbol ABI changed, 91 rebuilt)</summary>

- Symbols changed `system_ext/lib64/libhyper_os_aidl.dylib.so`: -exports (25): `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE14reserve_rehashNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_8RawTableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtBV_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE7reserveNCINvNtB8_3map11make_hasherBQ_B1v_NtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE0EB1Y_`, `_RINvMs6_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_8DebugMap7entriesRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlERINtNtB18_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtNtCs9ayzTb0J3Pg_3std11collections4hash3map4IterB13_B1J_EEB2d_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner13drop_elementsTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1f_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2j_`, `_RINvMsa_NtCskdRUI4vCKvA_9hashbrown3rawNtB6_13RawTableInner16drop_inner_tableTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB1i_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENtNtB1i_5alloc6GlobalEB2m_`, `_RINvMsi_NtCskdRUI4vCKvA_9hashbrown3rawINtB6_12RawIterRangeTTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB10_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEE9next_implKb0_EB24_`, `_RINvYNtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateNtNtCsfFOaid8y7no_4core4hash11BuildHasher8hash_oneRTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEECs1i9ydcgvz0_13hyper_os_aidl`, `_RNvMNtCskdRUI4vCKvA_9hashbrown11rustc_entryINtNtB4_3map7HashMapTNtNtCsbT0JEzhv6Ol_5alloc6string6StringlEINtNtB14_4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoENtNtNtCs9ayzTb0J3Pg_3std4hash6random11RandomStateE11rustc_entryB28_` (+17 more in diff JSON); +exports (43): `_RINvMs5_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel5writeRINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2n_`, `_RINvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB6_9DebugList7entriesRINtNtCsbT0JEzhv6Ol_5alloc4sync3ArcNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtNtBa_5slice4iter4IterB14_EEB1O_`, `_RINvMs8_NtCsg8s7oPYrYxu_6binder6parcelNtB6_14BorrowedParcel4readINtNtCsbT0JEzhv6Ol_5alloc3vec3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEEEB2l_`, `_RINvMs_NtCsbT0JEzhv6Ol_5alloc3vecINtB5_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE11resize_withNvYBF_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEB1t_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters3map3MapINtNtNtBL_5slice4iter4IterINtNtB8_4sync3ArcB1i_EENCNvMs7_NtNtNtNtB1s_3ext7android6widget16remote_views_extNtB4C_20ApplicationInfoCache15write_to_parcel0EEB1u_`, `_RINvMsi_NtCsbT0JEzhv6Ol_5alloc3vecINtB6_3VecINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEE14extend_trustedINtNtNtNtBL_4iter8adapters4take4TakeINtNtNtB3g_7sources11repeat_with10RepeatWithNvYBG_NtNtNtCsg8s7oPYrYxu_6binder6parcel10parcelable11Deserialize6uninitEEEB1u_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect13needs_reallocINtNtCsfFOaid8y7no_4core6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEINtNtB6_4sync3ArcB1D_EEB1P_`, `_RINvNtNtCsbT0JEzhv6Ol_5alloc3vec16in_place_collect18from_iter_in_placeINtNtNtNtCsfFOaid8y7no_4core4iter8adapters10filter_map9FilterMapINtNtB4_9into_iter8IntoIterINtNtB1f_6option6OptionNtNtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src7android7content2pm15ApplicationInfo15ApplicationInfoEENCNvMs7_NtNtNtNtB36_3ext7android6widget16remote_views_extNtB4F_20ApplicationInfoCache16read_from_parcels_0EINtNtB6_4sync3ArcB2W_EEB38_` (+35 more in diff JSON)
- Symbols changed `system_ext/lib64/libhyper_os_appwidget_private.dylib.so`: +imports (1): `_RNvMs7_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache17update_and_get_id`; -imports (1): `_RNvMs8_NtNtNtNtNtCs1i9ydcgvz0_13hyper_os_aidl3src3ext7android6widget16remote_views_extNtB5_20ApplicationInfoCache3put`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 1 | 266 | 0 |
| `odm` | 0 | 0 | 19 | 1162 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 73 | 1770 | 67 |
| `system` | 0 | 0 | 576 | 3649 | 540 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 377 | 2519 | 306 |
| `vendor` | 0 | 0 | 23 | 6033 | 0 |
| `vendor_dlkm` | 0 | 0 | 3 | 250 | 0 |
