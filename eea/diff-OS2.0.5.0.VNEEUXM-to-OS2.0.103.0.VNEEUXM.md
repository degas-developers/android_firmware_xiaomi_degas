# Firmware Diff: `OS2.0.5.0.VNEEUXM` -> `OS2.0.103.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| Build Date | 2025-01-20 | 2025-03-13 |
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
| Functional property changes (metadata churn) | 7 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +0 / -0 / ~56 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +100 / -17 / ~1147 (14627 unchanged, 886 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~4 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~2 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~6 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 6 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/mtk_charger_framework.ko`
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
-ro.bootimage.build.date=Sun Jan 19 16:32:21 UTC 2025
-ro.bootimage.build.date.utc=1737304341
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys
+ro.bootimage.build.date=Thu Mar 13 12:50:22 UTC 2025
+ro.bootimage.build.date.utc=1741870222
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.5.0.VNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.103.0.VNEEUXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `b534cb25233d` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `2da62a8a4ebd` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | 0 B | `168d95b228dd` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `7baa77453908` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `ea4cdee8d58f` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `972a480e70a2` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `cb67d7b8bfb6` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `d8d0be94ac9c` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `c8ded7dbed8f` | - |
| `images/crclist.txt` | changed | 579 B | 580 B | +1 B | `32bc125f7f71` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `032e4e060e5a` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `f2359233433e` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `d143e30a5763` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `e91cf832a2f9` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `ccf2f0c2bd4e` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `a9d0fbd4f1e5` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c8310824f234` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `56ff28b0e4aa` | `b2e4d41_202501191637` -> `b2e4d4181_202503131257` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `d2fe67898097` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `6ff4349c7155` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `c08e7e979254` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.23 MiB | +1.9 KiB | `3c889cc3b301` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P63` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `6fb16d65b5c7` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `fb65cc0665cf` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `0bddcc25c14e` | `20250119-163716` -> `20250313-125727` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +3 B | `4dda3ade2fef` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `ce180a228f86` | - |
| `images/sparsecrclist.txt` | changed | 836 B | 824 B | -12 B | `8fc0c9d3b5cf` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `e5c9f35d95cb` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `4f7da628d691` | - |
| `images/super.img` | changed | 7.72 GiB | 7.70 GiB | -28.18 MiB | `d8a56a9b6239` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `1896690391a9` | - |
| `images/userdata.img` | changed | 1.22 GiB | 1.18 GiB | -46.13 MiB | `297918552a78` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `b99f5cf1f82a` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `f0939cc8c2a7` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `cbc20854f21a` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `3eeeb27a4184` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `e5c2b4e96ee3` | - |
| `misc.txt` | changed | 154 B | 158 B | +4 B | `d2c93aa5ac14` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x8e8b320b
-init_boot_a 0x224dc54b
-mcupm_a 0x3760878d
-mcf_ota_a 0xa08446b1
-gz_a 0xbced42f7
-spmfw_a 0xcf9e577c
-mvpu_algo_a 0x81872e6a
-pi_img_a 0x8e360feb
-connsys_bt_a 0xfc1abf25
-connsys_gnss_a 0xf366040
-vbmeta_vendor_a 0x2e5109f9
-connsys_wifi_a 0x63c16c50
-preloader2 0x1e6cb13f
-dtbo_a 0xeb533173
-gpueb_a 0xc73a1a6
-vbmeta_a 0xe6ef404e
-scp_a 0x82022019
-boot_a 0x913ac0ba
-preloader1 0x1e6cb13f
-lk_a 0x2e48d16c
-ccu_a 0x769e4f89
-vcp_a 0xd6f07686
-apusys_a 0xd1ab2263
-dpm_a 0x332880a6
-sspm_a 0x136813aa
-tee_a 0x51c88e88
-vbmeta_system_a 0xa7daa4ef
-logo_a 0xdc08079c
+vendor_boot_a 0xe361ff24
+init_boot_a 0xb0b25197
+mcupm_a 0x20889128
+mcf_ota_a 0x85fd4d0e
+gz_a 0x5be974f1
+spmfw_a 0x30fe0882
+mvpu_algo_a 0x5dc716bd
+pi_img_a 0x22bc39e2
+connsys_bt_a 0x266d700b
+connsys_gnss_a 0x209549f
+vbmeta_vendor_a 0x56aed392
+connsys_wifi_a 0xebccc44a
+preloader2 0x64cf2fb0
+dtbo_a 0x4eca4ed0
+gpueb_a 0x24997ae7
+vbmeta_a 0x8e586f8c
+scp_a 0xb88ef48f
+boot_a 0x89e32956
+preloader1 0x64cf2fb0
+lk_a 0x896655d3
+ccu_a 0xf199d91d
+vcp_a 0xe5522efb
+apusys_a 0xfa3e1e25
+dpm_a 0xee79a04e
+sspm_a 0xef76e9c6
+tee_a 0xee61172f
+vbmeta_system_a 0xa8eacf06
+logo_a 0x9e1d35fc
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 63 0x65618fac 0x5dfa17c1 0x9991ba9b 0x14852a71 0x3a5c2a39 0x259d0ae8 0x3d7c112a 0x20ebb617 0x32da629a 0xfb61efc 0x20d13cde 0x9b56d757 0x192e8ad7 0x76513c7f 0xe44df89e 0x9de3b333 0x3ce70b15 0x2f432f4b 0x4866cd7d 0x7a96dce5 0x82d7da30 0x3af68dad 0x284c3d1 0x8f9c12c2 0xd2317915 0x26a8b423 0x61ef5acb 0x96512b6e 0x2ade6ec8 0xa8f1bb52 0xe810e494 0xccacfea 0x7db773eb 0xe25add0d 0x62449e5e 0x3ce44eb4 0xeacc5483 0x6e01b5df 0xe010ab35 0x54065af5 0x626e258f 0xddb90c31 0xd45e756d 0x42492de5 0xfbf48f53 0x24ed9e44 0x6180b969 0x57acc77b 0x4925e6dd 0xae216fb0 0x5be2b022 0x324837ee 0x2347e541 0xa49b7b1e 0xf136bfe3 0x42ecba7b 0x3079ae8e 0x6877c11c 0xcc6aae7b 0x2f011839 0x6d961e43 0xf0c3a58d 0x2d38c550
-userdata 10 0xd049e3a1 0x4a96bde0 0x73235cb8 0x8867ed8b 0xabcf999b 0x8f2d7c31 0x37eb6962 0xe3c3c06a 0x48955eb7 0x612c542c
+super 62 0x434b2f93 0x5dfa17c1 0x9991ba9b 0xacdc310a 0x558077f4 0xaff411c1 0x3c7819e9 0x48b66fb1 0x50dc4251 0x7b353583 0x5dafbd4 0xcd29d03d 0xa92120c4 0x6fde3b42 0x9e237c4f 0xc38e10d4 0x64856122 0xf3a62290 0x7cd8fc7b 0x83e35338 0x8b19743e 0xc9008c5a 0x9a2bd6b0 0xb52f26f1 0xdea1e357 0x8e54cecd 0x41ba1e7a 0x679f6121 0x322115de 0xcafff9e2 0x4b451e6d 0x79e009a3 0x71c3287a 0x1cf5aa82 0x69098953 0xbf4e724a 0x159350cf 0xbb9af372 0xd2826e52 0xd76973a3 0x9533c69 0xf7275135 0xaf9db6cb 0xecf5d453 0xac772882 0x51bdf753 0x9cc8f895 0xe1921a39 0x38462689 0xec73747b 0x2b95a706 0xf6c46b97 0x1dded2ea 0x8c4d768 0x8fedf4d1 0x1cce7d45 0xd8c727f 0xf7f843b6 0xa23f5a4e 0x443fdea2 0xb9c200c3 0xd2f39daf
+userdata 10 0x26e5e326 0x283be443 0x23dd9513 0x45121b7c 0xc1dfa31a 0x63f7426a 0xc248794c 0x83f94dee 0xfe1a78e3 0x7aad42b5
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 779.89 MiB | 780.01 MiB | +116.0 KiB | 267 -> 267 |
| `odm` | `main_a` | resized | 890.95 MiB | 885.24 MiB | -5.71 MiB | 1070 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.05 GiB | 3.03 GiB | -21.21 MiB | 1685 -> 1673 |
| `system` | `main_a` | resized | 782.78 MiB | 782.84 MiB | +64.0 KiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 698.74 MiB | 698.73 MiB | -8.0 KiB | 2390 -> 2390 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -1.52 MiB | 6042 -> 6041 |
| `vendor_dlkm` | `main_a` | unchanged | 17.13 MiB | 17.13 MiB | 0 B | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `08` | `09` |
| `product` | `persist.sys.hyper_transition_v` | added | - | `2` |
| `product` | `ro.booking.channel.path` | removed | `/cust/etc/.booking.data.aid` | - |
| `system` | `persist.hyper.barfollow_anim` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2025-01-01` | `2025-02-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-01-01` | `2025-02-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Sun Jan 19 16:32:21 UTC 2025` | `Thu Mar 13 12:50:22 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1737304341` | `1741870222` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Sun Jan 19 16:32:21 UTC 2025` | `Thu Mar 13 12:50:22 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1737304341` | `1741870222` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Mon Jan 20 00:30:26 CST 2025` | `Thu Mar 13 20:52:41 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1737304226` | `1741870361` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `system` | `ro.build.date` | `Mon Jan 20 00:30:12 CST 2025` | `Thu Mar 13 20:52:28 CST 2025` |
| `system` | `ro.build.date.utc` | `1737304212` | `1741870348` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.5.0.VNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.103.0.VNEEUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-447350-7rflv-qd8x2-hbf0f` | `pangu-build-component-system-17030-v15bv-zz6vq-6hwnk` |
| `system` | `ro.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Mon Jan 20 00:30:12 CST 2025` | `Thu Mar 13 20:52:28 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1737304212` | `1741870348` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Sun Jan 19 16:32:21 UTC 2025` | `Thu Mar 13 12:50:22 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1737304341` | `1741870222` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Mon Jan 20 00:30:12 CST 2025` | `Thu Mar 13 20:52:28 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1737304212` | `1741870348` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Sun Jan 19 16:32:21 UTC 2025` | `Thu Mar 13 12:50:22 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1737304341` | `1741870222` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Sun Jan 19 16:32:21 UTC 2025` | `Thu Mar 13 12:50:22 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1737304341` | `1741870222` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.5.0.VNEEUXM` | `OS2.0.103.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.5.0.VNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.103.0.VNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23994 -> 23995 (+1), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+0 / -0 / ~58)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.btservices` | updated | `352090000` -> `352090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.8-gn` -> `14.17.0.10-gn` | -3 B |
| apk | `com.mi.globalminusscreen` | updated | `13.33.10` -> `13.33.11` | +145.1 KiB |
| apk | `com.miui.euicc` | updated | `3.0.8` -> `3.1.1` | +4.0 KiB |
| apk | `com.miui.yellowpage` | updated | `16.202409140` -> `16.202412050` | 0 B |
| apk | `com.xiaomi.joyose` | updated | `2.3.82` -> `2.3.92` | +16.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `36.0.1.2` -> `36.0.2.0` | -44.0 KiB |
| apk | `android.aosp.overlay.telephony` | updated | `15` -> `15` | 0 B |
| apk | `com.android.camera` | updated | `5.3.001100.0` -> `5.3.001170.0` | +13.2 KiB |
| apk | `com.android.nfc` | updated | `15` -> `15` | +53.8 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `24.09.06.106` -> `25.01.20.101` | +113 B |
| apk | `com.android.thememanager` | updated | `2.7.3.38-global` -> `2.7.3.39-global` | -31.26 MiB |
| apk | `com.android.updater` | updated | `8.8.4` -> `8.8.5` | +8.2 KiB |
| apk | `com.facebook.appmanager` | updated | `113.0.31` -> `115.0.13` | -24.1 KiB |
| apk | `com.facebook.services` | updated | `113.0.31` -> `115.0.13` | +36.0 KiB |
| apk | `com.facebook.system` | updated | `113.0.31` -> `115.0.13` | 0 B |
| apk | `com.google.android.apps.photos` | updated | `6.96.0.664905419` -> `7.11.0.705590205` | +7.07 MiB |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-240018` -> `V1-240037` | +120.4 KiB |
| apk | `com.milink.service` | updated | `16.1.1.1.2412251502` -> `16.1.3.0.2501081010` | +35.8 KiB |
| apk | `com.miui.accessibility` | updated | `V0.4.0.GL` -> `V0.4.6.GL` | +328.5 KiB |
| apk | `com.miui.aod` | updated | `DEV-2220.3.0.1-01031708` -> `DEV-2222.2.0.1-01102027` | +111.9 KiB |
| apk | `com.miui.bugreport` | updated | `16.0.1.2` -> `16.0.1.10` | +576.3 KiB |
| apk | `com.miui.cit` | updated | `0.8.9` -> `0.9.1` | +1.5 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.24.0` -> `1.12.1.6.25.0` | +64.9 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.15.2.0-global` -> `2.0.15.3.0-global` | +8 B |
| apk | `com.miui.home` | updated | `RELEASE-5.39.31.10615-01101650` -> `RELEASE-5.39.35.10727-03071547` | -16.0 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024123003(MediaViewer-Global-ROM)` -> `v2025013002(MediaViewer-Global-ROM)` | +5.1 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +1.7 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.3.4-ALPHA-01110908` -> `4.3.7-ALPHA-01221059` | +194.5 KiB |
| apk | `com.miui.notes` | updated | `1.1.4.8` -> `1.1.5.3` | +44.1 KiB |
| apk | `com.miui.notification` | updated | `1.1.6.70` -> `1.1.6.77` | +56.0 KiB |
| apk | `com.miui.qr` | updated | `2024_12_25_16_22` -> `2024_12_04_11_05` | -8.1 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.82-241112.1.1` -> `9.11.84-241217.1.1` | +32.2 KiB |
| apk | `com.miui.securitycenter` | updated | `10.4.1-241206.1.1` -> `10.6.0-250116.1.1` | +421.0 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.1-2-241231` -> `2.2.2-2-250114` | +36.8 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | -6 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.touchassistant` | updated | `15.2.0.4.0` -> `15.2.0.6.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-16.0.4.4` -> `G-16.0.4.6` | +4.0 KiB |
| apk | `com.xiaomi.discover` | updated | `24.09.04.810` -> `24.12.13.816` | -6.27 MiB |
| apk | `miui.systemui.plugin` | updated | `16.0.2.80.0` -> `16.0.2.89.0` | -2.9 KiB |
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
<summary>Native ELF binaries & shared libraries (+1 / -1 / 0 DT_NEEDED changed, 13 symbol ABI changed, 101 rebuilt)</summary>

- Added `odm/lib64/libminikin.xiaomi.so` (aarch64)
- Removed `vendor/lib64/libminikin.xiaomi.so` (aarch64)
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -exports (38): `_ZN16MiWatermarkUtils13getDinaHeightEi`, `_ZN16MiWatermarkUtils13getRossHeightEi`, `_ZN16MiWatermarkUtils14createSkBitmapEPhS0_jii`, `_ZN16MiWatermarkUtils16getLeicaLogoSizeEbi`, `_ZN20MiWatermarkAttribute18initStandardParamsERN8nlohmann16json_abi_v3_11_210basic_jsonINSt3__13mapENS3_6vectorENS3_12basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEblmdS9_NS1_14adl_serializerENS5_IhNS9_IhEEEEEENS3_10shared_ptrI10MiMetadataEENSH_I8SkBitmapEE`, `_ZN20MiWatermarkAttribute21updateWatermarkRegionEPN7mialgo213MiImageBufferEiiii`, `_ZN20MiWatermarkAttribute29updateStandardWatermarkRegionEPN7mialgo213MiImageBufferE`, `_ZN20MiWatermarkAttributeC1EiiNSt3__110shared_ptrI10MiMetadataEES3_NS1_I8SkBitmapEEb` (+30 more in diff JSON); +imports (11): `_ZN7mialgo211PluginUtils13getDinaHeightEi`, `_ZN7mialgo211PluginUtils13getFilmHeightEbi`, `_ZN7mialgo211PluginUtils13getRossHeightEi`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_out_of_rangeEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5eraseEmm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev` (+3 more in diff JSON); +exports (79): `_ZGVZN10SkiaDrawer11getInstanceEbE8instance`, `_ZN10SkiaDrawer10drawStringER8SkCanvasRNSt3__112basic_stringIDsNS2_11char_traitsIDsEENS2_9allocatorIDsEEEEiiiijfibbbbb`, `_ZN10SkiaDrawer11getFontDataEi`, `_ZN10SkiaDrawer12drawTriangleER8SkCanvasiiii`, `_ZN10SkiaDrawer13drawLeicaLogoER8SkCanvasPKcfiib`, `_ZN10SkiaDrawer13drawRectangleER8SkCanvasiiiiiii`, `_ZN10SkiaDrawer13getTimeBitmapENSt3__112basic_stringIDsNS0_11char_traitsIDsEENS0_9allocatorIDsEEEEi`, `_ZN10SkiaDrawer14drawBackgroundER8SkCanvas5sk_spI7SkImageEii` (+71 more in diff JSON); -imports (1): `property_get`
- Symbols changed `system_ext/bin/mtk_plpath_utils`: +imports (10): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__18ios_base4initEPv`, `_ZNSt3__19basic_iosIcNS_11char_traitsIcEEED2Ev`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+2 more in diff JSON)
- Symbols changed `system/system/lib/libbinder.so`: -exports (2): `_ZN7android6Parcel20closeFileDescriptorsEv`, `_ZN7android8BpBinder6createEi`; +exports (2): `_ZN7android6Parcel20closeFileDescriptorsEj`, `_ZN7android8BpBinder6createEiPNSt3__18functionIFvvEEE`
- Symbols changed `system/system/lib64/libbinder.so`: -exports (2): `_ZN7android6Parcel20closeFileDescriptorsEv`, `_ZN7android8BpBinder6createEi`; +exports (2): `_ZN7android6Parcel20closeFileDescriptorsEm`, `_ZN7android8BpBinder6createEiPNSt3__18functionIFvvEEE`
- Symbols changed `system/system/bin/dmctl`: +imports (2): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `memchr`
- Symbols changed `system_ext/lib64/libcameraopt.so`: +imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `strrchr`
- Symbols changed `system/system/bin/otapreopt_chroot`: +imports (1): `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`
- Symbols changed `vendor/lib64/libcom.xiaomi.pluginutils.so`: +exports (3): `_ZN7mialgo211PluginUtils13getDinaHeightEi`, `_ZN7mialgo211PluginUtils13getFilmHeightEbi`, `_ZN7mialgo211PluginUtils13getRossHeightEi`
- Symbols changed `odm/lib64/libmt_mitee.so`: -imports (1): `_ZN7android7String85setToERKS0_`
- Symbols changed `system/system/lib64/lib_cust_mount_helper.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libfs_mgr.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libfs_mgr_binder.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`
- Symbols changed `system/system/lib64/libsnapshot.so`: +exports (1): `_ZN7android2dm15RedactTableInfoERK14dm_target_specPNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 7 | 260 | 0 |
| `odm` | 100 | 4 | 42 | 1024 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 12 | 144 | 1529 | 93 |
| `system` | 0 | 0 | 570 | 3441 | 531 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 0 | 0 | 300 | 2090 | 262 |
| `vendor` | 0 | 1 | 76 | 5965 | 0 |
| `vendor_dlkm` | 0 | 0 | 6 | 244 | 0 |
