# Firmware Diff: `OS1.0.2.0.UNERUXM` -> `OS1.0.3.0.UNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.2.0.UNERUXM` | `OS1.0.3.0.UNERUXM` |
| Build Date | 2024-08-14 | 2024-09-20 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-08-01 | 2024-09-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 33 functional (43 build-metadata props) |
| VINTF HAL changes | 36 |
| APKs added / removed / updated | +4 / -1 / ~128 |
| APEX modules added / removed / updated | +0 / -0 / ~29 |
| Partition filesystem entries | +45 / -11 / ~957 (12875 unchanged, 558 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~12 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~3 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~18 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 18 changed modules (binary updated, vermagic unchanged: `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/arm_dsu_pmu.ko`
- Changed: `vendor_boot/lib/modules/bq28z610.ko`
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- Changed: `vendor_boot/lib/modules/mtk_charger_framework.ko`
- Changed: `vendor_boot/lib/modules/pd_cp_manager.ko`
- Changed: `vendor_boot/lib/modules/reboot-mode.ko`
- Changed: `vendor_boot/lib/modules/ufs-mediatek-mod.ko`
- Changed: `vendor_boot/lib/modules/zram.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/cfg80211.ko`
- Changed: `vendor_dlkm/lib/modules/imgsensor.ko`
- Changed: `vendor_dlkm/lib/modules/mac80211.ko`
- Changed: `vendor_dlkm/lib/modules/mali_kbase_mt6897_r44.ko`
- Changed: `vendor_dlkm/lib/modules/metis.ko`
- Changed: `vendor_dlkm/lib/modules/reboot-mode.ko`
- Changed: `vendor_dlkm/lib/modules/thermal-generic-adc.ko`
- Changed: `vendor_dlkm/lib/modules/unionpower.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

</details>

<details>
<summary>Ramdisk config diffs (3 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Wed Aug 14 11:44:17 UTC 2024
-ro.bootimage.build.date.utc=1723635857
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys
+ro.bootimage.build.date=Fri Sep 20 11:00:35 UTC 2024
+ro.bootimage.build.date.utc=1726830035
+ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.2.0.UNERUXM
+ro.bootimage.build.version.incremental=V816.0.3.0.UNERUXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_property_contexts
+++ b/vendor_ramdisk00_type1:vendor_property_contexts
@@ -1374,4 +1374,5 @@
 # mtk mpbe property
 vendor.mi.mpbe.stop           	   u:object_r:vendor_mpbe_prop:s0
+vendor.mi.mpbe.perf.mode           u:object_r:vendor_mpbe_prop:s0
 vendor.mi.mpbe.enable           	   u:object_r:vendor_mpbe_prop:s0
 vendor.mi.mpbe.ioturbo.enable           u:object_r:vendor_mpbe_prop:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_property_contexts
+++ b/vendor_ramdisk01_recovery:vendor_property_contexts
@@ -1369,4 +1369,5 @@
 # mtk mpbe property
 vendor.mi.mpbe.stop           	   u:object_r:vendor_mpbe_prop:s0
+vendor.mi.mpbe.perf.mode           u:object_r:vendor_mpbe_prop:s0
 vendor.mi.mpbe.enable           	   u:object_r:vendor_mpbe_prop:s0
 vendor.mi.mpbe.ioturbo.enable           u:object_r:vendor_mpbe_prop:s0
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `99406bb3828c` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `7b1425bd1149` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `22ffe1fa0515` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `efe7747c8484` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `1d5fcb4af6a8` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `c994a1540c3f` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `2069ee6b93d2` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `c4d0f6f6addd` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `e7fba80d0113` | - |
| `images/crclist.txt` | changed | 581 B | 580 B | -1 B | `eb7d0f88c0ba` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `37d474661ec8` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `bc7af2c237e4` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `792121d23dd9` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `db8fa3ca482f` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | -16 B | `ca5895d4ee37` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `729653b1b72f` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `dc9cf45fbdca` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `befec01e642b` | `5db7e5853_202408141149` -> `b2c0c7d76_202409201105` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `afa94c90e9de` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `53f0eac77c66` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `2d79a5bfdeb1` | - |
| `images/modem.img` | changed | 87.26 MiB | 87.27 MiB | +16.1 KiB | `d894c19533ce` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P12`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P12_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P23_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `3e811a19eb79` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `4aedf8b0b57b` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `c9c302024260` | `20240814-114929` -> `20240920-110530` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -2 B | `a0a2a5ac9f80` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `eabdd0e930fc` | - |
| `images/sparsecrclist.txt` | changed | 794 B | 789 B | -5 B | `90f82f02e99d` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `d346095cc3c3` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | +32 B | `d52d8b67388d` | - |
| `images/super.img` | changed | 6.88 GiB | 7.01 GiB | +133.39 MiB | `27872a5f593d` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `26bbb389d3d3` | - |
| `images/userdata.img` | changed | 1.51 GiB | 1.43 GiB | -82.24 MiB | `5689eae6e42a` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `5e4e437f2b84` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `b9339103df84` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `fb770cc811dd` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `d1f39c80e71e` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `91f3dfef5f0a` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `18ac7a6f2a45` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x60cc268c
-init_boot_a 0xef9b860d
-mcupm_a 0x70b05b59
-mcf_ota_a 0xa29796af
-gz_a 0x2eaad16a
-spmfw_a 0x2e92f2be
-mvpu_algo_a 0x8c65f1aa
-pi_img_a 0x7b6b4666
-connsys_bt_a 0xf1dc5333
-connsys_gnss_a 0x409a39d6
-vbmeta_vendor_a 0x1fda9f2c
-connsys_wifi_a 0xf8ec7770
-preloader2 0xd5799f33
-dtbo_a 0x2a48a0ea
-gpueb_a 0x556a7ad1
-vbmeta_a 0xb5d77328
-scp_a 0x7ab42a65
-boot_a 0xdb69b073
-preloader1 0xd5799f33
-lk_a 0xf296eb7e
-ccu_a 0x7ce5ca3d
-vcp_a 0xcfe8afb6
-apusys_a 0xcc7616dc
-dpm_a 0xc0997ab9
-sspm_a 0x22991ca8
-tee_a 0xb660c510
-vbmeta_system_a 0x249e5fcf
-logo_a 0x3225f8b7
+vendor_boot_a 0xdcf4761
+init_boot_a 0xfb0fd9c8
+mcupm_a 0x4ecedc16
+mcf_ota_a 0xc6f89811
+gz_a 0xc723e737
+spmfw_a 0x38b6f005
+mvpu_algo_a 0x5ffcb7b9
+pi_img_a 0xe8447dac
+connsys_bt_a 0x94463922
+connsys_gnss_a 0x5d727a46
+vbmeta_vendor_a 0x735a20c8
+connsys_wifi_a 0xc7f65a80
+preloader2 0xbebf248e
+dtbo_a 0x80c012ef
+gpueb_a 0x3a3f26f8
+vbmeta_a 0x61688bed
+scp_a 0xf6ed9c6d
+boot_a 0xfc41c606
+preloader1 0xbebf248e
+lk_a 0x58fcff61
+ccu_a 0xdd811a45
+vcp_a 0xf38660fb
+apusys_a 0x29a6889d
+dpm_a 0x22466949
+sspm_a 0xaed5ee78
+tee_a 0xf073cfce
+vbmeta_system_a 0x1b94a16e
+logo_a 0x3a36676a
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 56 0x6c40898e 0x839bafd 0xfa59f8d9 0x5a1ff3f2 0x5754c657 0x3df57dc8 0xa9ca705b 0xf5205e0c 0x42b34c00 0x58336562 0xb4af5f92 0x8034a136 0x23bc4943 0x81e1098b 0x82661411 0x62b84d56 0x95917723 0x42b7ea78 0x1c4d1ff9 0xc0812dc5 0x8a6066e4 0xee688fdb 0xd9206d97 0x97126164 0x28850d0f 0x598cda10 0x73310175 0x57245b1f 0xbdd84794 0xc8e86017 0xe4ba1737 0xccb5efeb 0x91486b54 0x36f101a1 0x1a7de1e2 0x178d6d84 0xb224654c 0x3a992b64 0xd865375f 0xc7b4d307 0xbfc78d52 0x4d7a61ca 0xc35d997d 0x2366ba7b 0xd117c846 0x4043b1bb 0xa2c50d51 0x15450ebb 0x25b16759 0x74939773 0x26de62f7 0x2b9154bb 0x5214debf 0xd9783125 0xc13f8454 0xc474c94f
-userdata 13 0xdbbfe871 0x4ee1588e 0x6e38abd6 0xf368d8f1 0xf10fc96a 0x356bc973 0xfc60e279 0x119a8797 0xb2f1039e 0x5eba5e22 0x508ca94f 0xe46e80bb 0x691e0b1e
+super 57 0xd294362f 0x9ef6c783 0x3986481b 0xf0837094 0x1fc3ba5f 0x68e756d9 0x1f20d92 0x72a77725 0xbde3e7dd 0xaf3d58b1 0xf457e8a1 0x95fe9dcf 0xc23f0029 0xa531f737 0x293dc858 0xbd54342 0x37bd6849 0x75c10c2c 0xa9857659 0x808a1433 0x72a93e7e 0xa19cee 0x4b0fa1ea 0x81ce5fce 0x6e3167fe 0xab057afe 0xb176e94c 0xa450ec7 0x752cedf6 0xb0b9e090 0x3fe083d8 0xc5cbdfcb 0xa589ea90 0xeb4d0658 0xb46c0b2 0xd948723e 0xabcd7bfa 0x4301d957 0xd1837d8d 0x35ce3543 0xed4cde76 0xdb649190 0x3820397c 0x60c583b3 0x159f14c9 0x879ddcd8 0xd8c7bb58 0x8e31194f 0xa73d0e03 0xd3c97953 0xca725b25 0x3b728c93 0x55b8474f 0x9e457daf 0x6f118f6b 0x5765c56d 0x9bbcd3e1
+userdata 12 0x7bc76b66 0x3b8c50ee 0x25990be4 0x8426f6c4 0xb4c26675 0x5449d26f 0xa3f312de 0x45780151 0xd219226b 0x61a830d0 0x438c13a5 0x225ad354
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 558.53 MiB | 558.61 MiB | +88.0 KiB | 103 -> 104 |
| `odm` | `main_a` | resized | 888.25 MiB | 890.48 MiB | +2.23 MiB | 1052 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.71 GiB | 2.84 GiB | +130.65 MiB | 1639 -> 1662 |
| `system` | `main_a` | resized | 664.15 MiB | 664.60 MiB | +460.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 520.69 MiB | 520.95 MiB | +272.0 KiB | 1647 -> 1651 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +32.0 KiB | 6019 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 17.00 MiB | 17.11 MiB | +112.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.2.0.UNERUXM` | `OS1.0.3.0.UNERUXM` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `01` | `02` |
| `product` | `ro.com.google.gmsversion` | changed | `14_202405` | `14_202406` |
| `product` | `ro.ms.ltw.enable` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-08-01` | `2024-09-01` |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.device_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.model_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.name_for_attestation` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.cert` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.device` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.model` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.odm.name` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.1.prop`) | `ro.product.vendor.name` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.device_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.model_for_attestation` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.name_for_attestation` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.cert` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.device` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.model` | removed | `XIG07` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.odm.name` | removed | `XIG07_jp_kdi` | - |
| `odm` (`etc/degas_3.19.2.prop`) | `ro.product.vendor.name` | removed | `XIG07` | - |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.brand_for_attestation` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.device_for_attestation` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.manufacturer_for_attestation` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.model_for_attestation` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.name_for_attestation` | added | - | `XIG07_jp_kdi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.brand` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.cert` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.device` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.manufacturer` | added | - | `Xiaomi` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | added | - | `degas` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.model` | added | - | `XIG07` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.name` | added | - | `XIG07_jp_kdi` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Wed Aug 14 11:44:17 UTC 2024` | `Fri Sep 20 11:00:35 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1723635857` | `1726830035` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Aug 14 11:44:17 UTC 2024` | `Fri Sep 20 11:00:35 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1723635857` | `1726830035` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `product` | `ro.product.build.date` | `Wed Aug 14 11:47:11 UTC 2024` | `Fri Sep 20 11:01:10 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1723636031` | `1726830070` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_ru/missi:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `system` | `ro.build.date` | `Wed Aug 14 11:47:08 UTC 2024` | `Fri Sep 20 11:01:09 UTC 2024` |
| `system` | `ro.build.date.utc` | `1723636028` | `1726830069` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.2.0.UNERUXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.3.0.UNERUXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-143910-p4xl0-7fwn4-f7wmz` | `pangu-build-component-system-219129-gw5vx-n2xbx-sqg9n` |
| `system` | `ro.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `system` | `ro.system.build.date` | `Wed Aug 14 11:47:08 UTC 2024` | `Fri Sep 20 11:01:09 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1723636028` | `1726830069` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Aug 14 11:44:17 UTC 2024` | `Fri Sep 20 11:00:35 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1723635857` | `1726830035` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Aug 14 11:47:08 UTC 2024` | `Fri Sep 20 11:01:09 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1723636028` | `1726830069` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Aug 14 11:44:17 UTC 2024` | `Fri Sep 20 11:00:35 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1723635857` | `1726830035` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Aug 14 11:44:17 UTC 2024` | `Fri Sep 20 11:00:35 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1723635857` | `1726830035` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | - | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | - | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Wed Aug 14 11:47:08 UTC 2024` | `Fri Sep 20 11:01:09 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1723636028` | `1726830069` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.2.0.UNERUXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.3.0.UNERUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.2.0.UNERUXM` | `V816.0.3.0.UNERUXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.messaging` (format=aidl;transport=;versions=;fqnames=IMtkRadioExMessaging/slot1,IMtkRadioExMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.modem` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExModem/slot1,IMtkRadioExModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.network` (format=aidl;transport=;versions=;fqnames=IMtkRadioExNetwork/slot1,IMtkRadioExNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.rcs` (format=aidl;transport=;versions=;fqnames=IMtkRadioExRcs/slot1,IMtkRadioExRcs/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.sim` (format=aidl;transport=;versions=;fqnames=IMtkRadioExSim/slot1,IMtkRadioExSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_jpkd.xml:vendor.mediatek.hardware.mtkradioex.voice` (format=aidl;transport=;versions=;fqnames=IMtkRadioExVoice/slot1,IMtkRadioExVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_degas_lmcr.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- ... and 6 more added HALs in diff JSON
- System features: +5 / -0 (+`android.software.contextualsearch`, +`com.google.android.feature.AER_OPTIMIZED`, +`com.google.android.feature.AICORE_MT`, +`com.google.android.feature.AICORE_MT_MT6897`, +`com.google.android.feature.CONTEXTUAL_SEARCH`)
- Init `.rc` & `fstab`: +1 / -0 / ~1 files
- SELinux policy: types +4/-0, attributes +1/-0, allow rules 23307 -> 23338 (+31), contexts +4/-0

<details>
<summary>Init `.rc` & `fstab` details (+1 / -0 / ~1)</summary>

- Added: `system_ext/etc/init/virtual_keyboard.rc`

**`vendor/etc/init/mpbe-service.rc`**

```diff
--- a/vendor/etc/init/mpbe-service.rc
+++ b/vendor/etc/init/mpbe-service.rc
@@ -5,4 +5,5 @@
     setprop vendor.mi.mpbe.stop 0
     setprop vendor.mi.mpbe.enable 1
+    setprop vendor.mi.mpbe.perf.mode 0
     setprop vendor.mi.mpbe.ioturbo.enable 0
     setprop vendor.mi.mpbe.ioboost.enable 1
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+4 / -1 / ~157)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.android.overlay.circletosearch` | added | `1.0` | +8.3 KiB |
| apk | `com.microsoft.appmanager` | added | `1.24044.55.0` | +85.32 MiB |
| apk | `com.microsoft.deviceintegrationservice` | added | `2.24044.7.22.0` | +2.79 MiB |
| apk | `com.microsoftsdk.crossdeviceservicebroker` | added | `14` | +12.4 KiB |
| apk | `com.android.provision.device_feature.overlay` | removed | `14` | -58.9 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.rkpd` | updated | `1` -> `1` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apex | `com.android.vndk.v34` | updated | `1` -> `1` | 0 B |
| apex | `com.google.android.adbd` | updated | `341520010` -> `341520010` | 0 B |
| apex | `com.google.android.adservices` | updated | `341720000` -> `341913040` | +104.0 KiB |
| apex | `com.google.android.appsearch` | updated | `341510000` -> `341810000` | +36.0 KiB |
| apex | `com.google.android.art` | updated | `341711000` -> `341913000` | 0 B |
| apex | `com.google.android.cellbroadcast` | updated | `341710000` -> `341810000` | +56.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.conscrypt` | updated | `341614000` -> `341911000` | 0 B |
| apex | `com.google.android.devicelock` | updated | `342010000` -> `342112000` | +120.0 KiB |
| apex | `com.google.android.extservices` | updated | `341716003` -> `341911003` | 0 B |
| apex | `com.google.android.healthfitness` | updated | `341717050` -> `341811030` | +336.0 KiB |
| apex | `com.google.android.ipsec` | updated | `341611000` -> `341611000` | 0 B |
| apex | `com.google.android.media` | updated | `341711000` -> `341917000` | 0 B |
| apex | `com.google.android.media.swcodec` | updated | `341711000` -> `341711000` | 0 B |
| apex | `com.google.android.mediaprovider` | updated | `341713020` -> `341914020` | +32.0 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.ondevicepersonalization` | updated | `341717000` -> `341812000` | +16.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `341710000` -> `341812000` | 0 B |
| apex | `com.google.android.permission` | updated | `341711000` -> `341810000` | +28.0 KiB |
| apex | `com.google.android.resolv` | updated | `341510000` -> `341810000` | 0 B |
| apex | `com.google.android.scheduling` | updated | `341510000` -> `341510000` | 0 B |
| apex | `com.google.android.sdkext` | updated | `341710000` -> `341710000` | 0 B |
| apex | `com.google.android.tethering` | updated | `341712060` -> `341810050` | +128.0 KiB |
| apex | `com.google.android.tzdata5` | updated | `341510070` -> `341510070` | 0 B |
| apex | `com.google.android.wifi` | updated | `341711020` -> `341810030` | +8.0 KiB |
| apex | `com.google.mainline.primary.libs` | updated | `341738000` -> `341919000` | +52.0 KiB |
| apk | `com.android.contacts` | updated | `15.0.0.9` -> `15.6.0.6` | +73.4 KiB |
| apk | `com.android.incallui` | updated | `3.3.53` -> `3.3.55` | +35.9 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.629465116` -> `1.0.release.650247599` | -1.64 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.10.1.3-gn` -> `14.10.1.4-gn` | +24.1 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.23.2.3` -> `13.24.6` | +884.1 KiB |
| apk | `com.miui.euicc` | updated | `2.1.3` -> `2.1.7` | +276.1 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.240416` -> `2.0.240718` | 0 B |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.5` -> `3.6.7.6` | +4.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.38` -> `2.3.47` | +28.3 KiB |
| apk | `com.android.camera` | updated | `5.2.002360.1` -> `5.2.002570.0` | -12.2 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.threebutton` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.nfc` | updated | `14` -> `14` | -240 B |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `24.01.18.109` -> `24.01.18.110` | +20.0 KiB |
| apk | `com.android.thememanager` | updated | `2.3.6.15-global` -> `2.3.7.16-global` | +186.3 KiB |
| apk | `com.android.updater` | updated | `8.5.5` -> `8.5.9` | -28.1 KiB |
| apk | `com.android.vending` | updated | `40.7.29-31 [0] [PR] 628532116` -> `41.1.19-31 [0] [PR] 636190750` | +808.9 KiB |
| apk | `com.bsp.catchlog` | updated | `1.1.1-SNAPSHOT` -> `1.1.3-SNAPSHOT` | -8.0 KiB |
| apk | `com.facebook.appmanager` | updated | `101.0.23` -> `108.0.21` | +109.3 KiB |
| apk | `com.facebook.services` | updated | `101.1.0` -> `108.0.21` | +268.0 KiB |
| apk | `com.facebook.system` | updated | `101.0.23` -> `108.0.21` | -52.0 KiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.21.29.28.arm64` -> `15.26.37.28.arm64` | +66.35 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.07 MiB |
| apk | `com.google.android.partnersetup` | updated | `100.448391512` -> `100.625721766` | +701.2 KiB |
| apk | `com.google.mainline.adservices` | updated | `2024-05-01 T+` -> `2024-07-01T+` | -1.09 MiB |
| apk | `com.google.mainline.telemetry` | updated | `2024-05-01 S+` -> `2024-07-01S+` | -1.09 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.09` -> `3.1.0.15` | +12.4 KiB |
| apk | `com.milink.service` | updated | `15.0.2.2.e49bad3.3008745` -> `15.1.5.4.61bb79b.3058513` | +7.27 MiB |
| apk | `com.miui.accessibility` | updated | `V0.0.3.00.GL` -> `V0.3.1.00.GL` | +108.2 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2128.3.0.0-07041821` -> `RELEASE-2130.0.0.0-08121540` | +2.52 MiB |
| apk | `com.miui.calculator` | updated | `15.0.20` -> `15.0.22` | 0 B |
| apk | `com.miui.cit` | updated | `0.5.8-SNAPSHOT` -> `0.6.8` | +644 B |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.14.5` -> `1.12.1.6.15.5` | +825.9 KiB |
| apk | `com.miui.compass` | updated | `15.0.14.0` -> `15.0.21.0` | +12.1 KiB |
| apk | `com.miui.extraphoto` | updated | `2.0.9.2.0-global` -> `2.0.15.1.0-global` | +1018.9 KiB |
| apk | `com.miui.gallery` | updated | `3.7.1.10-global` -> `3.7.2.2-global` | +11.87 MiB |
| apk | `com.miui.home` | updated | `RELEASE-4.39.14.8259-07121552` -> `RELEASE-4.39.14.8358-09141131` | +60.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.16.2-global` -> `1.7.7.20.1-global` | +18.3 KiB |
| apk | `com.miui.mediaviewer` | updated | `v2024063004(MediaViewer-Global-ROM)` -> `v2024073005(MediaViewer-Global-ROM)` | -1.7 KiB |
| apk | `com.miui.misound` | updated | `2.0` -> `2.0` | +5.58 MiB |
| apk | `com.miui.miwallpaper` | updated | `3.4.3-ALPHA-07081541` -> `3.5.0-ALPHA-09121409` | +6.3 KiB |
| apk | `com.miui.notification` | updated | `1.1.6.24` -> `1.1.6.28` | +4.0 KiB |
| apk | `com.miui.phrase` | updated | `3.6.3` -> `3.6.5` | 0 B |
| apk | `com.miui.player` | updated | `9.03.1.070116i` -> `9.05.1.072611i` | +801.5 KiB |
| apk | `com.miui.qr` | updated | `2024_03_12_08_43` -> `2024_08_08_02_39` | -101.6 KiB |
| apk | `com.miui.securityadd` | updated | `9.11.73-240703.1.1` -> `9.11.75-240801.1.1` | +20.1 KiB |
| apk | `com.miui.securitycenter` | updated | `9.2.3-240712.1.1` -> `9.2.5-240830.1.1` | +32.0 KiB |
| apk | `com.miui.securitycore` | updated | `1.3.2-15-240628` -> `1.3.3-15-240730` | -207 B |
| apk | `com.miui.settings.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +384.8 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.miui.touchassistant` | updated | `15.0.1.2.0` -> `15.0.1.3.0` | +28.0 KiB |
| apk | `com.miui.videoplayer` | updated | `2024060700(MiVideo-GROM)` -> `2024081300(MiVideo-GROM)` | -606.5 KiB |
| apk | `com.miui.weather2` | updated | `G-15.0.8.1` -> `G-15.0.8.2` | +12.1 KiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `2.0.1` -> `2.0.3` | +165.8 KiB |
| apk | `com.xiaomi.bluetooth.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.xiaomi.discover` | updated | `24.02.27.788` -> `24.07.01.800` | -1.26 MiB |
| apk | `com.xiaomi.mirror` | updated | `global-15.00.23` -> `global-15.01.01` | +212.9 KiB |
| apk | `com.xiaomi.xmsf` | updated | `6.1.7-G` -> `6.1.61-G` | +2.32 MiB |
| apk | `miui.systemui.plugin` | updated | `15.0.3.62.0` -> `15.0.4.25.0` | +72.4 KiB |
| apk | `android` | updated | `14` -> `14` | +4.2 KiB |
| apk | `com.android.companiondevicemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.htmlviewer` | updated | `14` -> `14` | 0 B |
| apk | `com.android.intentresolver` | updated | `2021-11` -> `2021-11` | 0 B |
| apk | `com.android.managedprovisioning` | updated | `14` -> `14` | 0 B |
| apk | `com.android.mtp` | updated | `14` -> `14` | 0 B |
| apk | `com.android.phone` | updated | `14` -> `14` | +92.0 KiB |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.downloads` | updated | `22.11.14.105` -> `22.11.14.105` | 0 B |
| apk | `com.android.providers.settings` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.telephony` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.server.telecom` | updated | `14` -> `14` | +16.0 KiB |
| apk | `com.android.shell` | updated | `14` -> `14` | 0 B |
| apk | `com.android.soundpicker` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.stk (Stk1.apk)` | updated | `14` -> `14` | 0 B |
| apk | `com.android.traceur` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.wallpaper.livepicker` | updated | `14` -> `14` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-hdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-ldpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-mdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-tvdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle-xxxhdpi.apk)` | updated | `341510000` -> `341510000` | 0 B |
| apk | `com.google.android.captiveportallogin (CaptivePortalLoginGoogle.apk)` | updated | `14-11275147` -> `14-11275147` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-hdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-ldpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-mdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-tvdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle-xxxhdpi.apk)` | updated | `341713000` -> `341813030` | 0 B |
| apk | `com.google.android.documentsui (DocumentsUIGoogle.apk)` | updated | `14-11531109` -> `14-11814667` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-arm64_v8a.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-hdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-ldpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-mdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-tvdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxxhdpi.apk)` | updated | `341710020` -> `341911000` | 0 B |
| apk | `com.google.android.networkstack (NetworkStackGoogle.apk)` | updated | `14-11660417` -> `14-12024689` | +4.0 KiB |
| apk | `com.miui.powerkeeper` | updated | `4.2.00` -> `4.2.00` | +12.4 KiB |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | +4.0 KiB |
| apk | `com.android.emergency` | updated | `14` -> `14` | 0 B |
| apk | `com.android.printspooler` | updated | `14` -> `14` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +128.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +113.4 KiB |
| apk | `com.android.storagemanager` | updated | `14` -> `14` | 0 B |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +24.2 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | +4.0 KiB |
| apk | `com.mediatek.engineermode` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mediatek.ims` | updated | `14` -> `14` | 0 B |
| ... | `... and 7 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+1 / -0 / 1 DT_NEEDED changed, 27 symbol ABI changed, 116 rebuilt)</summary>

- Added `system_ext/bin/virtual_keyboard` (aarch64)
- Dependencies changed `system/system/lib64/libmicontinuity_sdk.so`: +libandroid.so
- Symbols changed `vendor/lib64/hw/audio.primary.mediatek.so`: -exports (160): `_ZN7android14trimMacAddressENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE`, `_ZNKSt3__110__back_refIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__110__l_anchorIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__110__r_anchorIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__alternateIcE12__exec_splitEbRNS_7__stateIcEE`, `_ZNKSt3__111__alternateIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__end_stateIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__lookaheadIcNS_12regex_traitsIcEEE6__execERNS_7__stateIcEE` (+152 more in diff JSON); -imports (10): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNSt3__111regex_errorC1ENS_15regex_constants10error_typeE`, `_ZNSt3__111regex_errorD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSEc`, `_ZNSt3__115__get_classnameEPKcb`, `_ZNSt3__120__get_collation_nameEPKc` (+2 more in diff JSON)
- Symbols changed `vendor/lib64/libaaa_afassist_V2.so`: +imports (8): `_ZN9sqlitemod11compressLZ4ERKNSt6__ndk112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEERS6_`, `_ZNKSt13runtime_error4whatEv`, `_ZNSt13runtime_errorC1EPKc`, `_ZNSt13runtime_errorD1Ev`, `_ZNSt6__ndk19to_stringEf`, `_ZNSt6__ndk19to_stringEm`, `fputc`, `localeconv`
- Symbols changed `system/system/lib64/libmicontinuity_sdk.so`: +imports (7): `__cmsg_nxthdr`, `freeifaddrs`, `getifaddrs`, `if_indextoname`, `if_nametoindex`, `recvmsg`, `sendmsg`; +exports (1): `Java_com_xiaomi_continuity_channel_NChannel_hasFragmentSupport`; -imports (4): `__strrchr_chk`, `ferror`, `fgets`, `setbuf`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.videofilter.so`: +imports (7): `__cxa_guard_abort`, `__cxa_guard_acquire`, `__cxa_guard_release`, `dlclose`, `dlerror`, `dlopen`, `dlsym`; +exports (3): `_ZGVZN7adapter13AdapterClient11getInstanceEvE14gAdapterClient`, `_ZNSt3__110shared_ptrIN7adapter18PlatformInfoHolderEED2Ev`, `_ZZN7adapter13AdapterClient11getInstanceEvE14gAdapterClient`
- Symbols changed `vendor/lib64/libmialgoengine.so`: -exports (4): `_ZNSt3__16__treeINS_12__value_typeIiN7android2spIN7mialgo28PipelineEEEEENS_19__map_value_compareIiS7_NS_7greaterIvEELb1EEENS_9allocatorIS7_EEE25__emplace_unique_key_argsIiJRKNS_21piecewise_construct_tENS_5tupleIJOiEEENSJ_IJRS6_EEEEEENS_4pairINS_15__tree_iteratorIS7_PNS_11__tree_nodeIS7_PvEElEEbEERKT_DpOT0_`, `_ZNSt3__16__treeINS_12__value_typeIiN7android2spIN7mialgo28PipelineEEEEENS_19__map_value_compareIiS7_NS_7greaterIvEELb1EEENS_9allocatorIS7_EEE5eraseENS_21__tree_const_iteratorIS7_PNS_11__tree_nodeIS7_PvEElEE`, `_ZNSt3__16__treeINS_12__value_typeIiN7android2spIN7mialgo28PipelineEEEEENS_19__map_value_compareIiS7_NS_7greaterIvEELb1EEENS_9allocatorIS7_EEE7destroyEPNS_11__tree_nodeIS7_PvEE`, `_ZNSt3__16__treeINS_12__value_typeIiN7mialgo29VideoNode18NotifyNextNodeInfoEEENS_19__map_value_compareIiS5_NS_7greaterIvEELb1EEENS_9allocatorIS5_EEE7destroyEPNS_11__tree_nodeIS5_PvEE`; +exports (15): `_ZN7midebug16MiDebugInterface12sIsCinematicE`, `_ZNSt3__112__deque_baseIN7android2spIN7mialgo28PipelineEEENS_9allocatorIS5_EEE5clearEv`, `_ZNSt3__112__deque_baseIN7android2spIN7mialgo28PipelineEEENS_9allocatorIS5_EEED2Ev`, `_ZNSt3__112__deque_baseIN7mialgo29VideoNode18NotifyNextNodeInfoENS_9allocatorIS3_EEED2Ev`, `_ZNSt3__114__split_bufferIPN7android2spIN7mialgo28PipelineEEENS_9allocatorIS6_EEE10push_frontEOS6_`, `_ZNSt3__114__split_bufferIPN7android2spIN7mialgo28PipelineEEENS_9allocatorIS6_EEE9push_backEOS6_`, `_ZNSt3__114__split_bufferIPN7android2spIN7mialgo28PipelineEEERNS_9allocatorIS6_EEE10push_frontERKS6_`, `_ZNSt3__114__split_bufferIPN7android2spIN7mialgo28PipelineEEERNS_9allocatorIS6_EEE9push_backEOS6_` (+7 more in diff JSON)
- Symbols changed `vendor/lib64/mt6897/libcam.peripheralcontroller.so`: +imports (4): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_`, `_ZNSt3__14stoiERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `memchr`; +exports (3): `_ZNSt3__114__split_bufferINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEERNS4_IS6_EEED2Ev`, `_ZNSt3__16vectorINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEENS4_IS6_EEE21__push_back_slow_pathIRKS6_EEvOT_`, `_ZNSt3__1plIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_12basic_stringIT_T0_T1_EERKS9_SB_`; -imports (2): `_ZNSt3__14stofERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPm`, `strtok`
- Symbols changed `vendor/lib64/libmicamera_hal_core.so`: -exports (2): `_ZN5mihal10CameraMode22findAnchorVndframeByTsEl`, `_ZN5mihal17MialgoTaskMonitor23checkImageCategoryCountERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`; +imports (1): `pthread_equal`; +exports (9): `_ZN5mihal10CameraMode22findAnchorVndframeByTsEly`, `_ZN5mihal17MialgoTaskMonitor23checkImageCategoryCountERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEb`, `_ZN7midebug16MiDebugInterface12sIsCinematicE`, `_ZNSt3__112__deque_baseINS_11__thread_idENS_9allocatorIS1_EEED2Ev`, `_ZNSt3__114__split_bufferIPNS_11__thread_idENS_9allocatorIS2_EEE10push_frontEOS2_`, `_ZNSt3__114__split_bufferIPNS_11__thread_idENS_9allocatorIS2_EEE9push_backEOS2_`, `_ZNSt3__114__split_bufferIPNS_11__thread_idERNS_9allocatorIS2_EEE10push_frontERKS2_`, `_ZNSt3__114__split_bufferIPNS_11__thread_idERNS_9allocatorIS2_EEE9push_backEOS2_` (+1 more in diff JSON)
- Symbols changed `system/system/lib64/libinputflinger.so`: -exports (3): `_ZN7android15inputdispatcher15InputDispatcher17finishDragAndDropEiff`, `_ZNK7android15inputdispatcher15InputDispatcher25findTouchedWindowAtLockedEiffbb`, `_ZNK7android15inputdispatcher15InputDispatcher29findTouchedSpyWindowsAtLockedEiffb`; +exports (3): `_ZN7android15inputdispatcher15InputDispatcher17finishDragAndDropEiffb`, `_ZNK7android15inputdispatcher15InputDispatcher25findTouchedWindowAtLockedEiffbbb`, `_ZNK7android15inputdispatcher15InputDispatcher29findTouchedSpyWindowsAtLockedEiffbb`
- Symbols changed `vendor/lib64/lib_mpbe_service.so`: +imports (2): `_Z15getPropPrefModev`, `_Z28mpbe_config_ioload_thresholdi`
- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: -exports (2): `_ZN7android2spINS_14MessageHandlerEEaSEOS2_`, `_ZN7android2spINS_14MessageHandlerEEaSEPS1_`
- Symbols changed `vendor/lib64/mt6897/libcam.hal3a.v3.strobe.so`: +imports (2): `property_get`, `strstr`
- Symbols changed `vendor/lib64/mt6897/libcam.hal3a.ctrl.so`: +imports (1): `_ZN5NSCam24IGenericContainerManager3getEv`; +exports (8): `_ZNSt3__110shared_ptrIN5NSCam17IGenericContainerINS0_INS0_IN6XiaoMi14ImageShiftDataEEEEEE6ReaderEE11make_sharedIJRNS0_IS7_EERPKcEEES9_DpOT_`, `_ZNSt3__120__shared_ptr_emplaceIN5NSCam17IGenericContainerINS_10shared_ptrINS3_IN6XiaoMi14ImageShiftDataEEEEEE6ReaderENS_9allocatorIS9_EEE16__on_zero_sharedEv`, `_ZNSt3__120__shared_ptr_emplaceIN5NSCam17IGenericContainerINS_10shared_ptrINS3_IN6XiaoMi14ImageShiftDataEEEEEE6ReaderENS_9allocatorIS9_EEE21__on_zero_shared_weakEv`, `_ZNSt3__120__shared_ptr_emplaceIN5NSCam17IGenericContainerINS_10shared_ptrINS3_IN6XiaoMi14ImageShiftDataEEEEEEENS_9allocatorIS8_EEE16__on_zero_sharedEv`, `_ZNSt3__120__shared_ptr_emplaceIN5NSCam17IGenericContainerINS_10shared_ptrINS3_IN6XiaoMi14ImageShiftDataEEEEEEENS_9allocatorIS8_EEE21__on_zero_shared_weakEv`, `_ZNSt3__14listINS_10shared_ptrINS1_IN6XiaoMi14ImageShiftDataEEEEENS_9allocatorIS5_EEE6assignINS_21__list_const_iteratorIS5_PvEEEEvT_SD_PNS_9enable_ifIXsr19__is_input_iteratorISD_EE5valueEvE4typeE`, `_ZTVNSt3__120__shared_ptr_emplaceIN5NSCam17IGenericContainerINS_10shared_ptrINS3_IN6XiaoMi14ImageShiftDataEEEEEE6ReaderENS_9allocatorIS9_EEEE`, `_ZTVNSt3__120__shared_ptr_emplaceIN5NSCam17IGenericContainerINS_10shared_ptrINS3_IN6XiaoMi14ImageShiftDataEEEEEEENS_9allocatorIS8_EEEE`
- Symbols changed `system/system/lib64/libsurfaceflinger.so`: -exports (1): `_ZTCN7android7LayerFEE0_NS_17compositionengine7LayerFEE`; +exports (2): `_ZNK7android17compositionengine4impl6Output18isBlackScreenLayerEi`, `_ZTCN7android7LayerFEE232_NS_17compositionengine7LayerFEE`
- Symbols changed `vendor/lib64/libcom.xiaomi.hwadapter.postprocinterface.so`: -exports (1): `_ZNSt3__16vectorIiNS_9allocatorIiEEE21__push_back_slow_pathIRKiEEvOT_`; -imports (2): `_ZN5NSCam9IMetadata5clearEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.remosaic.so`: +imports (1): `_ZN7mialgo28Remosaic7destroyEv`; -imports (1): `_ZN7mialgo28Remosaic7destroyERNS_18RemosaicCreateInfoE`
- Symbols changed `odm/lib64/libmiremosaic.so`: -exports (1): `_ZN7mialgo28Remosaic7destroyERNS_18RemosaicCreateInfoE`; +exports (1): `_ZN7mialgo28Remosaic7destroyEv`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.asdasync.so`: +imports (1): `strncmp`
- Symbols changed `system/system/lib64/libwilhelm.so`: +imports (1): `_ZN7android10AudioTrack20stopAndJoinCallbacksEv`
- Symbols changed `odm/lib64/libHISCppAlgos.so`: +exports (2): `_ZN10MiMediaLab16GridWarpVertexes27getGridZRotLimitRatioApproxEv`, `_ZN10MiMediaLab23OrientationFrameFantasy20satUpdateGridDefaultElll`
- Symbols changed `vendor/lib64/libmicamera_adapter.so`: +exports (2): `_ZN15MtkPrivInfoUtil18syncPlatformBufferEPvRKN8miholder17SYNCCACHE_CONTROLE`, `_ZN7adapter17MtkPrivInfoHolder18syncPlatformBufferEPvRKN8miholder17SYNCCACHE_CONTROLE`
- Symbols changed `vendor/lib64/libpowerhal.so`: +exports (2): `_Z18set_mpbe_perf_modeiPv`, `_Z20unset_mpbe_perf_modeiPv`
- Symbols changed `system/system/lib64/libaudiopolicyengineconfigurable.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicyenginedefault.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system/system/lib64/libaudiopolicymanagerdefault.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `system_ext/lib64/libaudiopolicycustomextensions.so`: +exports (1): `_ZN7android20AudioInputDescriptor12updateClientERKNS_2spINS_22RecordClientDescriptorEEE`
- Symbols changed `vendor/lib64/lib_iopbe_scndet.so`: +exports (1): `_Z28mpbe_config_ioload_thresholdi`
- Symbols changed `vendor/lib64/lib_mpbe_util.so`: +exports (1): `_Z15getPropPrefModev`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 1 | 0 | 12 | 91 | 0 |
| `odm` | 3 | 2 | 74 | 976 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 32 | 9 | 158 | 1472 | 103 |
| `system` | 0 | 0 | 441 | 2617 | 334 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 4 | 0 | 159 | 1488 | 121 |
| `vendor` | 5 | 0 | 100 | 5919 | 0 |
| `vendor_dlkm` | 0 | 0 | 11 | 238 | 0 |

> Note: 2 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `vintf:hals_md_list, packages:updated_md_table`.
