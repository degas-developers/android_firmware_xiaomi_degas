# Firmware Diff: `OS2.0.102.0.VNEMIXM` -> `OS2.0.103.0.VNEMIXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global (`global`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| Build Date | 2025-03-26 | 2025-04-28 |
| HyperOS | 2.1 | 2.1 |
| Android | 15.0 | 15.0 |
| Security Patch | 2025-02-01 | 2025-04-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 5 functional (39 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~104 |
| APEX modules added / removed / updated | +0 / -0 / ~27 |
| Partition filesystem entries | +59 / -44 / ~1358 (14343 unchanged, 1013 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~2 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 514 -> 514 (+0 / -0 / ~6 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 6 changed modules (binary updated, vermagic unchanged: `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/flashlight.ko`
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
-ro.bootimage.build.date=Wed Mar 26 09:28:06 UTC 2025
-ro.bootimage.build.date.utc=1742981286
-ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys
+ro.bootimage.build.date=Mon Apr 28 14:02:42 UTC 2025
+ro.bootimage.build.date.utc=1745848962
+ro.bootimage.build.fingerprint=Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.102.0.VNEMIXM
+ro.bootimage.build.version.incremental=OS2.0.103.0.VNEMIXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `c948558f0a2d` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `ec745245465a` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.38 MiB | -5.0 KiB | `e5727b8512cf` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `0afda36ba382` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `e34e305b1ce6` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `0f77e24df724` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `f0a244eca07f` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `8bdf1a24acf3` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `230d99f11bad` | - |
| `images/crclist.txt` | changed | 578 B | 581 B | +3 B | `4d95f23b8e0a` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `486202575262` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `64b2af452520` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `1aa863d744ea` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `a1fb2d13dede` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `dafa47c55216` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `29c4682666c8` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `73fccfcd6c08` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `35f49eef38f7` | `b2e4d4181_202503260932` -> `b2e4d4181_202504281408` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `509e950ee6dd` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `addd295e64e6` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `f35abb799e48` | - |
| `images/modem.img` | changed | 87.23 MiB | 87.24 MiB | +7.5 KiB | `0ee07849bd8c` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P64_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P65_2025` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `564006942a96` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `97c201675408` | - |
| `images/preloader_degas.bin` | changed | 732.0 KiB | 732.0 KiB | 0 B | `9149ea62a059` | `20250326-093258` -> `20250428-140825` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `8367026b535f` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `6665337d7b2d` | - |
| `images/sparsecrclist.txt` | changed | 875 B | 873 B | -2 B | `3dc7777d0200` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `66086633faa2` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `0c3cc264288d` | - |
| `images/super.img` | changed | 7.61 GiB | 7.63 GiB | +18.07 MiB | `c017b23b4c78` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `a83afe6b9b55` | - |
| `images/userdata.img` | changed | 1.86 GiB | 1.86 GiB | 0 B | `6da4ca18307d` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `4d27423d36a3` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `17c6dfebf78a` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `5bc4e7473add` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `b014e9d2869a` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `9974791d94de` | - |
| `misc.txt` | changed | 158 B | 158 B | 0 B | `2e18483bcff5` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x41177128
-init_boot_a 0xb54aead7
-mcupm_a 0xec93311d
-mcf_ota_a 0xd8e679a5
-gz_a 0x28a7190f
-spmfw_a 0xc166ae8b
-mvpu_algo_a 0x398e0937
-pi_img_a 0x7c35e409
-connsys_bt_a 0x9e4c83a8
-connsys_gnss_a 0xebc9912e
-vbmeta_vendor_a 0xbcf1686
-connsys_wifi_a 0x1948e05
-preloader2 0x8daa0e90
-dtbo_a 0x946fcbca
-gpueb_a 0x2ff7d438
-vbmeta_a 0xd9acb2f
-scp_a 0x572855c9
-boot_a 0x176ab612
-preloader1 0x8daa0e90
-lk_a 0xe1ebbda8
-ccu_a 0x3c1dac49
-vcp_a 0xf2ac8baa
-apusys_a 0x5d3e2497
-dpm_a 0xefb86f39
-sspm_a 0x9be37ae7
-tee_a 0xb5cf0e8c
-vbmeta_system_a 0xb4805488
-logo_a 0xf95bfa47
+vendor_boot_a 0xbdd7e5e9
+init_boot_a 0x3aff099d
+mcupm_a 0xe081cb9c
+mcf_ota_a 0x6951f919
+gz_a 0x7c8905cb
+spmfw_a 0x13cdbfaf
+mvpu_algo_a 0x5987501f
+pi_img_a 0x84d37ed0
+connsys_bt_a 0xc3ef3a19
+connsys_gnss_a 0x598916ca
+vbmeta_vendor_a 0x625cfee2
+connsys_wifi_a 0xf380f729
+preloader2 0x7a615841
+dtbo_a 0x43efe59b
+gpueb_a 0xa79adef3
+vbmeta_a 0xfb19720e
+scp_a 0x518f53e4
+boot_a 0x25fc7138
+preloader1 0x7a615841
+lk_a 0x97188c16
+ccu_a 0x1f17d204
+vcp_a 0xdd7e99bf
+apusys_a 0x3e5c83e2
+dpm_a 0x24b4a17f
+sspm_a 0x2aef41a7
+tee_a 0xd12b4ae1
+vbmeta_system_a 0xee7350e2
+logo_a 0xd26fbf6e
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 62 0x7eb6be3d 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0xaff411c1 0x4deaf50d 0x1a478dc1 0x744cb895 0xfd023f83 0x92ae7b0a 0x95741560 0x90ee5433 0xd422d88 0x2a0a4e4e 0x45d5756b 0x212f557b 0x94ed9783 0x10f117b4 0x720ab5f7 0x775bb3e 0xfe540b0c 0x67738188 0x2fa3018d 0x56566233 0x51f4f8fd 0x922fa045 0x91369b7 0xf2758506 0x27406ffa 0xf1913c80 0x2a2ba63c 0x64b85eef 0x740d4036 0x59582218 0x159350cf 0xb34c3109 0x54802405 0xd76973a3 0xdd90c08 0x2f459c5 0x709d0bb5 0x238d6729 0x68e703a1 0x2f653045 0x94d836c8 0x1067f15f 0x18986112 0xf814f9e1 0x5be696a3 0x83e92290 0xd17cff1e 0x610604f4 0x6487ac4d 0xe52c6d33 0xafc33e2a 0x54640ba6 0xade7a2b9 0x35a444e1 0xa77d215d 0xce6af806 0x8f411dcc
-userdata 15 0xd91fb43b 0x45063a79 0x61d68df 0xe02e4b74 0x88a7ede7 0x9e432885 0x4812fba5 0x6b7e6d52 0x47a6758d 0xbc3b1dac 0x7fd10bcb 0xde645c39 0x3890087 0xc5c9ee67 0xeb329ac
+super 62 0x786a7e66 0x5dfa17c1 0x9991ba9b 0xacdc310a 0xa8eac520 0x1e81d96f 0x52dcd783 0xb0cb5d8d 0xd01a4d8c 0x900ac47e 0xd78cf4f5 0xecb5758e 0xe194fd57 0xacaf83a8 0x8be8be76 0x24535d8 0xd5a6c64a 0x412a1ca3 0x957c64aa 0x2cd6e36c 0x83691e24 0x8737f8f7 0x86570af5 0xc64a30bf 0xc9829a85 0x62890418 0xe790b3ca 0xffba84c8 0x98a0c0d1 0x6225c6a1 0xa4f55513 0x6e9e1cca 0x15e03650 0x8e70c35 0xf64a2c76 0xac0968e8 0x67262dd 0x814ff1ff 0x6471f775 0x16e904f6 0x434b6e6a 0xd53dc490 0x388d7b2 0xea2e871 0xfc3a2b6b 0x2f114b35 0x9b706bdb 0x8b511ee6 0xf96cb5e6 0x1ca175b2 0x81f4974a 0x938915e0 0xfa745031 0xf5dd602 0xe9e35e9d 0x57e2395d 0xbfcd3cc4 0xfdb9edba 0xad26bcfd 0xa190b3f 0x9f1a89df 0x9daf78ea
+userdata 15 0xf7610ab0 0x45063a79 0x61d68df 0xe02e4b74 0x88a7ede7 0x9e432885 0x4812fba5 0x6b7e6d52 0x47a6758d 0xbc3b1dac 0x7fd10bcb 0xde645c39 0x3890087 0xc5c9ee67 0xeb329ac
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 823.43 MiB | 825.28 MiB | +1.85 MiB | 156 -> 158 |
| `odm` | `main_a` | unchanged | 885.24 MiB | 885.24 MiB | 0 B | 1166 -> 1166 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.91 GiB | 2.92 GiB | +12.55 MiB | 1668 -> 1668 |
| `system` | `main_a` | resized | 782.84 MiB | 785.55 MiB | +2.71 MiB | 4011 -> 4011 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 692.87 MiB | 693.85 MiB | +1004.0 KiB | 2377 -> 2390 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +4.0 KiB | 6041 -> 6041 |
| `vendor_dlkm` | `main_a` | resized | 17.13 MiB | 17.14 MiB | +12.0 KiB | 250 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `08` | `09` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202411` | `15_202501` |
| `system` | `ro.build.version.security_patch` | changed | `2025-02-01` | `2025-04-01` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-02-01` | `2025-04-01` |

<details>
<summary>Build-metadata property updates (39 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Mar 26 09:28:06 UTC 2025` | `Mon Apr 28 14:02:42 UTC 2025` |
| `odm` | `ro.odm.build.date.utc` | `1742981286` | `1745848962` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Mar 26 09:28:06 UTC 2025` | `Mon Apr 28 14:02:42 UTC 2025` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1742981286` | `1745848962` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `product` | `ro.product.build.date` | `Wed Mar 26 17:31:42 CST 2025` | `Mon Apr 28 22:03:00 CST 2025` |
| `product` | `ro.product.build.date.utc` | `1742981502` | `1745848980` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `system` | `ro.build.date` | `Wed Mar 26 17:31:27 CST 2025` | `Mon Apr 28 22:02:45 CST 2025` |
| `system` | `ro.build.date.utc` | `1742981487` | `1745848965` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.102.0.VNEMIXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.103.0.VNEMIXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-451502-gs53d-2hdzs-3scps` | `pangu-build-component-system-466430-2wcwb-v9mws-0mnhd` |
| `system` | `ro.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `system` | `ro.system.build.date` | `Wed Mar 26 17:31:27 CST 2025` | `Mon Apr 28 22:02:45 CST 2025` |
| `system` | `ro.system.build.date.utc` | `1742981487` | `1745848965` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Mar 26 09:28:06 UTC 2025` | `Mon Apr 28 14:02:42 UTC 2025` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1742981286` | `1745848962` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Mar 26 17:31:27 CST 2025` | `Mon Apr 28 22:02:45 CST 2025` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1742981487` | `1745848965` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Mar 26 09:28:06 UTC 2025` | `Mon Apr 28 14:02:42 UTC 2025` |
| `vendor` | `ro.vendor.build.date.utc` | `1742981286` | `1745848962` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Mar 26 09:28:06 UTC 2025` | `Mon Apr 28 14:02:42 UTC 2025` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1742981286` | `1745848962` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.102.0.VNEMIXM` | `OS2.0.103.0.VNEMIXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.102.0.VNEMIXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.103.0.VNEMIXM:user/release-keys` |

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
<summary>APK & APEX changes (+1 / -0 / ~131)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miui.thirdappassistant` | added | `5.5-global` | +6.72 MiB |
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
| apk | `com.android.incallui` | updated | `4.0.1.131` -> `4.0.1.137` | 0 B |
| apk | `com.android.soundrecorder` | updated | `6.1.43` -> `6.2.9` | +213.7 KiB |
| apk | `com.mi.global.shop` | updated | `4.15.2` -> `4.18.1` | -3.68 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.14` -> `13.33.17` | -2.12 MiB |
| apk | `com.miui.yellowpage` | updated | `16.202503170` -> `16.202504090` | +121.3 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.6.0` -> `16.7.0` | +20.1 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.92` -> `2.4.20` | +3.31 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `15` | 0 B |
| apk | `com.android.chrome` | updated | `130.0.6723.86` -> `131.0.6778.260` | +368.2 KiB |
| apk | `com.android.imsserviceentitlement` | updated | `15` -> `15` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `15` | 0 B |
| apk | `com.android.overlay.gmssettingprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.104` -> `25.01.20.107` | +48.0 KiB |
| apk | `com.android.server.telecom.overlay.miui` | updated | `15` -> `15` | +4.0 KiB |
| apk | `com.android.thememanager` | updated | `2.7.3.54-global` -> `2.7.4.7-global` | -1.70 MiB |
| apk | `com.android.updater` | updated | `8.8.8` -> `8.9.0` | -119.0 KiB |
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
| apk | `com.mi.globallayout` | updated | `3.1.0.35` -> `3.1.0.43` | +12.2 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.21.0` -> `1.0.22.0` | +12.0 KiB |
| apk | `com.miui.accessibility` | updated | `V0.4.6.GL` -> `V0.5.3.GL` | +56.9 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2226.0.0.0-03141620` -> `RELEASE-2232.0.0.0-04242032` | +757.7 KiB |
| apk | `com.miui.calculator` | updated | `15.2.13` -> `15.3.5` | +53.5 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.4.59` -> `1.12.0.5.05` | +140.4 KiB |
| apk | `com.miui.compass` | updated | `16.0.6.0` -> `16.1.2.0` | -725.7 KiB |
| apk | `com.miui.home` | updated | `RELEASE-5.39.35.10824-03172144` -> `RELEASE-5.39.35.11056-04271610` | +232.3 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.9.0.6-global` -> `1.10.0.5-global` | -11.35 MiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.1.15` -> `1.12.0.1.20` | 0 B |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +123.8 KiB |
| apk | `com.miui.miwallpaper` | updated | `4.4.4-ALPHA-03171014` -> `4.5.1-ALPHA-04221958` | +326.8 KiB |
| apk | `com.miui.player` | updated | `9.05.1.072611i` -> `9.15.03.033110i` | +8.67 MiB |
| apk | `com.miui.qr` | updated | `2024_12_25_16_22` -> `2025_03_12_17_10` | +72.0 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.91-250312.1.1` -> `9.11.93-250418.1.1` | +84.4 KiB |
| apk | `com.miui.securitycenter` | updated | `10.7.0-250314.1.1` -> `10.7.9-250422.1.1` | +831.2 KiB |
| apk | `com.miui.securitycore` | updated | `2.2.5-2-250225` -> `2.2.9-2-250408` | +414.8 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.2.2.0.0` -> `15.2.6.0.0` | +4.2 KiB |
| apk | `com.miui.weather2` | updated | `G-16.0.5.0` -> `G-16.0.5.5` | +64.1 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.1.1` -> `5.4.1.60` | +3.13 MiB |
| apk | `com.xiaomi.aicr` | updated | `2.3.1-2025010621` -> `2.3.2-2025040814` | -4.01 MiB |
| apk | `com.xiaomi.misettings` | updated | `14.234.37.1480-phone` -> `14.235.447.8176-phone` | +48.8 KiB |
| apk | `miui.systemui.plugin` | updated | `16.0.3.44.0` -> `16.0.3.84.1` | +165.7 KiB |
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
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |
| apk | `com.miuix.editor` | updated | `15` -> `15` | 0 B |
| apk | `com.xiaomi.bluetooth` | updated | `15` -> `15` | +4.0 KiB |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 1 DT_NEEDED changed, 10 symbol ABI changed, 104 rebuilt)</summary>

- Dependencies changed `system_ext/lib64/libcameraopt_jni.so`: +libcutils.so,libmeminfo.so
- Symbols changed `system_ext/lib64/libcameraopt_jni.so`: +imports (31): `_ZN7android4base10LogMessage6streamEv`, `_ZN7android4base10LogMessageC1EPKcjNS0_11LogSeverityES3_i`, `_ZN7android4base10LogMessageD1Ev`, `_ZN7android4base12StringPrintfEPKcz`, `_ZN7android4base17WriteStringToFileERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_b`, `_ZN7android4base9ShouldLogENS0_11LogSeverityEPKc`, `_ZN7android7meminfo11ProcMemInfo10ForEachVmaERKNSt3__18functionIFbRNS0_3VmaEEEEb`, `_ZN7android7meminfo11ProcMemInfoC1Eibmm` (+23 more in diff JSON); +exports (4): `_Z12consumeBytesR8VmaBatchm`, `_Z20madviseVmasFromBatchRN7android4base14unique_fd_implINS0_13DefaultCloserEEER8VmaBatchiPm`, `_Z42register_camopt_booster_CachedAppOptimizerP7_JNIEnv`, `_ZTVNSt3__110__function6__funcIPFiRKN7android7meminfo3VmaEENS_9allocatorIS8_EES7_EE`
- Symbols changed `vendor/lib64/APUWareApusysAidlServer.so`: -exports (4): `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys15handleAidlDeathEi`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipient10BinderDiedEi`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipient11serviceDiedEPv`, `_ZTVN4aidl6vendor8mediatek8hardware7apuware6apusys30ApusysAidlClientDeathRecipientE`; +imports (2): `AIBinder_getCallingUid`, `_ZNSt3__112__next_primeEm`; +exports (8): `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys18isRegisteredLockedEPK8AIBinder`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys18onClientBinderDiedEPv`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys23handleClientBinderDeathEPK8AIBinder`, `_ZN4aidl6vendor8mediatek8hardware7apuware6apusys14lookupCallbackERKNSt3__16vectorINS4_12CallbackInfoENS5_9allocatorIS7_EEEEPK8AIBinder`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE25__emplace_unique_key_argsIS4_JRKNS_21piecewise_construct_tENS_5tupleIJRKS4_EEENSX_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISH_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE6removeENS_21__hash_const_iteratorIPNS_11__hash_nodeISH_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIPK8AIBinderNS_10unique_ptrIN4aidl6vendor8mediatek8hardware7apuware6apusys12NeuronApusys25OnClientBinderDiedContextENS_14default_deleteISD_EEEEEENS_22__unordered_map_hasherIS4_SH_NS_4hashIS4_EELb1EEENS_21__unordered_map_equalIS4_SH_NS_8equal_toIS4_EELb1EEENS_9allocatorISH_EEE8__rehashEm`, `_ZNSt3__16vectorIN4aidl6vendor8mediatek8hardware7apuware6apusys12CallbackInfoENS_9allocatorIS7_EEE24__emplace_back_slow_pathIJRN3ndk10SpAIBinderERiEEEvDpOT_`; -imports (10): `AIBinder_unlinkToDeath`, `_ZN7android14sp_report_raceEv`, `_ZN7android7RefBase10onFirstRefEv`, `_ZN7android7RefBase13onLastWeakRefEPKv`, `_ZN7android7RefBase15onLastStrongRefEPKv`, `_ZN7android7RefBase20onIncStrongAttemptedEjPKv`, `_ZN7android7RefBaseC2Ev`, `_ZN7android7RefBaseD2Ev` (+2 more in diff JSON)
- Symbols changed `system_ext/lib/libaudioflingerimpl.so`: -exports (2): `_ZN7android16AudioFlingerImpl20downmixInputToStereoE20audio_channel_mask_tPKvRNS_19AudioBufferProvider6BufferE14audio_format_tj`, `_ZTVN7android11audio_utils8channels10ChannelMixIL20audio_channel_mask_t3EEE`; -imports (22): `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb1EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb0EEEbPKfPfj`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb1EEEbPKfPfj` (+14 more in diff JSON)
- Symbols changed `system_ext/lib64/libaudioflingerimpl.so`: -exports (2): `_ZN7android16AudioFlingerImpl20downmixInputToStereoE20audio_channel_mask_tPKvRNS_19AudioBufferProvider6BufferE14audio_format_tm`, `_ZTVN7android11audio_utils8channels10ChannelMixIL20audio_channel_mask_t3EEE`; -imports (22): `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t16777215ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t184383ELS3_3ELb1EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t185919ELS3_3ELb1EEEbPKfPfm` (+14 more in diff JSON)
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (2): `_ZN7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`, `_ZThn32_N7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`; +exports (4): `_ZN7android14SurfaceFlinger15checkLayerLeaksEv`, `_ZN7android14SurfaceFlinger21onCommitNotCompositedEv`, `_ZNK7android14surfaceflinger8frontend18TransactionHandler26getPendingTransactionCountEv`, `_ZThn32_N7android14SurfaceFlinger21onCommitNotCompositedEv`
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (2): `_ZN7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`, `_ZThn64_N7android14SurfaceFlinger21onCommitNotCompositedENS_17PhysicalDisplayIdE`; +exports (4): `_ZN7android14SurfaceFlinger15checkLayerLeaksEv`, `_ZN7android14SurfaceFlinger21onCommitNotCompositedEv`, `_ZNK7android14surfaceflinger8frontend18TransactionHandler26getPendingTransactionCountEv`, `_ZThn64_N7android14SurfaceFlinger21onCommitNotCompositedEv`
- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `system/system/bin/servicemanager`: +imports (1): `_ZN7android7BBinder16setRequestingSidEb`
- Symbols changed `vendor/lib64/mt6897/libcam.halsensor.so`: +imports (1): `property_get_int32`
- Symbols changed `vendor/lib64/mt6897/libcam.hal3a.v3.strobe.so`: +exports (8): `_ZN12StrobeDrvLed14getHwFlashInfoEPi`, `_ZN12StrobeDrvLed15setcust_currentEi`, `_ZN13StrobeDrvV4l214getHwFlashInfoEPi`, `_ZN13StrobeDrvV4l215setcust_currentEi`, `_ZN19StrobeDrvFlashlight14getHwFlashInfoEPi`, `_ZN19StrobeDrvFlashlight15setcust_currentEi`, `_ZN9StrobeHal18cust_remap_currentEi`, `_ZN9StrobeHal21NeedDisableTorchCheckEi`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 2 | 0 | 10 | 146 | 0 |
| `odm` | 0 | 0 | 39 | 1127 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 38 | 38 | 177 | 1453 | 85 |
| `system` | 6 | 6 | 744 | 3261 | 657 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 13 | 0 | 309 | 2068 | 271 |
| `vendor` | 0 | 0 | 70 | 5971 | 0 |
| `vendor_dlkm` | 0 | 0 | 7 | 243 | 0 |
