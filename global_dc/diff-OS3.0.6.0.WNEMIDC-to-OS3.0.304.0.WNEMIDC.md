# Firmware Diff: `OS3.0.6.0.WNEMIDC` -> `OS3.0.304.0.WNEMIDC`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Global DC (`global_dc`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| Build Date | 2026-03-21 | 2026-10-20 |
| HyperOS | 3.0 | 3.1 |
| Android | 16.0 | 16.0 |
| Security Patch | 2026-02-01 | 2026-10-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 6 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 23 functional (40 build-metadata props) |
| VINTF HAL changes | 5 |
| APKs added / removed / updated | +1 / -3 / ~191 |
| APEX modules added / removed / updated | +0 / -0 / ~28 |
| Partition filesystem entries | +371 / -79 / ~2234 (14223 unchanged, 1331 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +7 / -0 / ~5 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~4 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 516 -> 516 (+0 / -0 / ~6 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Uniform rebuild across all 6 changed modules (binary updated, vermagic unchanged: `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`)
- Changed: `vendor_boot/lib/modules/aee_aed.ko`
- Changed: `vendor_boot/lib/modules/mtk-mml.ko`
- Changed: `vendor_dlkm/lib/modules/apusys.ko`
- Changed: `vendor_dlkm/lib/modules/binder_prio.ko`
- Changed: `vendor_dlkm/lib/modules/mtk_fpsgo.ko`
- Changed: `vendor_dlkm/lib/modules/wlan_drv_gen4m_6897.ko`

</details>

<details>
<summary>Ramdisk config diffs (1 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -8,11 +8,12 @@
 ro.product.bootimage.model=missi
 ro.product.bootimage.name=missi
-ro.bootimage.build.date=Fri Mar 20 23:43:26 CST 2026
-ro.bootimage.build.date.utc=1774021406
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys
+ro.product.exaid.supported=false
+ro.bootimage.build.date=Tue Oct 20 19:54:11 CST 2026
+ro.bootimage.build.date.utc=1792497251
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEMIDC:user/release-keys
 ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.6.0.WNEMIDC
+ro.bootimage.build.version.incremental=OS3.0.304.0.WNEMIDC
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `4da082ee937a` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `b916bb2d3fb9` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `20d9bd32f4bb` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `24209d09d18b` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `fea5b74fe914` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `07bea577908d` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `52630703c559` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `a108288cda10` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `9c366660ffbd` | - |
| `images/crclist.txt` | changed | 580 B | 578 B | -2 B | `13ca2f38e221` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `cd82ca1cc1a8` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `85e1b4947410` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `b4bb167674c1` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `a65b75ae7775` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d119bd088ce5` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `29a62a0b4905` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `c8a1754b3466` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | -48 B | `2094c2f87f71` | `84c6ff760_202603201541` -> `dda90dcd5_202610201154` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `2f817e4d1221` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `97cdbf420fed` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `f613cee7fc63` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.30 MiB | -3.3 KiB | `9d92d2ee6e5f` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35` (banner unchanged) |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `f4cd534182bd` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `2f13e44d1716` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | -64 B | `7611d80ef77e` | `20260320-154109` -> `20261020-115443` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +1 B | `636aac1a71d4` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `169185b8b471` | - |
| `images/sparsecrclist.txt` | changed | 757 B | 768 B | +11 B | `cd0e4dceeca8` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `e25fa393c5f1` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `2e000ccaeaa0` | - |
| `images/super.img` | changed | 8.10 GiB | 8.18 GiB | +81.54 MiB | `3ad75e8dbd29` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `85ff532b928f` | - |
| `images/userdata.img` | changed | 5.83 MiB | 5.83 MiB | 0 B | `98ed91d0053f` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `c4008b5a739a` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `74f1c598df79` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `36fcf99ca357` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `fc3c7c638ee9` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `698c510cf0b0` | - |
| `misc.txt` | changed | 161 B | 165 B | +4 B | `e84e9a9c084f` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xff739954
-init_boot_a 0x9b858a3e
-mcupm_a 0xc684770d
-mcf_ota_a 0x91bc9807
-gz_a 0x10d426ce
-spmfw_a 0x7a0c815
-mvpu_algo_a 0x987e5f75
-pi_img_a 0x9e98cb1f
-connsys_bt_a 0xca6df25c
-connsys_gnss_a 0xc75391fc
-vbmeta_vendor_a 0xb58dcb59
-connsys_wifi_a 0x264ea289
-preloader2 0x2fca5cfc
-dtbo_a 0xabb6b4e4
-gpueb_a 0xc921b515
-vbmeta_a 0x731735e2
-scp_a 0x14b1de0c
-boot_a 0xd11347b9
-preloader1 0x2fca5cfc
-lk_a 0xd6de2608
-ccu_a 0x3ee056ce
-vcp_a 0xfe745c92
-apusys_a 0x6c987744
-dpm_a 0xd973c0c0
-sspm_a 0x9e55b99b
-tee_a 0x4b8563c3
-vbmeta_system_a 0x14350763
-logo_a 0x561aeb40
+vendor_boot_a 0xd3103048
+init_boot_a 0xdca1bb44
+mcupm_a 0x7dc945fb
+mcf_ota_a 0x6e63bcfe
+gz_a 0x518dd4d7
+spmfw_a 0x43562865
+mvpu_algo_a 0xe3aa64f2
+pi_img_a 0xfa2ac204
+connsys_bt_a 0xf4c1dc75
+connsys_gnss_a 0x1fb505ca
+vbmeta_vendor_a 0x73753c54
+connsys_wifi_a 0x5d2835d5
+preloader2 0xe299c29
+dtbo_a 0x25ee4d53
+gpueb_a 0xa237f5d2
+vbmeta_a 0x67966356
+scp_a 0xea3c8723
+boot_a 0xbac9f7ad
+preloader1 0xe299c29
+lk_a 0x4457ac4c
+ccu_a 0x9d3aacf
+vcp_a 0x30c9633e
+apusys_a 0x4edbbab5
+dpm_a 0xae599594
+sspm_a 0x52f74e2d
+tee_a 0xfa0072a0
+vbmeta_system_a 0xff1831df
+logo_a 0x9cb60f44
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 65 0xde93f6a3 0x10ad5a47 0x1a17e858 0xa2720832 0xefa94e06 0xa981c9e6 0xc12b7d2f 0x7140d0a9 0x6ab06726 0x4ed7fb9 0x84bef36a 0x23442c93 0x16b0e472 0xb4b58ffc 0x806b29d7 0xc79eafaa 0x1d0c1102 0x9e5afb92 0xf785c60 0xaabf05ba 0x1dc1937b 0x5d25512b 0x201aa7a9 0xb19728a9 0xdc77d466 0x962ce348 0xa11e9d6f 0xc1fe43d4 0x2678ed02 0xb7808487 0x58af0b73 0xb5a069e2 0x37fefa6a 0x2755de6e 0x461ff6ef 0x7f535561 0xf859322 0x2b987b0 0x1712ca93 0x955a3107 0x575c65dd 0x288eb4f3 0xace0b568 0xd76ed27d 0x51c01f9b 0xcad01bb1 0xafd73148 0xae4e6b49 0x614d044c 0xa5b344c1 0x3d58070f 0xcd1b49b0 0xbed12779 0x6796714d 0x89f78279 0x99420013 0xa8ac14fe 0x8684d64d 0xb6224e54 0x70958343 0x22dc3b72 0xa46ef6f9 0xfc48bdbb 0x898b5c5e 0xaf632866
-userdata 1 0x564957ed
+super 66 0x461d3375 0x10ad5a47 0x2d571572 0x71054106 0x2f939ec5 0xe3968090 0xd137dbbe 0x14c42026 0x7ad31e62 0x8f85294d 0x84282b51 0x3d3663a7 0xf5ad6fe1 0xe98a8467 0x719bbc3b 0xa49db8f1 0xf19063e9 0x23d621e1 0x8ccab01a 0x8e1e28d3 0xed6e5294 0xf38de829 0x83950823 0xc2548b12 0x36a41be1 0x877a2144 0xb2578222 0xa9b32b70 0x234e37d1 0xb2884120 0x9e6673c3 0xa89a436d 0x324e071 0x73e0d038 0x811328ef 0x89e68b09 0xda300e7a 0x72a3b5d7 0x276af204 0xfc37c33c 0x8d8298f9 0x9b4d1809 0x81d24286 0x7f2c6186 0xd871a434 0xfca31ab0 0xb9fb07ae 0xdd975b79 0x3162357 0xa95d9e6 0x739e3ecb 0xa71bc115 0xc5eaf75 0xfd93eaea 0x3e70bfc9 0xa24e975c 0x36e7afb6 0x9c89f4a8 0xc584850e 0xead9ecb5 0x35d719eb 0xd688401e 0xd502300e 0x974b49ef 0xf292b833 0x439d150e
+userdata 1 0x857420f2
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 818.95 MiB | 815.57 MiB | -3.39 MiB | 292 -> 294 |
| `odm` | `main_a` | resized | 895.46 MiB | 895.01 MiB | -460.0 KiB | 1181 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.15 GiB | 3.18 GiB | +37.54 MiB | 1844 -> 1843 |
| `system` | `main_a` | resized | 832.29 MiB | 852.60 MiB | +20.31 MiB | 4137 -> 4229 |
| `system_dlkm` | `main_a` | unchanged | 7.12 MiB | 7.12 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 880.84 MiB | 908.59 MiB | +27.75 MiB | 2698 -> 2896 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.60 GiB | +28.0 KiB | 6055 -> 6056 |
| `vendor_dlkm` | `main_a` | unchanged | 17.20 MiB | 17.20 MiB | 0 B | 253 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.ai.os.version.code` | changed | `3` | `4` |
| `mi_ext` | `ro.ai.os.version.name` | changed | `OS3.0` | `OS3.1` |
| `mi_ext` | `ro.build.version.smr_baseversion` | added | - | `OS3.0.303.0.WNEMIDC` |
| `mi_ext` | `ro.mi.os.version.beta` | added | - | `false` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `mi_ext` | `ro.mi.xms.version.incremental` | added | - | `C09` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `15` | `19` |
| `product` | `persist.sys.turbosched.local.coreApp.enable` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.coreAppTop20.enable` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.csprotect.enable` | added | - | `6` |
| `product` | `persist.sys.turbosched.local.enable_v2` | added | - | `true` |
| `product` | `persist.sys.turbosched.local.feature_list` | added | - | `wakeup` |
| `product` | `persist.sys.turbosched.local.policy_list` | added | - | `link,priority` |
| `product` | `persist.sys.turbosched.local.viptask.balance.enable` | added | - | `true` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202510_FRC` | `16_202603` |
| `product` | `vendor.zram.disable` | added | - | `1` |
| `system` | `ro.build.version.security_patch` | changed | `2026-02-01` | `2026-10-01` |
| `system` | `ro.mediatek.version.branch` | changed | `alps-mp-b0.mssi1.tc8sp2` | `alps-mp-b0.mssi1.tc8sp3` |
| `system` | `ro.mediatek.version.release` | changed | `alps-mp-b0.mp1.tc8sp2-V1` | `alps-mp-b0.mp1.tc8sp3-V1` |
| `system` | `ro.miui.audio.policy.engine.odm` | added | - | `true` |
| `system` | `ro.radio.device_type` | removed | `1` | - |
| `system_ext` | `ro.miui.ui.font.mi_fonts_customization_xml` | added | - | `/product/etc/mi_fonts_customization.xml` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-02-01` | `2026-10-01` |

<details>
<summary>Build-metadata property updates (40 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Mar 20 15:36:29 UTC 2026` | `Tue Oct 20 11:49:26 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1774020989` | `1792496966` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Mar 20 15:36:29 UTC 2026` | `Tue Oct 20 11:49:26 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1774020989` | `1792496966` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `product` | `ro.build.version.incremental` | - | `OS3.0.304.0.WNEMIDC` |
| `product` | `ro.product.build.date` | `Fri Mar 20 23:43:51 CST 2026` | `Tue Oct 20 19:54:59 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1774021431` | `1792497299` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `system` | `ro.build.date` | `Fri Mar 20 23:43:26 CST 2026` | `Tue Oct 20 19:54:11 CST 2026` |
| `system` | `ro.build.date.utc` | `1774021406` | `1792497251` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.6.0.WNEMIDC release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.304.0.WNEMIDC release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-609626-wplct-gp1sl-jp9jk` | `pangu-build-component-system-716803-w0d0t-5pgxq-q528p` |
| `system` | `ro.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `system` | `ro.system.build.date` | `Fri Mar 20 23:43:26 CST 2026` | `Tue Oct 20 19:54:11 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1774021406` | `1792497251` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Mar 20 15:36:29 UTC 2026` | `Tue Oct 20 11:49:26 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1774020989` | `1792496966` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Mar 20 23:43:26 CST 2026` | `Tue Oct 20 19:54:11 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1774021406` | `1792497251` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `vendor` | `ro.vendor.build.date` | `Fri Mar 20 15:36:29 UTC 2026` | `Tue Oct 20 11:49:26 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1774020989` | `1792496966` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Mar 20 15:36:29 UTC 2026` | `Tue Oct 20 11:49:26 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1774020989` | `1792496966` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/degas_global/degas:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.6.0.WNEMIDC` | `OS3.0.304.0.WNEMIDC` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.6.0.WNEMIDC:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.304.0.WNEMIDC:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:com.google.android.moseyservice` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.dolby.dvs` (format=hidl;transport=;versions=1.0,1.1;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.apuware.aiste` (format=aidl;transport=;versions=;fqnames=)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mbrain` (`format=aidl;transport=;versions=1,2,3,5,6;fqnames=` -> `format=aidl;transport=;versions=1,2,3,5,6,7;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mmlpq` (`format=aidl;transport=;versions=2-4;fqnames=` -> `format=aidl;transport=;versions=2-5;fqnames=`)
- System features: +2 / -0 (+`com.google.android.feature.CONTEXTUAL_SEARCH_LIVE_TRANSLATE`, +`com.google.android.feature.qsb_at_bottom`)
- Init `.rc` & `fstab`: +5 / -0 / ~15 files
- SELinux policy: types +35/-2, attributes +13/-2, allow rules 24445 -> 24887 (+442), contexts +51/-4

<details>
<summary>Init `.rc` & `fstab` details (+5 / -0 / ~15)</summary>

- Added: `system/system/etc/init/graphicsengine.rc`
- Added: `system_ext/etc/init.offline.log.mtk.rc`
- Added: `system_ext/etc/init/init.hybrid_control.rc`
- Added: `system_ext/etc/init/init.hyos_spawner.rc`
- Added: `system_ext/etc/init/init.offline.log.mtk.rc`

**`system/system/etc/init/atrace.rc`**

```diff
--- a/system/system/etc/init/atrace.rc
+++ b/system/system/etc/init/atrace.rc
@@ -481,4 +481,5 @@
 # MIUI ADD: Performance_PerformanceEnhance
 on property:persist.traced.enable=1 && property:persist.debug.atrace_mtk.enable=1
+    chmod 0666 /sys/kernel/tracing/events/metis/metis_vip_task_flag/enable
     chmod 0666 /sys/kernel/tracing/events/ged/gpu_frequency_mtk/enable
     chmod 0666 /sys/kernel/tracing/events/sched/sched_migrate_task/enable
```

**`system/system/etc/init/audioserver.rc`**

```diff
--- a/system/system/etc/init/audioserver.rc
+++ b/system/system/etc/init/audioserver.rc
@@ -13,5 +13,8 @@
     rlimit rtprio 10 10
     ioprio rt 4
-    task_profiles ProcessCapacityHigh HighPerformance
+# MIUI ADD: Performance_PerformanceEnhance
+    # task_profiles ProcessCapacityHigh HighPerformance
+    task_profiles ProcessCapacityHigh AudioPerformance
+# END Performance_PerformanceEnhance
     onrestart restart vendor.audio-hal
     onrestart restart vendor.audio-hal-aidl
```

**`system/system/etc/init/cameraserver.rc`**

```diff
--- a/system/system/etc/init/cameraserver.rc
+++ b/system/system/etc/init/cameraserver.rc
@@ -12,5 +12,7 @@
 # END Camera_PerformanceEnhance
     rlimit rtprio 10 10
-    capabilities SYS_NICE
+# MIUI MOD: Camera_MemoryEnhance
+    capabilities SYS_NICE FOWNER
+# END Camera_MemoryEnhance
     onrestart class_restart cameraWatchdog
     interface aidl android.frameworks.cameraservice.service.ICameraService/default
```

**`system/system/etc/init/hw/init.rc`**

```diff
--- a/system/system/etc/init/hw/init.rc
+++ b/system/system/etc/init/hw/init.rc
@@ -133,4 +133,5 @@
     write /dev/memcg/protected-app/memory.anno_writeback_protected 1
     write /dev/memcg/protected-app/memory.anno_writeback_control 1
+    write /dev/memcg/mimd/critical1/memory.anno_writeback_protected 1
 # END Performance_MemoryEnhance
 
@@ -234,4 +235,30 @@
     chmod 0664 /dev/cpuctl/camera-daemon/cgroup.procs
 
+    # MIUI ADD: Performance_PerformanceEnhance
+    # Create sched cgroup for display processes
+    mkdir /dev/cpuctl/display
+    chown system system /dev/cpuctl/display
+    chown system system /dev/cpuctl/display/tasks
+    chown system system /dev/cpuctl/display/cgroup.procs
+    chmod 0664 /dev/cpuctl/display/tasks
+    chmod 0664 /dev/cpuctl/display/cgroup.procs
+
+    # Create sched cgroup for audio processes
+    mkdir /dev/cpuctl/audio
+    chown system system /dev/cpuctl/audio
+    chown system system /dev/cpuctl/audio/tasks
+    chown system system /dev/cpuctl/audio/cgroup.procs
+    chmod 0664 /dev/cpuctl/audio/tasks
+    chmod 0664 /dev/cpuctl/audio/cgroup.procs
+
+    # Create sched cgroup for touch processes
+    mkdir /dev/cpuctl/touch
+    chown system system /dev/cpuctl/touch
+    chown system system /dev/cpuctl/touch/tasks
+    chown system system /dev/cpuctl/touch/cgroup.procs
+    chmod 0664 /dev/cpuctl/touch/tasks
+    chmod 0664 /dev/cpuctl/touch/cgroup.procs
+    # END Performance_PerformanceEnhance
+
     # Create blkio group and apply initial settings.
     # This feature needs kernel to support it, and the
@@ -254,4 +281,8 @@
     write /dev/blkio/background/blkio.group_idle 0
     write /dev/blkio/background/blkio.prio.class restrict-to-be
+
+    # MIUI ADD: Init_DecoupledSprd
+# Xiaomi init.rc for MTK platform
+    # END Init_DecoupledSprd
 
     restorecon_recursive /mnt
@@ -631,5 +662,4 @@
 on perf_pin_init && property:persist.sys.systemui.compress=on
     trigger perf_pin_overlay
-
 on perf_pin_overlay
     mkdir /mnt/perf_pin
@@ -667,4 +697,6 @@
     chown system system /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_partial_on
     chmod 0664 /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_partial_on
+    chown system system /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_second
+    chmod 0664 /sys/devices/system/cpu/dcvs_arbi/ddr/dcvs_arbi_second
     # END Power_BatteryEnhance
 
@@ -1371,4 +1403,12 @@
     chmod 0664 /dev/memcg/memory.xswapd.stop_swap
     chown root system /sys/kernel/mi_mempool/general_stat_info
+    chown root system /sys/kernel/mm/mthp_compact/enabled
+    chmod 0664 /sys/kernel/mm/mthp_compact/enabled
+    chown root system /sys/kernel/mm/mthp_compact/busy_threshold
+    chmod 0664 /sys/kernel/mm/mthp_compact/busy_threshold
+    chown root system /sys/kernel/mm/mthp_compact/low_threshold
+    chmod 0664 /sys/kernel/mm/mthp_compact/low_threshold
+    chown root system /sys/kernel/mm/mthp_compact/ratio
+    chmod 0664 /sys/kernel/mm/mthp_compact/ratio
     # END Performance_MemoryEnhance
 
@@ -1591,4 +1631,14 @@
     shutdown critical
 
+service console /system/bin/sh
+    class core
+    console
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/logd.rc`**

```diff
--- a/system/system/etc/init/logd.rc
+++ b/system/system/etc/init/logd.rc
@@ -5,4 +5,7 @@
     file /proc/kmsg r
     file /dev/kmsg w
+    # MIUI ADD: Stability_DecoupledSprd
+    file /dev/ylog_buffer w
+    # END Stability_DecoupledSprd
     user logd
     group logd system package_info readproc
@@ -32,4 +35,8 @@
     chown logd logd /dev/event-log-tags
     chmod 0644 /dev/event-log-tags
+    # MIUI ADD: Stability_DecoupledSprd
+    chown system logd /dev/ylog_buffer
+    chmod 0660 /dev/ylog_buffer
+    # END Stability_DecoupledSprd
 
 on property:sys.boot_completed=1
```

**`system/system/etc/init/perfetto.rc`**

```diff
--- a/system/system/etc/init/perfetto.rc
+++ b/system/system/etc/init/perfetto.rc
@@ -21,4 +21,13 @@
     group nobody
     task_profiles ProcessCapacityHigh
+
+service traced_lite /system/bin/traced
+    class late_start
+    disabled
+    socket traced_consumer stream 0666 root root
+    socket traced_producer stream 0666 root root
+    user nobody
+    group nobody
+    task_profiles CPUSET_SP_BACKGROUND
 
 # traced_relay relays its local producer's data to a central traced service
@@ -52,4 +61,19 @@
     shared_kallsyms
 
+service traced_probes_lite /system/bin/traced_probes
+    class late_start
+    disabled
+    user nobody
+    # Despite the "log" group below, traced_probes is allowed to read log
+    # only on userdebug/eng via selinux (see traced_probes.te).
+    group nobody readproc log readtracefs
+    task_profiles CPUSET_SP_BACKGROUND
+    # Clean up procfs configuration even if traced_probes crashes
+    # unexpectedly.
+    onrestart exec_background - nobody shell -- /system/bin/traced_probes --cleanup-after-crash
+    file /dev/kmsg w
+    capabilities DAC_READ_SEARCH
+    shared_kallsyms
+
 on property:persist.device_config.global_settings.sys_traced=1
     setprop persist.traced.enable 1
@@ -99,4 +123,10 @@
     start traced_relay
     start traced_probes
+
+on property:ro.config.low_ram.threshold_gb=99 && property:ro.config.low_ram.version=2 && property:persist.traced.taskprofile.background=true
+    stop traced
+    stop traced_probes
+    start traced_lite
+    start traced_probes_lite
 
 # Reset the Perfetto guard rail state on boot:
```

**`system/system/etc/init/servicemanager.rc`**

```diff
--- a/system/system/etc/init/servicemanager.rc
+++ b/system/system/etc/init/servicemanager.rc
@@ -12,4 +12,7 @@
     onrestart restart audioserver
     onrestart restart gatekeeperd
+    # MIUI ADD: Performance_DecoupledSprd
+    onrestart restart vold
+    # END Performance_DecoupledSprd
     onrestart class_restart --only-enabled main
     onrestart class_restart --only-enabled hal
```

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -7,10 +7,10 @@
     capabilities SYS_NICE
     onrestart restart --only-if-running zygote
-    task_profiles HighPerformance
-    # MIUI ADD: Performance_UnfairMem
-    writepid /proc/mi_mem_engine/sf_pid
-    # END Performance_UnfairMem
+    # MIUI ADD: Performance_PerformanceEnhance
+    # task_profiles HighPerformance
+    task_profiles DisplayPerformance
+    # END Performance_PerformanceEnhance
     # MIUI ADD: Performance_TurboSched
-    writepid /sys/module/metis/parameters/common_persist_vip_task
+    writepid /sys/module/metis/parameters/common_persist_vip_task /proc/mi_mem_engine/sf_pid
     # END Performance_TurboSched
 
```

**`system/system/etc/init/update_engine.rc`**

```diff
--- a/system/system/etc/init/update_engine.rc
+++ b/system/system/etc/init/update_engine.rc
@@ -3,5 +3,12 @@
     class late_start
     user root
+# MIUI ADD: Build_DecoupledSprd
+#    group root system wakelock inet cache media_rw everybody audio
+# Xiaomi update_engine.rc for not SPRD platform
+
+# MIUI MOD: Build_DecoupledSprd
     group root system wakelock inet cache media_rw
+# END Build_DecoupledSprd
+# END Build_DecoupledSprd
     task_profiles OtaProfiles
     disabled
```

**`system_ext/etc/init/consyslogger.rc`**

```diff
--- a/system_ext/etc/init/consyslogger.rc
+++ b/system_ext/etc/init/consyslogger.rc
@@ -8,6 +8,9 @@
     disabled
 
-on property:vendor.connsys.driver.ready=yes && property:vendor.connsysfw.exit=
+# MIUI MOD: WIFI_LogEnhance
+# avoid start connsyslogger service if we expect the connsys log is off.
+on property:persist.vendor.connsysfw.enable=true && property:vendor.connsys.driver.ready=yes && property:vendor.connsysfw.exit=
     start connsyslogger
+# END WIFI_LogEnhance
 
 on property:persist.vendor.em.dy.debug=1
```

**`system_ext/etc/init/init.miui.cameraopt.rc`**

```diff
--- a/system_ext/etc/init/init.miui.cameraopt.rc
+++ b/system_ext/etc/init/init.miui.cameraopt.rc
@@ -153,4 +153,5 @@
     chown system system /sys/kernel/mi_mempool/enable_cam_provider
     chown system system /sys/kernel/mi_mempool/pool_size
+    chown system system /sys/kernel/reserve_pool/cam_reserved_pages
     chown system system /sys/module/xr_heaps/parameters/system_pool_low_mark
     chown system system /sys/module/xr_heaps/parameters/system_pool_fill_mark
@@ -161,4 +162,5 @@
     chmod 0660 /sys/kernel/mi_mempool/enable_cam_provider
     chmod 0660 /sys/kernel/mi_mempool/pool_size
+    chmod 0660 /sys/kernel/reserve_pool/cam_reserved_pages
     chmod 0660 /sys/module/xr_heaps/parameters/system_pool_fill_mark
     chmod 0660 /sys/module/xr_heaps/parameters/system_pool_low_mark
```

**`system_ext/etc/init/init.miui.ext.rc`**

```diff
--- a/system_ext/etc/init/init.miui.ext.rc
+++ b/system_ext/etc/init/init.miui.ext.rc
@@ -32,4 +32,6 @@
     mkdir /dev/memcg/protect_memcg_2 0750 system system
     mkdir /dev/memcg/protect_memcg_3 0750 system system
+
+on  zygote-start
     chown system system /dev/memcg/protect_memcg_1/memory.mctrl.level
     chown system system /dev/memcg/protect_memcg_1/memory.mctrl.max
@@ -109,9 +111,11 @@
 on post-fs-data
     mkdir /data/misc/lut 0770 system system
-    restorecon_recursive /data/misc/lut
     copy /product/etc/lut/lutForPrimeShaderCache.txt /data/misc/lut/lutForPrimeShaderCache.txt
     chown system system /data/misc/lut/lutForPrimeShaderCache.txt
     chmod 0660 /data/misc/lut/lutForPrimeShaderCache.txt
-    restorecon /data/misc/lut/lutForPrimeShaderCache.txt
+    copy /product/etc/lut/SfPqSetting.bin /data/misc/lut/SfPqSetting.bin
+    chown system system /data/misc/lut/SfPqSetting.bin
+    chmod 0660 /data/misc/lut/SfPqSetting.bin
+    restorecon_recursive /data/misc/lut
 # END SF_MIUIRenderEngine
 
@@ -159,7 +163,9 @@
     disabled
 
+on post-fs-data
+   start stability_setup
+
 on post-fs
-   start stability_setup
-   start  mqsasd
+    start  mqsasd
 
 on post-fs && property:ro.debuggable=1 && property:ro.bionic.arch=arm64
@@ -200,16 +206,21 @@
     # create hyperlogmanager dir
     mkdir /data/miuilog/hyperlogmanager 0775 system system
+    # create window dir
+    mkdir /data/miuilog/window 0775 system system
+    mkdir /data/miuilog/window/pftrace 0775 system system
     # Setup /data/extm as per_boot directory
     exec - system system -- /bin/rm -rf /data/extm
     mkdir /data/extm 2770 root system encryption=Require key=per_boot_ref
     restorecon_recursive /data/extm
-    mkdir /data/system/surfaceflinger 0775 system system
-    chown system system /data/system/surfaceflinger
-    chmod 0775 /data/system/surfaceflinger
-    restorecon /data/system/surfaceflinger
-    mkdir /data/system/surfaceflinger/pipelinecache 0775 system system
-    chown system system /data/system/surfaceflinger/pipelinecache
-    chmod 0775 /data/system/surfaceflinger/pipelinecache
-    restorecon /data/system/surfaceflinger/pipelinecache
+# MIUI ADD: SF_EnhanceVkPipelineCache
+    mkdir /data/system/graphicsengine 0775 system system
+    chown system system /data/system/graphicsengine
+    chmod 0775 /data/system/graphicsengine
+    restorecon /data/system/graphicsengine
+    mkdir /data/system/graphicsengine/pipelinecache 0775 system system
+    chown system system /data/system/graphicsengine/pipelinecache
+    chmod 0775 /data/system/graphicsengine/pipelinecache
+    restorecon /data/system/graphicsengine/pipelinecache
+# END SF_EnhanceVkPipelineCache
 
 # system_perf_init: after load_persist_props_action && before zygote-start
```

**`system_ext/etc/init/init.nativedebug.rc`**

```diff
--- a/system_ext/etc/init/init.nativedebug.rc
+++ b/system_ext/etc/init/init.nativedebug.rc
@@ -18,5 +18,5 @@
 
 on property:sys.miui.ndcd=off
-    write /proc/sys/kernel/core_pattern "/dev/null"
+    write /proc/sys/kernel/core_pattern "|/bin/false"
 
 
@@ -28,3 +28,3 @@
 
 on property:sys.miui.gki_ndcd=off
-    write /proc/sys/kernel/core_pattern "/dev/null"
+    write /proc/sys/kernel/core_pattern "|/bin/false"
```

**`system_ext/etc/init/init.xiaomi.cammsger.rc`**

```diff
--- a/system_ext/etc/init/init.xiaomi.cammsger.rc
+++ b/system_ext/etc/init/init.xiaomi.cammsger.rc
@@ -44,4 +44,5 @@
     chmod 0664 /dev/cpuctl/camera-inhibit/limit_group3/tasks
 
+
 on property:sys.camera.bgcpushare_factor=*
     write /dev/cpuctl/background/cpu.shares ${sys.camera.bgcpushare_factor}
```

**`vendor/etc/init/android.hardware.graphics.allocator-V2-service-mediatek.rc`**

```diff
--- a/vendor/etc/init/android.hardware.graphics.allocator-V2-service-mediatek.rc
+++ b/vendor/etc/init/android.hardware.graphics.allocator-V2-service-mediatek.rc
@@ -7,3 +7,4 @@
     onrestart restart vendor.hwcomposer-3-2
     onrestart restart camerahalserver
-    writepid /sys/kernel/reserve_pool/pid
+    writepid /sys/kernel/reserve_pool/pid /proc/sys/binder_prio/gallocator_pid
+
```

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -3 / ~219)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.miuix.editor` | added (moved from `system_ext`) | `16` | +6.00 MiB |
| apk | `com.xiaomi.payment` | removed | `1.15.0-global` | -15.39 MiB |
| apk | `com.android.messaging` | removed | `1.0.001` | -10.04 MiB |
| apk | `com.miuix.editor` | removed (moved to `product`) | `16` | -6.00 MiB |
| apex | `com.android.bt` | updated | `360499999` -> `360499999` | +2.36 MiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | +12.0 KiB |
| apex | `com.android.virt` | updated | `3` -> `3` | +144.0 KiB |
| apex | `com.google.android.adbd` | updated | `360528200` -> `370547060` | +764.0 KiB |
| apex | `com.google.android.adservices` | updated | `360918020` -> `370547060` | -484.0 KiB |
| apex | `com.google.android.appsearch` | updated | `360845360` -> `370549320` | +16.0 KiB |
| apex | `com.google.android.art` | updated | `360910040` -> `371000140` | +1.24 MiB |
| apex | `com.google.android.cellbroadcast` | updated | `360913060` -> `371017160` | +356.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `360528200` -> `371017160` | -1.60 MiB |
| apex | `com.google.android.conscrypt` | updated | `360913040` -> `370549380` | +332.0 KiB |
| apex | `com.google.android.extservices` | updated | `360906083` -> `370549343` | -84.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `360915160` -> `370547060` | +244.0 KiB |
| apex | `com.google.android.ipsec` | updated | `360840100` -> `370547060` | +20.0 KiB |
| apex | `com.google.android.media` | updated | `360913040` -> `371018040` | +144.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `360913040` -> `371018040` | +5.88 MiB |
| apex | `com.google.android.mediaprovider` | updated | `360911460` -> `371020440` | +1.93 MiB |
| apex | `com.google.android.neuralnetworks` | updated | `360528200` -> `370547060` | +96.0 KiB |
| apex | `com.google.android.ondevicepersonalization` | updated | `360918020` -> `370547060` | +140.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `360915040` -> `371020260` | +172.0 KiB |
| apex | `com.google.android.permission` | updated | `360906160` -> `371017160` | +652.0 KiB |
| apex | `com.google.android.resolv` | updated | `360911240` -> `371020260` | -2.05 MiB |
| apex | `com.google.android.rkpd` | updated | `360832280` -> `370549040` | +20.0 KiB |
| apex | `com.google.android.scheduling` | updated | `360528200` -> `370549100` | +16.0 KiB |
| apex | `com.google.android.sdkext` | updated | `360840080` -> `370547060` | +236.0 KiB |
| apex | `com.google.android.tethering` | updated | `360911680` -> `371021120` | +2.93 MiB |
| apex | `com.google.android.tzdata6` | updated | `360527580` -> `371020540` | +48.0 KiB |
| apex | `com.google.android.uwb` | updated | `360911260` -> `371020500` | -16.0 KiB |
| apex | `com.google.android.wifi` | updated | `360911300` -> `371020400` | +3.19 MiB |
| apk | `cn.wps.xiaomi.abroad.lite` | updated | `2.6.6` -> `2.6.9` | +3.83 MiB |
| apk | `com.android.contacts` | updated | `17.20.10.33` -> `17.20.10.44` | +68.1 KiB |
| apk | `com.android.incallui` | updated | `5.0.1.164` -> `31.01.05` | +32.1 KiB |
| apk | `com.android.soundrecorder` | updated | `7.8.3` -> `7.8.9.3-bc34f3e22` | +754.5 KiB |
| apk | `com.dti.telefonica` | updated | `23.0.20-1192` -> `24.0.15-1674` | +2.20 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20250907_01_RC00.phone_dynamic` -> `messages.android_20260126_00_RC00.phone_dynamic` | -2.59 MiB |
| apk | `com.google.android.as` | updated | `B.9.playstore.oemfull.791909054` -> `B.19.playstore.oemfull.836618692` | +454.9 KiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.811839831` -> `1.0.release.836669443` | +6.32 MiB |
| apk | `com.google.android.contacts` | updated | `4.64.27.807337001` -> `4.70.28.852482159` | +356.3 KiB |
| apk | `com.google.android.dialer` | updated | `192.0.806919635` -> `204.0.852029473` | +1.34 MiB |
| apk | `com.mi.appfinder` | updated | `1.5.9` -> `1.5.11` | +1.27 MiB |
| apk | `com.mi.global.bbs` | updated | `5.4.23` -> `5.4.37` | +2.25 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.47` -> `13.33.48` | +80.0 KiB |
| apk | `com.miui.compass` | updated | `16.2.7.0` -> `16.2.8.0` | +16.0 KiB |
| apk | `com.miui.euicc` | updated | `4.0.7.1` -> `4.0.8.1` | 0 B |
| apk | `com.miui.huanji` | updated | `4.5.5.5` -> `4.5.6.2` | +393.3 KiB |
| apk | `com.miui.tsmclient` | updated | `25.05.27.1.g` -> `26.04.07.1.g` | +1.94 MiB |
| apk | `com.miui.videoplayer` | updated | `2025060106(MiVideo-GROM)` -> `2025060109(MiVideo-GROM)` | -4.07 MiB |
| apk | `com.miui.yellowpage` | updated | `23.0.260309` -> `23.0.260506` | -163.8 KiB |
| apk | `com.payjoy.access` | updated | `5.1.4.3` -> `5.2.9.0` | +12.8 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.250708` -> `2.0.250811` | +4.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.1.4` -> `G-17.1.8` | +208.2 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.90` -> `2.5.03` | -267 B |
| apk | `com.xiaomi.midrop` | updated | `3.47.09` -> `3.47.11` | -12 B |
| apk | `com.xiaomi.mipicks` | updated | `602-11.2.3.1` -> `602-12.4.5.1` | -810.0 KiB |
| apk | `android.auto_generated_characteristics_rro` | updated | `16` -> `16` | +157.5 KiB |
| apk | `com.android.camera` | updated | `6.4.000290.3` -> `6.4.000470.0` | +1.38 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `16` -> `16` | +8.1 KiB |
| apk | `com.android.chrome` | updated | `140.0.7339.207` -> `143.0.7499.192` | +5.09 MiB |
| apk | `com.android.deskclock` | updated | `17.45.0` -> `17.61.0` | +128.6 KiB |
| apk | `com.android.hotwordenrollment.okgoogle` | updated | `16` -> `16` | 0 B |
| apk | `com.android.hotwordenrollment.xgoogle` | updated | `16` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `16` | +111.9 KiB |
| apk | `com.android.phone.auto_generated_characteristics_rro` | updated | `16` -> `16` | +8.2 KiB |
| apk | `com.android.phone.overlay.miui` | updated | `16` -> `16` | 0 B |
| apk | `com.android.thememanager` | updated | `3.0.4.32-global` -> `3.0.5.14-global` | +1.48 MiB |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.android.updater` | updated | `9.1.7` -> `9.3.5` | +449.4 KiB |
| apk | `com.android.vending` | updated | `48.1.28-31 [0] [PR] 811267161` -> `50.1.33-29 [0] [PR] 867780628` | +5.63 MiB |
| apk | `com.bsp.catchlog` | updated | `1.3.7` -> `1.5.3` | +218.9 KiB |
| apk | `com.google.android.apps.docs` | updated | `2.25.380.0.all.alldpi` -> `2.26.027.4.all.alldpi` | +2.01 MiB |
| apk | `com.google.android.apps.photos` | updated | `7.47.0.810631069` -> `7.59.0.856624550` | +4.32 MiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.802985534` -> `1.0.833807547` | +610.2 KiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2025.08.06.791860033.0-release_gms` -> `2026.01.08.855751933.1-release_gms` | +1.87 MiB |
| apk | `com.google.android.apps.tachyon` | updated | `326.0.810633361.duo.android_20250922.02_p1` -> `342.0.855104646.duo.android_20260112.01_p0` | +3.49 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.32.800272665 (762847)` -> `1.36.834316632 (787857)` | +221.2 KiB |
| apk | `com.google.android.apps.youtube.music` | updated | `8.38.52` -> `9.03.52` | +1.22 MiB |
| apk | `com.google.android.configupdater` | updated | `16-13928101` -> `16-14848146` | -189.4 KiB |
| apk | `com.google.android.gm` | updated | `2025.09.22.811856720.Release` -> `2025.12.29.855765709.Release` | +881.9 KiB |
| apk | `com.google.android.gms` | updated | `25.38.30 (260400-807569344)` -> `26.04.38 (260400-867839860)` | +16.63 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `16.41.36.ve.arm64` -> `17.5.42.ve.arm64` | +1.48 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `16.0.5.804347959-release-arm64-v8a` -> `16.5.2.838613058-release-arm64-v8a` | -217.6 KiB |
| apk | `com.google.android.marvin.talkback` | updated | `16.1.0.808839780` -> `16.2.0.855052621` | +2.25 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-09-01S+` -> `2026-06-01S+` | +4.0 KiB |
| apk | `com.google.android.onetimeinitializer` | updated | `16-13928101` -> `16-14848146` | -12.5 KiB |
| apk | `com.google.android.overlay.gmsconfig.common` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.551000-stub` -> `1.2.558700-stub` | +162.0 KiB |
| apk | `com.google.android.trichromelibrary` | updated | `140.0.7339.207` -> `143.0.7499.192` | +4.08 MiB |
| apk | `com.google.android.videos` | updated | `4.39.3507.800854208.8-release` -> `4.39.3896.837424156.1-release` | +932.3 KiB |
| apk | `com.google.android.webview` | updated | `140.0.7339.207` -> `143.0.7499.192` | +628.3 KiB |
| apk | `com.google.android.youtube` | updated | `20.38.37` -> `21.03.36` | +2.15 MiB |
| apk | `com.google.mainline.adservices` | updated | `2025-09-01T+` -> `2026-06-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2025-09-01S+` -> `2026-06-01S+` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-250221` -> `V1-250228` | +329.0 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.68` -> `3.1.0.74` | +52.8 KiB |
| apk | `com.milink.service` | updated | `17.1.3.1.2602042107-global` -> `17.2.2.1.2604211938-global` | +466.2 KiB |
| apk | `com.miui.android.fashiongallery` | updated | `3.99.6` -> `4.7.1` | -3.99 MiB |
| apk | `com.miui.aod` | updated | `DEV-2327.0.0.1-03022115` -> `DEV-2338.0.0.1-05221956` | +64.0 KiB |
| apk | `com.miui.backup` | updated | `7.0.0.9-OS3` -> `7.1.0.6-OS3` | +238.0 KiB |
| apk | `com.miui.bugreport` | updated | `17.0.7.3` -> `17.0.7.30` | -2.52 MiB |
| apk | `com.miui.calculator` | updated | `16.2.2` -> `16.2.8` | 0 B |
| apk | `com.miui.cit` | updated | `1.6.2` -> `1.7.8` | -237.2 KiB |
| apk | `com.miui.cleaner` | updated | `1025.1.260302.release` -> `1034.1.260507.release` | -193.4 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.42.6` -> `1.12.1.6.42.9` | +268.0 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.6.90` -> `1.12.0.8.72` | +853.6 KiB |
| apk | `com.miui.core` | updated | `1.20.2.5-7` -> `1.20.2.5-8` | 0 B |
| apk | `com.miui.gallery` | updated | `4.3.1.6-global` -> `4.3.1.11-global` | +8.0 KiB |
| apk | `com.miui.home` | updated | `RELEASE-6.01.05.2258-03201802` -> `RELEASE-6.01.05.2412-06021643` | +92.0 KiB |
| apk | `com.miui.mediaeditor` | updated | `2.1.0.6-global` -> `2.3.0.8.3-global` | +15.34 MiB |
| apk | `com.miui.mediaviewer` | updated | `v2103260204(MediaViewer-Global-ROM)` -> `v2103260403(MediaViewer-Global-ROM)` | -3.4 KiB |
| apk | `com.miui.miservice` | updated | `17.0.0.0.gb` -> `17.0.0.2.gb` | +24.0 KiB |
| apk | `com.miui.mishare.connectivity` | updated | `4.11.2.global` -> `4.13.7.global` | +332.3 KiB |
| apk | `com.miui.misound` | updated | `15-3.2-3-20260312` -> `15-3.2-3-20260527` | +1020.1 KiB |
| apk | `com.miui.miwallpaper` | updated | `5.4.5-ALPHA-02251931` -> `5.5.4-ALPHA-05181757` | -6.62 MiB |
| apk | `com.miui.msa.global` | updated | `2026.02.26.00-release` -> `2026.03.25.00-release` | +396.0 KiB |
| apk | `com.miui.notes` | updated | `2.3.5.1` -> `2.4.0.9` | -1.73 MiB |
| apk | `com.miui.notification` | updated | `2.1.0.35.0` -> `2.1.1.54.0` | +72.9 KiB |
| apk | `com.miui.phrase` | updated | `4.7.4` -> `4.7.8` | +24.0 KiB |
| apk | `com.miui.player` | updated | `9.28.02.111719i` -> `9.37.04.052118i` | +3.74 MiB |
| apk | `com.miui.qr` | updated | `2025_11_04_10_42` -> `2026_03_25_11_11` | +8.0 KiB |
| apk | `com.miui.screenrecorder` | updated | `4.15.2.10.0` -> `4.15.3.0.0` | +56.1 KiB |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.6.2.11-02251424` -> `RELEASE-1.6.2.30-04281457` | -1.14 MiB |
| apk | `com.miui.securitycenter` | updated | `12.4.1-260309.1.1` -> `12.6.1-260422.1.1` | +608.9 KiB |
| apk | `com.miui.securitycore` | updated | `3.2.9-3-260224` -> `3.3.9-3-260514` | +348.8 KiB |
| apk | `com.miui.settings.rro.device.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.systemui.devices.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.miui.thirdappassistant` | updated | `5.6-global` -> `5.8-global` | -570.7 KiB |
| apk | `com.miui.touchassistant` | updated | `16.0.1.8.0` -> `16.0.1.9.0` | 0 B |
| apk | `com.miui.weather2` | updated | `G-17.0.3.19` -> `G-17.0.3.25` | +40.3 KiB |
| apk | `com.xiaomi.account` | updated | `R-25.10.23.03` -> `R-26.01.30.03` | +1.09 MiB |
| apk | `com.xiaomi.aiasst.vision` | updated | `5.10.1.60` -> `5.12.6.60` | +899.4 KiB |
| apk | `com.xiaomi.aicr` | updated | `3.16.6` -> `3.63.2` | -28.18 MiB |
| apk | `com.xiaomi.aiservice` | updated | `3.11.2_0b06116_260228_exp` -> `3.12.2_dd2be79_260427_exp` | +259.1 KiB |
| apk | `com.xiaomi.cameratools` | updated | `25.09.04.13.0` -> `25.11.27.11.0` | -1.4 KiB |
| apk | `com.xiaomi.continuity.sdkapp` | updated | `5.0.136.10.0625201` -> `5.1.135.10.1207192` | +311.0 KiB |
| apk | `com.xiaomi.discover` | updated | `25.3.2.863` -> `26.05.19.872` | +166.9 KiB |
| apk | `com.xiaomi.mi_connect_service` | updated | `5.1.143.10` -> `5.1.209.10` | +422.0 KiB |
| apk | `com.xiaomi.mirror` | updated | `17.00.72-25.12.04.global` -> `17.01.22-04.13.global` | +659.2 KiB |
| apk | `com.xiaomi.misettings` | updated | `16.3.260227.00` -> `16.3.260508.00` | +172.2 KiB |
| apk | `com.xiaomi.simactivate.service` | updated | `26.01.20-R` -> `26.03.13-R` | -1.88 MiB |
| apk | `com.xiaomi.trustservice` | updated | `1.2.250903` -> `1.2.251216` | -467 B |
| apk | `com.xiaomi.xmsf` | updated | `6.2.1-G` -> `6.2.42-G` | +1.15 MiB |
| apk | `com.xiaomi.xmsfkeeper` | updated | `1.0.7` -> `1.0.8` | +8 B |
| apk | `miui.systemui.plugin` | updated | `17.0.3.80.0` -> `17.1.5.51.0` | +1.65 MiB |
| apk | `android` | updated | `16` -> `16` | +161.6 KiB |
| apk | `com.android.apps.tag` | updated | `1.1` -> `1.1` | 0 B |
| apk | `com.android.bips` | updated | `16` -> `16` | -12.0 KiB |
| apk | `com.android.carrierdefaultapp` | updated | `16` -> `16` | 0 B |
| apk | `com.android.certinstaller` | updated | `16` -> `16` | 0 B |
| apk | `com.android.htmlviewer` | updated | `16` -> `16` | +1.22 MiB |
| apk | `com.android.keychain` | updated | `16` -> `16` | 0 B |
| apk | `com.android.mtp` | updated | `16` -> `16` | 0 B |
| ... | `... and 69 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+238 / -15 / 38 DT_NEEDED changed, 223 symbol ABI changed, 382 rebuilt)</summary>

- Added `system/system/bin/graphicsengine` (aarch64)
- Added `system/system/lib/android.hardware.thermal-V2-ndk.so` (arm)
- Added `system/system/lib/libandroid_log_sys.dylib.so` (arm)
- Added `system/system/lib/libanyhow.dylib.so` (arm)
- Added `system/system/lib/libbitflags.dylib.so` (arm)
- Added `system/system/lib/libbytes.dylib.so` (arm)
- Added `system/system/lib/libcesu8.dylib.so` (arm)
- Added `system/system/lib/libcfg_if.dylib.so` (arm)
- Added `system/system/lib/libcombine.dylib.so` (arm)
- Added `system/system/lib/libcutils_bindgen.dylib.so` (arm)
- Added `system/system/lib/libcxx.dylib.so` (arm)
- Added `system/system/lib/libdolbyproxyandroid.so` (arm)
- Added `system/system/lib/libdolbyui.so` (arm)
- Added `system/system/lib/libjni.dylib.so` (arm)
- Added `system/system/lib/libjni_sys.dylib.so` (arm)
- Added `system/system/lib/liblazy_static.dylib.so` (arm)
- Added `system/system/lib/liblibc.dylib.so` (arm)
- Added `system/system/lib/liblog_rust.dylib.so` (arm)
- Added `system/system/lib/libmemchr.dylib.so` (arm)
- Added `system/system/lib/libmemoffset.dylib.so` (arm)
- Added `system/system/lib/libnix.dylib.so` (arm)
- Added `system/system/lib/libonce_cell.dylib.so` (arm)
- Added `system/system/lib/librustutils.dylib.so` (arm)
- Added `system/system/lib/libserde.dylib.so` (arm)
- Added `system/system/lib/libstd.dylib.so` (arm)
- Added `system/system/lib/libsystem_properties_bindgen_sys.dylib.so` (arm)
- Added `system/system/lib/libthiserror.dylib.so` (arm)
- Added `system/system/lib/libxml_rust.dylib.so` (arm)
- Added `system/system/lib64/android.hardware.thermal-V2-ndk.so` (aarch64)
- Added `system/system/lib64/libatomic_rust.dylib.so` (aarch64)
- Added `system/system/lib64/libatrace_rust.dylib.so` (aarch64)
- Added `system/system/lib64/libatrace_tracing_subscriber.dylib.so` (aarch64)
- Added `system/system/lib64/libbinder_tokio_rs.dylib.so` (aarch64)
- Added `system/system/lib64/libbytemuck.dylib.so` (aarch64)
- Added `system/system/lib64/libbyteorder.dylib.so` (aarch64)
- Added `system/system/lib64/libcrc32fast.dylib.so` (aarch64)
- Added `system/system/lib64/libcrossbeam_deque.dylib.so` (aarch64)
- Added `system/system/lib64/libcrossbeam_epoch.dylib.so` (aarch64)
- Added `system/system/lib64/libcrossbeam_utils.dylib.so` (aarch64)
- Added `system/system/lib64/libcutils_trace_bindgen.dylib.so` (aarch64)
- Added `system/system/lib64/libdolbyproxyandroid.so` (aarch64)
- Added `system/system/lib64/libdolbyui.so` (aarch64)
- Added `system/system/lib64/libeither.dylib.so` (aarch64)
- Added `system/system/lib64/libequivalent.dylib.so` (aarch64)
- Added `system/system/lib64/libflate2.dylib.so` (aarch64)
- Added `system/system/lib64/libfoldhash.dylib.so` (aarch64)
- Added `system/system/lib64/libform_urlencoded.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures_channel.dylib.so` (aarch64)
- Added `system/system/lib64/libfutures_core.dylib.so` (aarch64)
- ... and 188 more added binaries in diff JSON
- Removed `product/lib/libc++.so` (arm)
- Removed `product/lib/libframesequence.so` (arm)
- Removed `product/lib/libgiftranscode.so` (arm)
- Removed `product/lib64/libc++.so` (aarch64)
- Removed `product/lib64/libframesequence.so` (aarch64)
- Removed `product/lib64/libgiftranscode.so` (aarch64)
- Removed `system_ext/lib/libbtAMapSDK_MAP_v10.so` (arm)
- Removed `system_ext/lib/libfsmgrimpl.so` (arm)
- Removed `system_ext/lib/libtouch_ll.so` (arm)
- Removed `system_ext/lib/libtouch_ll_share.so` (arm)
- Removed `system_ext/lib/vendor.mediatek.hardware.touchll@1.0.so` (arm)
- Removed `system_ext/lib64/libfsmgrimpl.so` (aarch64)
- Removed `system_ext/lib64/libtouch_ll.so` (aarch64)
- Removed `system_ext/lib64/libtouch_ll_share.so` (aarch64)
- Removed `system_ext/lib64/vendor.mediatek.hardware.touchll@1.0.so` (aarch64)
- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +libcom.xiaomi.ionutils.so; -libpiex.so
- Dependencies changed `system/system/bin/audioserver`: +libskuparser_cpp.so; -libxlog.so
- Dependencies changed `system/system/bin/keystore2`: +libmisight.so
- Dependencies changed `system/system/bin/lmkd`: +libskuparser_cpp.so
- Dependencies changed `system/system/bin/surfaceflinger`: +android.hardware.power-V6-ndk.so,android.hardware.power@1.0.so,android.hardware.power@1.2.so,android.hardware.power@1.3.so,libdolbyeffect.so,libdolbyui.so
- Dependencies changed `system/system/bin/tinycap`: +libcutils.so
- Dependencies changed `system/system/bin/tinyplay`: +libcutils.so
- Dependencies changed `system/system/lib/libandroid.so`: +libbase.so,libselinux.so
- Dependencies changed `system/system/lib/libaudioclient.so`: +libskuparser_cpp.so
- Dependencies changed `system/system/lib/libaudioflinger.so`: +libskuparser_cpp.so; -libxlog.so
- Dependencies changed `system/system/lib/libaudioflinger_fastpath.so`: +libbinder.so,libmisight.so,libskuparser_cpp.so
- Dependencies changed `system/system/lib/libstagefright.so`: +libskuparser_cpp.so
- Dependencies changed `system/system/lib64/libandroid.so`: +libbase.so,libselinux.so
- Dependencies changed `system/system/lib64/libaudioclient.so`: +libskuparser_cpp.so
- Dependencies changed `system/system/lib64/libaudioflinger.so`: +libskuparser_cpp.so; -libxlog.so
- Dependencies changed `system/system/lib64/libaudioflinger_fastpath.so`: +libbinder.so,libmisight.so,libskuparser_cpp.so
- Dependencies changed `system/system/lib64/libstagefright.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib/libcameradngimpl.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib/libjpeg-alpha.so`: +libcutils.so
- Dependencies changed `system_ext/lib/libmisurfaceflinger.so`: +android.hardware.thermal-V2-ndk.so
- Dependencies changed `system_ext/lib/libmiui_runtime.so`: +libEGL.so,libvulkan.so
- Dependencies changed `system_ext/lib/libmivideo.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib/libmivk.so`: +libgui.so,libui.so
- Dependencies changed `system_ext/lib/libmmperf.so`: +libbase.so,libbpf_minimal.so,libjsoncpp.so
- Dependencies changed `system_ext/lib/libsurfaceflinger.so`: +libdolbyeffect.so,libdolbyui.so
- Dependencies changed `system_ext/lib/libvppvideobox.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libaudioflingerimpl.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libcameradngimpl.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libjpeg-alpha.so`: +libcutils.so
- Dependencies changed `system_ext/lib64/libmisurfaceflinger.so`: +android.hardware.thermal-V2-ndk.so
- Dependencies changed `system_ext/lib64/libmiui_runtime.so`: +libEGL.so,libvulkan.so
- Dependencies changed `system_ext/lib64/libmivideo.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/lib64/libmivk.so`: +libgui.so,libui.so
- Dependencies changed `system_ext/lib64/libmmperf.so`: +libbase.so,libbpf_minimal.so,libjsoncpp.so
- Dependencies changed `system_ext/lib64/libsurfaceflinger.so`: +libdolbyeffect.so,libdolbyui.so
- Dependencies changed `system_ext/lib64/libugrab.so`: soname `none` -> `libugrab.so`
- Dependencies changed `system_ext/lib64/libvppvideobox.so`: +libskuparser_cpp.so
- Dependencies changed `system_ext/xbin/miuibooster`: -libprotobuf-cpp-full.so
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: -exports (1928): `_Z11CheckRawIFDjjj`, `_Z11RefSetArea8Phhjjjiii`, `_Z11ReportErrorPKcS0_`, `_Z11TagTypeSizej`, `_Z12CheckMainIFDjjj`, `_Z12CheckTagTypejjjtttt`, `_Z12RefCopyArea8PKhPhjjjiiiiii`, `_Z12RefCopyBytesPKvPvj` (+1920 more in diff JSON); +imports (2): `_ZN14IonBufferUtils13freeIonBufferEP12IonBufHandle`, `_ZN14IonBufferUtils17allocateIonBufferEP14IonBuffferInfoR12IonBufHandleb`; +exports (32): `_Z8getValueIiET_RKN8nlohmann16json_abi_v3_11_210basic_jsonINSt3__13mapENS4_6vectorENS4_12basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEEblmdSA_NS2_14adl_serializerENS6_IhNSA_IhEEEEEESC_S0_`, `_ZGVN5WmKey22KEY_VIEW_GAINMAP_VALUEE`, `_ZGVN5WmKey26KEY_VIEW_SHADER_TITLE_MODEE`, `_ZN10FontDrawerD1Ev`, `_ZN10FontDrawerD2Ev`, `_ZN10SkRawCodec14MakeFromStreamENSt3__110unique_ptrI8SkStreamNS0_14default_deleteIS2_EEEEPN7SkCodec6ResultE`, `_ZN11StringUtils7toUpperERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE`, `_ZN12PendantGroup18findGainmapPendantERNSt3__16vectorIP7PendantNS0_9allocatorIS3_EEEE` (+24 more in diff JSON); -imports (17): `_ZN4piex19GetPreviewImageDataEPNS_15StreamInterfaceEPNS_16PreviewImageDataEPNS_22image_type_recognition13RawImageTypesE`, `_ZN4piex5IsRawEPNS_15StreamInterfaceE`, `_ZTVN10__cxxabiv121__vmi_class_type_infoE`, `__dynamic_cast`, `android_set_abort_message`, `clock_gettime`, `compress2`, `gettimeofday` (+9 more in diff JSON)
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (175): `_ZGVZN7android17AodOverrideHelper11getInstanceEvE9gInstance`, `_ZGVZN7android17compositionengine19AodOverrideCEHelper11getInstanceEvE9gInstance`, `_ZN7android10CacheEntryC1ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC1ERKS0_`, `_ZN7android10CacheEntryC1Ev`, `_ZN7android10CacheEntryC2ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC2ERKS0_`, `_ZN7android10CacheEntryC2Ev` (+167 more in diff JSON); +imports (42): `AHardwareBuffer_getNativeHandle`, `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_new`, `AIBinder_associateClass` (+34 more in diff JSON); +exports (312): `LZ4_attach_dictionary`, `LZ4_compress`, `LZ4_compressBound`, `LZ4_compress_continue`, `LZ4_compress_default`, `LZ4_compress_destSize`, `LZ4_compress_fast`, `LZ4_compress_fast_continue` (+304 more in diff JSON); -imports (31): `_ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`, `_ZNKSt3__14__fs10filesystem4path10__filenameEv`, `_ZNKSt3__14__fs10filesystem4path11__extensionEv`, `_ZNKSt3__14__fs10filesystem4path13__parent_pathEv`, `_ZNKSt3__14__fs10filesystem4path16__root_directoryEv`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE`, `_ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`, `_ZNSt3__14__fs10filesystem20__create_directoriesERKNS1_4pathEPNS_10error_codeE` (+23 more in diff JSON)
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (174): `_ZGVZN7android17AodOverrideHelper11getInstanceEvE9gInstance`, `_ZGVZN7android17compositionengine19AodOverrideCEHelper11getInstanceEvE9gInstance`, `_ZN7android10CacheEntryC1ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC1ERKS0_`, `_ZN7android10CacheEntryC1Ev`, `_ZN7android10CacheEntryC2ERKNSt3__110shared_ptrINS_4BlobEEES6_`, `_ZN7android10CacheEntryC2ERKS0_`, `_ZN7android10CacheEntryC2Ev` (+166 more in diff JSON); +imports (42): `AHardwareBuffer_getNativeHandle`, `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_new`, `AIBinder_associateClass` (+34 more in diff JSON); +exports (312): `LZ4_attach_dictionary`, `LZ4_compress`, `LZ4_compressBound`, `LZ4_compress_continue`, `LZ4_compress_default`, `LZ4_compress_destSize`, `LZ4_compress_fast`, `LZ4_compress_fast_continue` (+304 more in diff JSON); -imports (31): `_ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`, `_ZNKSt3__14__fs10filesystem4path10__filenameEv`, `_ZNKSt3__14__fs10filesystem4path11__extensionEv`, `_ZNKSt3__14__fs10filesystem4path13__parent_pathEv`, `_ZNKSt3__14__fs10filesystem4path16__root_directoryEv`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE`, `_ZNSt3__14__fs10filesystem12__remove_allERKNS1_4pathEPNS_10error_codeE`, `_ZNSt3__14__fs10filesystem20__create_directoriesERKNS1_4pathEPNS_10error_codeE` (+23 more in diff JSON)
- Symbols changed `system_ext/lib/libmivk.so`: -exports (15): `_ZN12SRTypeConfig9getSRTypeEv`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule22PostVkCreateRenderPassEP10VkDevice_TPK22VkRenderPassCreateInfoPK21VkAllocationCallbacksPy8VkResult`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule23PreVkCmdBeginRenderPassEP17VkCommandBuffer_TPK21VkRenderPassBeginInfo17VkSubpassContents`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule19PostVkCmdSetScissorEP17VkCommandBuffer_TjjPK8VkRect2D`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule20PostVkCmdSetViewportEP17VkCommandBuffer_TjjPK10VkViewport`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMISRModule31CreateCommandBufferAndBeginInfoEv`, `_ZN6vulkan4mivk3app6module4FSR123createEASUDescriptorSetEy`, `_ZN6vulkan4mivk3app6module4FSR123createRCASDescriptorSetEy` (+7 more in diff JSON); +imports (119): `ANativeWindowBuffer_getHardwareBuffer`, `_ZN4Json5ValueixEi`, `_ZN7android16BLASTBufferQueue6updateERKNS_2spINS_14SurfaceControlEEEjji`, `_ZN7android16BLASTBufferQueueC1ERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEb`, `_ZN7android16ProducerListenerD0Ev`, `_ZN7android16ProducerListenerD1Ev`, `_ZN7android17IProducerListener10descriptorE`, `_ZN7android17IProducerListenerC2Ev` (+111 more in diff JSON); +exports (3135): `ShCompile`, `ShConstructCompiler`, `ShConstructLinker`, `ShConstructUniformMap`, `ShDestruct`, `ShExcludeAttributes`, `ShFinalize`, `ShGetExecutable` (+3127 more in diff JSON)
- Symbols changed `system_ext/lib64/libmivk.so`: -exports (9): `_ZN12SRTypeConfig9getSRTypeEv`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule22PostVkCreateRenderPassEP10VkDevice_TPK22VkRenderPassCreateInfoPK21VkAllocationCallbacksPP14VkRenderPass_T8VkResult`, `_ZN6vulkan4mivk3app6module18MiVkAntutuSDModule23PreVkCmdBeginRenderPassEP17VkCommandBuffer_TPK21VkRenderPassBeginInfo17VkSubpassContents`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule19PostVkCmdSetScissorEP17VkCommandBuffer_TjjPK8VkRect2D`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMIFIModule20PostVkCmdSetViewportEP17VkCommandBuffer_TjjPK10VkViewport`, `_ZN6vulkan4mivk3app6module22MiVkStarRailMISRModule31CreateCommandBufferAndBeginInfoEv`, `_ZN6vulkan4mivk3app6module4FSR123createEASUDescriptorSetEP13VkImageView_T`, `_ZN6vulkan4mivk3app6module4FSR123createRCASDescriptorSetEP13VkImageView_T` (+1 more in diff JSON); +imports (119): `ANativeWindowBuffer_getHardwareBuffer`, `_ZN4Json5ValueixEi`, `_ZN7android16BLASTBufferQueue6updateERKNS_2spINS_14SurfaceControlEEEjji`, `_ZN7android16BLASTBufferQueueC1ERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEb`, `_ZN7android16ProducerListenerD0Ev`, `_ZN7android16ProducerListenerD1Ev`, `_ZN7android17IProducerListener10descriptorE`, `_ZN7android17IProducerListenerC2Ev` (+111 more in diff JSON); +exports (2955): `ShCompile`, `ShConstructCompiler`, `ShConstructLinker`, `ShConstructUniformMap`, `ShDestruct`, `ShExcludeAttributes`, `ShFinalize`, `ShGetExecutable` (+2947 more in diff JSON)
- Symbols changed `system_ext/lib64/miui.mqsas.native-cpp.so`: -exports (75): `_ZN4miui5mqsas11BpMQSNative12getPSISockFdEPN7android2os20ParcelFileDescriptorE`, `_ZN4miui5mqsas11BpMQSNative17connectPSIMonitorERKN7android8String16EPNS2_2os20ParcelFileDescriptorE`, `_ZN4miui5mqsas11BpMQSNative20addPSITriggerCommandEiRKN7android8String16ES5_`, `_ZN4miui5mqsas11BpMQSNative25registerTcpStatusListenerEiRKN7android2spINS0_18ITcpStatusListenerEEE`, `_ZN4miui5mqsas11BpMQSNative27unregisterTcpStatusListenerEiRKN7android2spINS0_18ITcpStatusListenerEEE`, `_ZN4miui5mqsas11BpMQSNative29registerCnssStatisticListenerERKN7android2spINS0_22ICnssStatisticListenerEEE`, `_ZN4miui5mqsas11BpMQSNative31unregisterCnssStatisticListenerERKN7android2spINS0_22ICnssStatisticListenerEEE`, `_ZN4miui5mqsas18ITcpStatusListener10descriptorE` (+67 more in diff JSON); -imports (3): `_ZN7android10IInterface8asBinderERKNS_2spIS0_EE`, `_ZN7android6Parcel17writeStrongBinderERKNS_2spINS_7IBinderEEE`, `_ZNK7android6Parcel16readStrongBinderEPNS_2spINS_7IBinderEEE`
- Symbols changed `system_ext/lib64/libugrab.so`: -exports (34): `_ZNKSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE4findIS7_EENS_21__hash_const_iteratorIPNS_11__hash_nodeISA_PvEEEERKT_`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJRKS7_EEENSP_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISA_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE4findIS7_EENS_15__hash_iteratorIPNS_11__hash_nodeISA_PvEEEERKT_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE5eraseENS_21__hash_const_iteratorIPNS_11__hash_nodeISA_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE6rehashEm`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE6removeENS_21__hash_const_iteratorIPNS_11__hash_nodeISA_PvEEEE`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN15ArgumentsParser10OptionInfoEEENS_22__unordered_map_hasherIS7_SA_NS_4hashIS7_EELb1EEENS_21__unordered_map_equalIS7_SA_NS_8equal_toIS7_EELb1EEENS5_ISA_EEE8__rehashEm` (+26 more in diff JSON); +imports (14): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__119basic_istringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__119basic_istringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+6 more in diff JSON); +exports (1): `_ZNSt3__119piecewise_constructE`; -imports (27): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_` (+19 more in diff JSON)
- Symbols changed `system_ext/lib/libmmperf.so`: -exports (3): `_Z12enableMmPerfbi`, `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`, `_ZTV10map_structIj6rcinfoE`; +imports (37): `_ZN4Json15parseFromStreamERKNS_10CharReader7FactoryERNSt3__113basic_istreamIcNS4_11char_traitsIcEEEEPNS_5ValueEPNS4_12basic_stringIcS7_NS4_9allocatorIcEEEE`, `_ZN4Json17CharReaderBuilderC1Ev`, `_ZN4Json17CharReaderBuilderD1Ev`, `_ZN4Json17CharReaderBuilderixERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN4Json17ValueIteratorBase9incrementEv`, `_ZN4Json5Value3endEv`, `_ZN4Json5Value5beginEv`, `_ZN4Json5ValueC1ENS_9ValueTypeE` (+29 more in diff JSON); +exports (10): `_Z10mmstatDumpP7__sFILEb`, `_Z12enableMmPerfbiPKc`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIi18mmstat_lite_resultEENS_22__unordered_map_hasherIiS3_NS_4hashIiEENS_8equal_toIiEELb1EEENS_21__unordered_map_equalIiS3_S8_S6_Lb1EEENS_9allocatorIS3_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIi18mmstat_lite_resultEENS_22__unordered_map_hasherIiS3_NS_4hashIiEENS_8equal_toIiEELb1EEENS_21__unordered_map_equalIiS3_S8_S6_Lb1EEENS_9allocatorIS3_EEE25__emplace_unique_key_argsIiJRKNS_21piecewise_construct_tENS_5tupleIJOiEEENSJ_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeIS3_PvEEEEbEERKT_DpOT0_`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIjNS_13unordered_mapIi18mmstat_lite_resultNS_4hashIiEENS_8equal_toIiEENS_9allocatorINS_4pairIKiS3_EEEEEEEENS_22__unordered_map_hasherIjSE_NS4_IjEENS6_IjEELb1EEENS_21__unordered_map_equalIjSE_SH_SG_Lb1EEENS8_ISE_EEE11__do_rehashILb1EEEvj`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeIjNS_13unordered_mapIi18mmstat_lite_resultNS_4hashIiEENS_8equal_toIiEENS_9allocatorINS_4pairIKiS3_EEEEEEEENS_22__unordered_map_hasherIjSE_NS4_IjEENS6_IjEELb1EEENS_21__unordered_map_equalIjSE_SH_SG_Lb1EEENS8_ISE_EEE25__emplace_unique_key_argsIjJRKNS_21piecewise_construct_tENS_5tupleIJRKjEEENSR_IJEEEEEENS9_INS_15__hash_iteratorIPNS_11__hash_nodeISE_PvEEEEbEERKT_DpOT0_`, `_ZTV10map_structIi6acinfoE` (+2 more in diff JSON)
- Symbols changed `system_ext/lib64/libmmperf.so`: -exports (3): `_Z12enableMmPerfbi`, `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`, `_ZTV10map_structIj6rcinfoE`; +imports (37): `_ZN4Json15parseFromStreamERKNS_10CharReader7FactoryERNSt3__113basic_istreamIcNS4_11char_traitsIcEEEEPNS_5ValueEPNS4_12basic_stringIcS7_NS4_9allocatorIcEEEE`, `_ZN4Json17CharReaderBuilderC1Ev`, `_ZN4Json17CharReaderBuilderD1Ev`, `_ZN4Json17CharReaderBuilderixERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN4Json17ValueIteratorBase9incrementEv`, `_ZN4Json5Value3endEv`, `_ZN4Json5Value5beginEv`, `_ZN4Json5ValueC1ENS_9ValueTypeE` (+29 more in diff JSON); +exports (6): `_Z10mmstatDumpP7__sFILEb`, `_Z12enableMmPerfbiPKc`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZTV10map_structIi6acinfoE`, `_ZTV10map_structIiiE`, `_ZTV7bpf_obj`
- Symbols changed `system_ext/lib64/libcammsger.so`: -exports (11): `_ZN12intent_aware8cammsger11camOptMsger13checkAdrcInfoEPKN7android7camera321camera_capture_resultE`, `_ZN12intent_aware8cammsger11camOptMsger14reportAdrcInfoEv`, `_ZN12intent_aware8cammsger11camOptMsger18reportExposureTimeENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEl`, `_ZN12intent_aware8cammsger11camOptMsger18reportLuxIndexInfoEv`, `_ZN12intent_aware8cammsger5utils11getPlatformEv`, `_ZN12intent_aware8cammsger5utils21getVideoHdrConfigNameEv`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN12intent_aware8cammsger16ExposureTimeInfoEEENS_22__unordered_map_hasherIS7_SB_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_SB_SG_SE_Lb1EEENS5_ISB_EEE11__do_rehashILb1EEEvm`, `_ZNSt3__112__hash_tableINS_17__hash_value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN12intent_aware8cammsger16ExposureTimeInfoEEENS_22__unordered_map_hasherIS7_SB_NS_4hashIS7_EENS_8equal_toIS7_EELb1EEENS_21__unordered_map_equalIS7_SB_SG_SE_Lb1EEENS5_ISB_EEE25__emplace_unique_key_argsIS7_JRKNS_21piecewise_construct_tENS_5tupleIJRKS7_EEENSQ_IJEEEEEENS_4pairINS_15__hash_iteratorIPNS_11__hash_nodeISB_PvEEEEbEERKT_DpOT0_` (+3 more in diff JSON); +imports (24): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEf`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEl`, `_ZNSt3__115__thread_structC1Ev`, `_ZNSt3__115__thread_structD1Ev`, `_ZNSt3__118condition_variable10notify_oneEv`, `_ZNSt3__118condition_variableD1Ev`, `_ZNSt3__119__shared_mutex_base11lock_sharedEv` (+16 more in diff JSON); +exports (124): `_ZGVZN12intent_aware8cammsger4Loop11getInstanceEvE8instance`, `_ZN12intent_aware8cammsger11camOptMsger13handleMessageERNSt3__110shared_ptrINS0_7MessageEEE`, `_ZN12intent_aware8cammsger11camOptMsger14detectAdrcInfoEPKN7android7camera321camera_capture_resultE`, `_ZN12intent_aware8cammsger11camOptMsger16reportSdkRequestEPN7android7camera322camera_capture_requestE`, `_ZN12intent_aware8cammsger11camOptMsger17regAdrcReportFuncEv`, `_ZN12intent_aware8cammsger11camOptMsger18isSkipOutputStreamERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEij`, `_ZN12intent_aware8cammsger11camOptMsger21regLuxIndexReportFuncEv`, `_ZN12intent_aware8cammsger11camOptMsger23regPreviewFpsReportFuncEv` (+116 more in diff JSON)
- Symbols changed `system_ext/lib64/libcameraimpl.so`: -exports (1): `_ZN9CameraOpt18notifyCameraStatusERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_iibi`; +imports (34): `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE4readEPcl`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE` (+26 more in diff JSON); +exports (105): `_ZN10CameraImpl10getRFIInfoERN7android7String8E`, `_ZN10CameraImpl11updateTopIdERN7android14CameraMetadataE`, `_ZN10CameraImpl13cameraoptInitEv`, `_ZN10CameraImpl13getStreamSizeEv`, `_ZN10CameraImpl13isMultiCameraEi`, `_ZN10CameraImpl14hookModuleExitEv`, `_ZN10CameraImpl14hookModuleInitEv`, `_ZN10CameraImpl15initMultiCameraEjRNSt3__16vectorINS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEENS5_IS7_EEEE` (+97 more in diff JSON)
- Symbols changed `system_ext/lib/libcameraimpl.so`: -exports (1): `_ZN9CameraOpt18notifyCameraStatusERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_iibi`; +imports (33): `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEjc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE4readEPci`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE5seekgExNS_8ios_base7seekdirE` (+25 more in diff JSON); +exports (167): `_ZN10CameraImpl10getRFIInfoERN7android7String8E`, `_ZN10CameraImpl11updateTopIdERN7android14CameraMetadataE`, `_ZN10CameraImpl13cameraoptInitEv`, `_ZN10CameraImpl13getStreamSizeEv`, `_ZN10CameraImpl13isMultiCameraEi`, `_ZN10CameraImpl14hookModuleExitEv`, `_ZN10CameraImpl14hookModuleInitEv`, `_ZN10CameraImpl15initMultiCameraEjRNSt3__16vectorINS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEENS5_IS7_EEEE` (+159 more in diff JSON)
- Symbols changed `system/system/lib64/libvulkan.so`: +imports (31): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE7getlineEPclc` (+23 more in diff JSON); +exports (4): `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_13basic_istreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_14basic_iostreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE16_NS_13basic_ostreamIcS2_EE`, `_ZTVNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE`
- Symbols changed `system/system/lib/libvulkan.so`: +imports (30): `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE7getlineEPcic` (+22 more in diff JSON); +exports (5): `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_13basic_istreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE0_NS_14basic_iostreamIcS2_EE`, `_ZTCNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE8_NS_13basic_ostreamIcS2_EE`, `_ZTTNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE`, `_ZTVNSt3__113basic_fstreamIcNS_11char_traitsIcEEEE`
- Symbols changed `system_ext/lib/libaigraphicengine.so`: -exports (17): `_ZN12AIInferrator10InferrenceEv`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP7AIImageSA_`, `_ZN12AIInferratorC1Ev`, `_ZN12AIInferratorC2Ev`, `_ZN14AIGraphicImageC1EP15GraphicRenderer`, `_ZN14AIGraphicImageC2EP15GraphicRenderer`, `_ZN15AIGraphicEngineC1Ev`, `_ZN15AIGraphicEngineC2Ev` (+9 more in diff JSON); +imports (8): `AHardwareBuffer_getNativeHandle`, `glClientWaitSync`, `glDeleteSync`, `glDisable`, `glFenceSync`, `glScissor`, `glUniform1f`, `ioctl`; +exports (22): `_ZN12AIInferrator10InferrenceEP14AIGraphicImageS1_`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP14AIGraphicImageSA_`, `_ZN12AIInferratorC1Ejj`, `_ZN12AIInferratorC2Ejj`, `_ZN14AIGraphicImageC1EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN14AIGraphicImageC2EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN15AIGraphicEngineC1ER16EngineCreateInfo`, `_ZN15AIGraphicEngineC2ER16EngineCreateInfo` (+14 more in diff JSON); -imports (8): `DmabufHeapAlloc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEPKv`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEi`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEj`, `close`, `mmap`, `munmap`, `strerror`
- Symbols changed `system_ext/lib64/libaigraphicengine.so`: -exports (17): `_ZN12AIInferrator10InferrenceEv`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP7AIImageSA_`, `_ZN12AIInferratorC1Ev`, `_ZN12AIInferratorC2Ev`, `_ZN14AIGraphicImageC1EP15GraphicRenderer`, `_ZN14AIGraphicImageC2EP15GraphicRenderer`, `_ZN15AIGraphicEngineC1Ev`, `_ZN15AIGraphicEngineC2Ev` (+9 more in diff JSON); +imports (8): `AHardwareBuffer_getNativeHandle`, `glClientWaitSync`, `glDeleteSync`, `glDisable`, `glFenceSync`, `glScissor`, `glUniform1f`, `ioctl`; +exports (22): `_ZN12AIInferrator10InferrenceEP14AIGraphicImageS1_`, `_ZN12AIInferrator9LoadModelEP13AAssetManagerNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEP14AIGraphicImageSA_`, `_ZN12AIInferratorC1Ejj`, `_ZN12AIInferratorC2Ejj`, `_ZN14AIGraphicImageC1EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN14AIGraphicImageC2EP15GraphicRendererP19AndroidMemoryHelper`, `_ZN15AIGraphicEngineC1ER16EngineCreateInfo`, `_ZN15AIGraphicEngineC2ER16EngineCreateInfo` (+14 more in diff JSON); -imports (8): `DmabufHeapAlloc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEPKv`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEi`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEm`, `close`, `mmap`, `munmap`, `strerror`
- Symbols changed `system/system/lib/libaudioflinger_fastpath.so`: +imports (24): `_ZN7android21defaultServiceManagerEv`, `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`, `_ZN7android6ParcelC1Ev`, `_ZN7android6ParcelD1Ev`, `_ZN7android7MiEvent6reportEv`, `_ZN7android7MiEventC1Ej`, `_ZN7android7MiEventD1Ev`, `_ZN7android8String16C1EPKc` (+16 more in diff JSON); +exports (9): `_ZN7android12PerfNotifier10mLastValueE`, `_ZN7android12PerfNotifier12mIsNotifyingE`, `_ZN7android12PerfNotifier17checkIfNeedReportERxNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEES8_`, `_ZN7android12PerfNotifier17getReportIntervalENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android12PerfNotifier19getCurrentTimestampEv`, `_ZN7android12PerfNotifier20CRIT_REPORT_INTERVALE`, `_ZN7android12PerfNotifier20WARN_REPORT_INTERVALE`, `_ZN7android12PerfNotifier6mMutexE` (+1 more in diff JSON)
- Symbols changed `system/system/lib64/libaudioflinger_fastpath.so`: +imports (24): `_ZN7android21defaultServiceManagerEv`, `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`, `_ZN7android6ParcelC1Ev`, `_ZN7android6ParcelD1Ev`, `_ZN7android7MiEvent6reportEv`, `_ZN7android7MiEventC1Ej`, `_ZN7android7MiEventD1Ev`, `_ZN7android8String16C1EPKc` (+16 more in diff JSON); +exports (9): `_ZN7android12PerfNotifier10mLastValueE`, `_ZN7android12PerfNotifier12mIsNotifyingE`, `_ZN7android12PerfNotifier17checkIfNeedReportERxNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEES8_`, `_ZN7android12PerfNotifier17getReportIntervalENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android12PerfNotifier19getCurrentTimestampEv`, `_ZN7android12PerfNotifier20CRIT_REPORT_INTERVALE`, `_ZN7android12PerfNotifier20WARN_REPORT_INTERVALE`, `_ZN7android12PerfNotifier6mMutexE` (+1 more in diff JSON)
- Symbols changed `system/system/lib/libandroid_runtime.so`: +imports (23): `_ZN7android21SurfaceComposerClient11Transaction13setSightStateERKNS_2spINS_14SurfaceControlEEEij`, `_ZN7android21SurfaceComposerClient11Transaction16setPerfFrameDataExxxx`, `_ZN7android21SurfaceComposerClient11Transaction19setLimitedFrameRateERKNS_2spINS_7IBinderEEEf`, `_ZN7android21SurfaceComposerClient21isWallPaperAnimEnableEv`, `_ZN7android21SurfaceComposerClient23addSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient23getWallpaperAnimProcessEv`, `_ZN7android21SurfaceComposerClient26removeSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEERKNS9_20SamplingListenerArgsE` (+15 more in diff JSON); +exports (5): `_ZN3ufw14setThreadGroupEii`, `_ZN7android11BnInterfaceINS_3gui21ISightMonitorListenerEE10onAsBinderEv`, `_ZN7android18remotedisplay_implENS_2spINS_15IServiceManagerEEEPKcS4_NS0_INS_20IRemoteDisplayClientEEE`, `_ZN7android42register_android_view_SightMonitorListenerEP7_JNIEnv`, `_ZNK7android16MessageQueueBaseINS_17BackendTypesStore24AidlMQDescriptorShimTypeEaLNS_8hardware8MQFlavorE1EE9beginReadEjPNS5_14MemTransactionE`; -imports (1): `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`
- Symbols changed `system/system/lib64/libandroid_runtime.so`: +imports (23): `_ZN7android21SurfaceComposerClient11Transaction13setSightStateERKNS_2spINS_14SurfaceControlEEEij`, `_ZN7android21SurfaceComposerClient11Transaction16setPerfFrameDataEllll`, `_ZN7android21SurfaceComposerClient11Transaction19setLimitedFrameRateERKNS_2spINS_7IBinderEEEf`, `_ZN7android21SurfaceComposerClient21isWallPaperAnimEnableEv`, `_ZN7android21SurfaceComposerClient23addSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient23getWallpaperAnimProcessEv`, `_ZN7android21SurfaceComposerClient26removeSightMonitorListenerERKNS_2spINS_3gui21ISightMonitorListenerEEE`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEERKNS9_20SamplingListenerArgsE` (+15 more in diff JSON); +exports (3): `_ZN3ufw14setThreadGroupEii`, `_ZN7android18remotedisplay_implENS_2spINS_15IServiceManagerEEEPKcS4_NS0_INS_20IRemoteDisplayClientEEE`, `_ZN7android42register_android_view_SightMonitorListenerEP7_JNIEnv`; -imports (1): `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`
- Symbols changed `system_ext/lib64/libstagefright_wfd_mtk.so`: +imports (22): `_ZN7android12uptimeMillisEv`, `_ZN7android21SurfaceComposerClient15getDisplayStateERKNS_2spINS_7IBinderEEEPNS_2ui12DisplayStateE`, `_ZN7android21SurfaceComposerClient20getActiveDisplayModeERKNS_2spINS_7IBinderEEEPNS_2ui11DisplayModeE`, `_ZN7android21SurfaceComposerClient21getPhysicalDisplayIdsEv`, `_ZN7android21SurfaceComposerClient23getPhysicalDisplayTokenENS_17PhysicalDisplayIdE`, `__memcpy_chk`, `__open_2`, `__strcat_chk` (+14 more in diff JSON); +exports (104): `_ZN7android11UibcHandler14getUibcEnabledEv`, `_ZN7android11UibcHandler14run_consol_cmdEPc`, `_ZN7android11UibcHandler14setUibcEnabledEb`, `_ZN7android11UibcHandler15isHidcSupportedEii`, `_ZN7android11UibcHandler15isUibcSupportedEv`, `_ZN7android11UibcHandler16setWFDResolutionEiii`, `_ZN7android11UibcHandler18isGenericSupportedEi`, `_ZN7android11UibcHandler20getLocalCapabilitiesEv` (+96 more in diff JSON)
- Symbols changed `system_ext/lib/libstagefright_wfd_mtk.so`: +imports (21): `_ZN7android12uptimeMillisEv`, `_ZN7android21SurfaceComposerClient15getDisplayStateERKNS_2spINS_7IBinderEEEPNS_2ui12DisplayStateE`, `_ZN7android21SurfaceComposerClient20getActiveDisplayModeERKNS_2spINS_7IBinderEEEPNS_2ui11DisplayModeE`, `_ZN7android21SurfaceComposerClient21getPhysicalDisplayIdsEv`, `_ZN7android21SurfaceComposerClient23getPhysicalDisplayTokenENS_17PhysicalDisplayIdE`, `__memcpy_chk`, `__open_2`, `__strcat_chk` (+13 more in diff JSON); +exports (105): `_ZN7android11UibcHandler14getUibcEnabledEv`, `_ZN7android11UibcHandler14run_consol_cmdEPc`, `_ZN7android11UibcHandler14setUibcEnabledEb`, `_ZN7android11UibcHandler15isHidcSupportedEii`, `_ZN7android11UibcHandler15isUibcSupportedEv`, `_ZN7android11UibcHandler16setWFDResolutionEiii`, `_ZN7android11UibcHandler18isGenericSupportedEi`, `_ZN7android11UibcHandler20getLocalCapabilitiesEv` (+97 more in diff JSON)
- Symbols changed `system_ext/lib/libmisurfaceflinger.so`: -exports (3): `_ZN7android20MiSurfaceFlingerImpl15updateLayerTypeEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl19registerLayerTraverEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl21deregisterLayerTraverEPNS_5LayerE`; +imports (17): `_ZN16tracing_perfetto10traceBeginEyPKc`, `_ZN16tracing_perfetto12traceCounterEyPKcx`, `_ZN16tracing_perfetto14traceCounter32EyPKci`, `_ZN16tracing_perfetto16traceFormatBeginEyPKcz`, `_ZN16tracing_perfetto18traceFormatInstantEyPKcz`, `_ZN16tracing_perfetto8traceEndEy`, `_ZN7android15FrameMasterIntf20notifyScreenSettingsEiii`, `_ZN7android18SightFlashReporter18dispatchSightFlashEii` (+9 more in diff JSON); +exports (76): `_ZGVN4aidl7android8hardware7thermal23IThermalChangedCallback4hashE`, `_ZGVN4aidl7android8hardware7thermal29ICoolingDeviceChangedCallback4hashE`, `_ZGVN4aidl7android8hardware7thermal8IThermal4hashE`, `_ZN4aidl7android8hardware7thermal23IThermalChangedCallback4hashE`, `_ZN4aidl7android8hardware7thermal29ICoolingDeviceChangedCallback4hashE`, `_ZN4aidl7android8hardware7thermal8IThermal4hashE`, `_ZN7android20MiSurfaceFlingerImpl13addTraceFenceERKNS_2spINS_5FenceEEExyRKNSt3__112basic_stringIcNS6_11char_traitsIcEENS6_9allocatorIcEEEE`, `_ZN7android20MiSurfaceFlingerImpl15adjustNewModeIdERKNS_3ftl8OptionalINS_9scheduler13FrameRateModeEEENSt3__110shared_ptrIKNS_11DisplayModeEEERKNS_2spINS_13DisplayDeviceEEE` (+68 more in diff JSON); -imports (2): `_ZNK7android7RefBase14getStrongCountEv`, `strncmp`
- Symbols changed `system_ext/lib64/libmisurfaceflinger.so`: -exports (3): `_ZN7android20MiSurfaceFlingerImpl15updateLayerTypeEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl19registerLayerTraverEPNS_5LayerE`, `_ZN7android20MiSurfaceFlingerImpl21deregisterLayerTraverEPNS_5LayerE`; +imports (17): `_ZN16tracing_perfetto10traceBeginEmPKc`, `_ZN16tracing_perfetto12traceCounterEmPKcl`, `_ZN16tracing_perfetto14traceCounter32EmPKci`, `_ZN16tracing_perfetto16traceFormatBeginEmPKcz`, `_ZN16tracing_perfetto18traceFormatInstantEmPKcz`, `_ZN16tracing_perfetto8traceEndEm`, `_ZN7android15FrameMasterIntf20notifyScreenSettingsEiii`, `_ZN7android18SightFlashReporter18dispatchSightFlashEii` (+9 more in diff JSON); +exports (62): `_ZGVN4aidl7android8hardware7thermal23IThermalChangedCallback4hashE`, `_ZGVN4aidl7android8hardware7thermal29ICoolingDeviceChangedCallback4hashE`, `_ZGVN4aidl7android8hardware7thermal8IThermal4hashE`, `_ZN4aidl7android8hardware7thermal23IThermalChangedCallback4hashE`, `_ZN4aidl7android8hardware7thermal29ICoolingDeviceChangedCallback4hashE`, `_ZN4aidl7android8hardware7thermal8IThermal4hashE`, `_ZN7android20MiSurfaceFlingerImpl13addTraceFenceERKNS_2spINS_5FenceEEElmRKNSt3__112basic_stringIcNS6_11char_traitsIcEENS6_9allocatorIcEEEE`, `_ZN7android20MiSurfaceFlingerImpl15adjustNewModeIdERKNS_3ftl8OptionalINS_9scheduler13FrameRateModeEEENSt3__110shared_ptrIKNS_11DisplayModeEEERKNS_2spINS_13DisplayDeviceEEE` (+54 more in diff JSON); -imports (2): `_ZNK7android7RefBase14getStrongCountEv`, `strncmp`
- Symbols changed `system/system/lib/libdng_sdk.so`: -exports (11): `_ZN15dng_md5_printer7ProcessEPKvj`, `_ZN16dng_image_writer20WriteDNGWithMetadataER8dng_hostR10dng_streamRK12dng_negativeRK12dng_metadataPK16dng_preview_listjbbPK9dng_imagePK26dng_lossy_compressed_image`, `_ZN16dng_image_writer20WriteTIFFWithProfileER8dng_hostR10dng_streamRK9dng_imagejjPK12dng_metadataPKvjPK14dng_resolutionPK16dng_jpeg_previewPK16dng_memory_block19dng_metadata_subsetbbPS5_b`, `_ZN16dng_image_writer8WriteDNGER8dng_hostR10dng_streamR12dng_negativePK16dng_preview_listjbbPK9dng_imagePK26dng_lossy_compressed_image`, `_ZN16dng_image_writer9WriteTIFFER8dng_hostR10dng_streamRK9dng_imagejjPK12dng_metadataPK15dng_color_spacePK14dng_resolutionPK16dng_jpeg_previewPK16dng_memory_block19dng_metadata_subsetbbPS5_b`, `_ZNK12dng_negative17GetProfileToEmbedERK12dng_metadataR18dng_camera_profile`, `_ZNK12dng_negative25GetProfileToEmbedFromListERKNSt3__16vectorI27dng_camera_profile_metadataNS0_9allocatorIS2_EEEERK12dng_metadataR18dng_camera_profile`, `_ZNK18dng_gain_table_map9AddDigestER15dng_md5_printer` (+3 more in diff JSON); +imports (8): `_ZNSt13runtime_errorC1EPKc`, `_ZNSt13runtime_errorD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEjjjjjjPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcj`, `_ZNSt3__19to_stringEi`, `_ZNSt9exceptionD2Ev`, `_ZTISt13runtime_error`, `_ZTISt9exception`; +exports (52): `_Z13SafeInt64Multxxx`, `_ZN10dng_stream3GetER15dng_fingerprint`, `_ZN10dng_stream3PutERK10dng_string`, `_ZN10dng_stream3PutERK13dng_srational`, `_ZN10dng_stream3PutERK13dng_urational`, `_ZN10dng_stream3PutERK15dng_fingerprint`, `_ZN10dng_stream3PutERK15dng_rect_real64`, `_ZN10dng_stream3PutERK16dng_point_real64` (+44 more in diff JSON); -imports (2): `android_set_abort_message`, `write`
- Symbols changed `system/system/lib64/libdng_sdk.so`: -exports (11): `_ZN15dng_md5_printer7ProcessEPKvj`, `_ZN16dng_image_writer20WriteDNGWithMetadataER8dng_hostR10dng_streamRK12dng_negativeRK12dng_metadataPK16dng_preview_listjbbPK9dng_imagePK26dng_lossy_compressed_image`, `_ZN16dng_image_writer20WriteTIFFWithProfileER8dng_hostR10dng_streamRK9dng_imagejjPK12dng_metadataPKvjPK14dng_resolutionPK16dng_jpeg_previewPK16dng_memory_block19dng_metadata_subsetbbPS5_b`, `_ZN16dng_image_writer8WriteDNGER8dng_hostR10dng_streamR12dng_negativePK16dng_preview_listjbbPK9dng_imagePK26dng_lossy_compressed_image`, `_ZN16dng_image_writer9WriteTIFFER8dng_hostR10dng_streamRK9dng_imagejjPK12dng_metadataPK15dng_color_spacePK14dng_resolutionPK16dng_jpeg_previewPK16dng_memory_block19dng_metadata_subsetbbPS5_b`, `_ZNK12dng_negative17GetProfileToEmbedERK12dng_metadataR18dng_camera_profile`, `_ZNK12dng_negative25GetProfileToEmbedFromListERKNSt3__16vectorI27dng_camera_profile_metadataNS0_9allocatorIS2_EEEERK12dng_metadataR18dng_camera_profile`, `_ZNK18dng_gain_table_map9AddDigestER15dng_md5_printer` (+3 more in diff JSON); +imports (7): `_ZNSt13runtime_errorC1EPKc`, `_ZNSt13runtime_errorD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__19to_stringEi`, `_ZNSt9exceptionD2Ev`, `_ZTISt13runtime_error`, `_ZTISt9exception`; +exports (51): `_Z13SafeInt64Multlll`, `_ZN10dng_stream3GetER15dng_fingerprint`, `_ZN10dng_stream3PutERK10dng_string`, `_ZN10dng_stream3PutERK13dng_srational`, `_ZN10dng_stream3PutERK13dng_urational`, `_ZN10dng_stream3PutERK15dng_fingerprint`, `_ZN10dng_stream3PutERK15dng_rect_real64`, `_ZN10dng_stream3PutERK16dng_point_real64` (+43 more in diff JSON); -imports (6): `__system_property_get`, `abort`, `android_set_abort_message`, `getauxval`, `strncmp`, `write`
- Symbols changed `system_ext/lib64/libmagt.so`: -exports (12): `_ZN8MagtCore15MagtServiceImpl12_stopServiceEiiPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl13_startServiceEiiPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl17releaseBindingCPUEiPNS_4MAGTERKNSt3__16vectorIiNS3_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl20OnOptionValueChangedEPNS_4MAGTEii`, `_ZN8MagtCore15MagtServiceImpl21GetPerfReportAndCacheEPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl21checkActiveCallingPidEiPiRPNS_4MAGTE`, `_ZN8MagtCore15MagtServiceImpl22storeThreadBindingInfoEPNS_4MAGTERKNSt3__16vectorIiNS3_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl5_initEiiiPNS_10SystemInitEPNS_4MAGTE` (+4 more in diff JSON); +imports (6): `_ZN7android8hardware11hidl_stringC1EOS1_`, `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`, `pthread_mutex_destroy`, `pthread_mutex_init`; +exports (23): `_ZN8MagtCore15MagtServiceImpl12_stopServiceEiiNSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl13_startServiceEiiNSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl17releaseBindingCPUEiNSt3__110shared_ptrINS_4MAGTEEERKNS1_6vectorIiNS1_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl20OnOptionValueChangedENSt3__110shared_ptrINS_4MAGTEEEii`, `_ZN8MagtCore15MagtServiceImpl21GetPerfReportAndCacheENSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl21checkActiveCallingPidEiPiRNSt3__110shared_ptrINS_4MAGTEEE`, `_ZN8MagtCore15MagtServiceImpl22storeThreadBindingInfoENSt3__110shared_ptrINS_4MAGTEEERKNS1_6vectorIiNS1_9allocatorIiEEEE`, `_ZN8MagtCore15MagtServiceImpl5_initEiiiPNS_10SystemInitENSt3__110shared_ptrINS_4MAGTEEE` (+15 more in diff JSON); -imports (4): `_ZN7android5vintf11VintfObject23GetFrameworkHalManifestEv`, `_ZN7android8hardware11hidl_stringC1ERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android8hardware7details14logAlwaysFatalEPKc`, `_ZNK7android5vintf11HalManifest15hasAidlInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEmSA_SA_`
- Symbols changed `system_ext/lib/libneuronusdk_adapter.9.mtk.so`: +imports (18): `__vsprintf_chk`, `bind`, `connect`, `fcntl`, `freeaddrinfo`, `gai_strerror`, `getaddrinfo`, `getcwd` (+10 more in diff JSON); +exports (1): `NeuronExecution_setQosByKind`
- Symbols changed `system/system/lib/libaudioclient.so`: -exports (2): `_ZN7android11AudioSystem8mBclModeE`, `_ZN7android14audiotrackstub14AudioTrackStub29processAudioTrackNativeThreadEiRKNS_8String16E20audio_output_flags_t`; +imports (14): `_ZN14FeatureManager15isFeatureEnableEi`, `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`, `_ZNK8tinyxml210XMLElement12IntAttributeEPKci`, `_ZNK8tinyxml210XMLElement13BoolAttributeEPKcb`, `_ZNK8tinyxml210XMLElement14FloatAttributeEPKcf`, `_ZNK8tinyxml210XMLElement7GetTextEv`, `_ZNSt3__119__shared_mutex_base11lock_sharedEv`, `_ZNSt3__119__shared_mutex_base13unlock_sharedEv` (+6 more in diff JSON); +exports (39): `_ZN14TrackCustomEfx18init_from_scenarioENS_8ScenarioENS_7VariantE`, `_ZN14TrackCustomEfx20biquad_process_blockEii`, `_ZN14TrackCustomEfx20init_from_cache_slotEiNS_7VariantE`, `_ZN14TrackCustomEfx24apply_overall_gain_blockEii`, `_ZN14TrackCustomEfx33convert_float_to_int16_interleaveEPsiii`, `_ZN14TrackCustomEfx33convert_float_to_int24_interleaveEPhiii`, `_ZN14TrackCustomEfx33convert_float_to_int32_interleaveEPiiii`, `_ZN14TrackCustomEfx33convert_float_to_q8_23_interleaveEPiiii` (+31 more in diff JSON)
- Symbols changed `system/system/lib64/libaudioclient.so`: -exports (2): `_ZN7android11AudioSystem8mBclModeE`, `_ZN7android14audiotrackstub14AudioTrackStub29processAudioTrackNativeThreadEiRKNS_8String16E20audio_output_flags_t`; +imports (13): `_ZN14FeatureManager15isFeatureEnableEi`, `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`, `_ZNK8tinyxml210XMLElement12IntAttributeEPKci`, `_ZNK8tinyxml210XMLElement13BoolAttributeEPKcb`, `_ZNK8tinyxml210XMLElement14FloatAttributeEPKcf`, `_ZNK8tinyxml210XMLElement7GetTextEv`, `_ZNSt3__119__shared_mutex_base11lock_sharedEv`, `_ZNSt3__119__shared_mutex_base13unlock_sharedEv` (+5 more in diff JSON); +exports (39): `_ZN14TrackCustomEfx18init_from_scenarioENS_8ScenarioENS_7VariantE`, `_ZN14TrackCustomEfx20biquad_process_blockEii`, `_ZN14TrackCustomEfx20init_from_cache_slotEiNS_7VariantE`, `_ZN14TrackCustomEfx24apply_overall_gain_blockEii`, `_ZN14TrackCustomEfx33convert_float_to_int16_interleaveEPsiii`, `_ZN14TrackCustomEfx33convert_float_to_int24_interleaveEPhiii`, `_ZN14TrackCustomEfx33convert_float_to_int32_interleaveEPiiii`, `_ZN14TrackCustomEfx33convert_float_to_q8_23_interleaveEPiiii` (+31 more in diff JSON)
- Symbols changed `system_ext/lib/libmivideo.so`: -exports (14): `_ZN7android17GoyaConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17KleeConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16EjRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEE`, `_ZN7android18DegasConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18KlimtConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android19RothkoConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android20ConfigurationFactory6createERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android20DuchampConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb` (+6 more in diff JSON); +imports (1): `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`; +exports (22): `_ZN7android16DX3Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android16DX5Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M23pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M24pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M25pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16Ej`, `_ZN7android18AppSceneRecognizer27reconfigureWeChatResolutionEiiRKNS_2spINS_8AMessageEEE`, `_ZN7android18AppSceneRecognizer28checkAndReconfigureChatPixelEiiRKNS_2spINS_8AMessageEEERKNS_8String16Ej` (+14 more in diff JSON)
- Symbols changed `system_ext/lib64/libmivideo.so`: -exports (14): `_ZN7android17GoyaConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17KleeConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16EjRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEE`, `_ZN7android18DegasConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18KlimtConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android19RothkoConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android20ConfigurationFactory6createERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android20DuchampConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb` (+6 more in diff JSON); +imports (1): `_ZN7android31getCotaRegionCustBooleanFeatureENSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEb`; +exports (22): `_ZN7android16DX3Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android16DX5Configuration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M23pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M24pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android17M25pConfiguration24setDeviceCodecParametersEiiRKNS_2spINS_8AMessageEEERKNS_8String16Eb`, `_ZN7android18AppSceneRecognizer22configureAppUsageSceneEjjRKNS_2spINS_8AMessageEEERKNS_8String16Ej`, `_ZN7android18AppSceneRecognizer27reconfigureWeChatResolutionEiiRKNS_2spINS_8AMessageEEE`, `_ZN7android18AppSceneRecognizer28checkAndReconfigureChatPixelEiiRKNS_2spINS_8AMessageEEERKNS_8String16Ej` (+14 more in diff JSON)
- Symbols changed `system_ext/bin/NativeHangService`: +imports (14): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEd`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEi`, `_ZNSt3__114basic_iostreamIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEEC2Ev`, `_ZNSt3__115basic_streambufIcNS_11char_traitsIcEEED2Ev`, `_ZNSt3__14stolERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+6 more in diff JSON); +exports (24): `_ZTVNSt3__110__back_refIcEE`, `_ZTVNSt3__111__alternateIcEE`, `_ZTVNSt3__111__end_stateIcEE`, `_ZTVNSt3__111__lookaheadIcNS_12regex_traitsIcEEEE`, `_ZTVNSt3__111__match_anyIcEE`, `_ZTVNSt3__112__match_charIcEE`, `_ZTVNSt3__113__empty_stateIcEE`, `_ZTVNSt3__115__word_boundaryIcNS_12regex_traitsIcEEEE` (+16 more in diff JSON)
- Symbols changed `system_ext/lib64/libneuron_runtime_mtk.so`: +imports (14): `__read_chk`, `__write_chk`, `flock`, `fputwc`, `gettid`, `getwc`, `lseek64`, `memalign` (+6 more in diff JSON); +exports (6): `NeuronDLAMuxer_getInputPitch`, `NeuronDLAMuxer_getOutputPitch`, `NeuronRuntimeV2_getInputPitch`, `NeuronRuntimeV2_getOutputPitch`, `NeuronRuntime_getInputPitch`, `NeuronRuntime_getOutputPitch`; -imports (5): `_ctype_`, `isdigit_l`, `islower_l`, `isupper_l`, `isxdigit_l`
- Symbols changed `system/system/lib/libdebuggerd_client.so`: +imports (13): `_ZN7android4base8ReadlinkERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPS7_`, `_ZN7android4base8TokenizeERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__115__get_classnameEPKcb`, `_ZNSt3__119__shared_weak_count14__release_weakEv` (+5 more in diff JSON); +exports (86): `_Z18isHyosProcessInneri`, `_ZN20HyperOSDebuggerdStub13isHyosProcessEi`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE16__match_at_startINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE21__match_at_start_ecmaINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE27__match_at_start_posix_subsINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE29__match_at_start_posix_nosubsINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeEb`, `_ZNKSt3__111basic_regexIcNS_12regex_traitsIcEEE8__searchINS_9allocatorINS_9sub_matchIPKcEEEEEEbS8_S8_RNS_13match_resultsIS8_T_EENS_15regex_constants15match_flag_typeE`, `_ZNKSt3__112regex_traitsIcE18__lookup_classnameIPKcEEtT_S5_bc` (+78 more in diff JSON)
- Symbols changed `system/system/lib64/libdebuggerd_client.so`: +imports (13): `_ZN7android4base8ReadlinkERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPS7_`, `_ZN7android4base8TokenizeERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__123__match_any_but_newlineIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__16locale4nameEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSERKS5_`, `_ZNSt3__115__get_classnameEPKcb`, `_ZNSt3__119__shared_weak_count14__release_weakEv` (+5 more in diff JSON); +exports (26): `_Z18isHyosProcessInneri`, `_ZN20HyperOSDebuggerdStub13isHyosProcessEi`, `_ZTVNSt3__110__back_refIcEE`, `_ZTVNSt3__111__alternateIcEE`, `_ZTVNSt3__111__end_stateIcEE`, `_ZTVNSt3__111__lookaheadIcNS_12regex_traitsIcEEEE`, `_ZTVNSt3__111__match_anyIcEE`, `_ZTVNSt3__112__match_charIcEE` (+18 more in diff JSON)
- Symbols changed `system/system/lib/libstagefright.so`: -exports (1): `_ZN7android10MediaCodec11sDeviceNameE`; +imports (10): `_ZN7android13GraphicBuffer19fromAHardwareBufferEP15AHardwareBuffer`, `_ZN7android13GraphicBufferC1EPK13native_handleNS0_16HandleWrapMethodEjjijyj`, `_ZN7android31UnwrapNativeCodec2GrallocHandleEPK13native_handle`, `_ZN7android34_UnwrapNativeCodec2GrallocMetadataEPK13native_handlePjS3_S3_PyS3_S3_S4_S3_`, `_ZNK13C2GraphicView4dataEv`, `_ZNK13C2GraphicView6layoutEv`, `_ZNK7C2Fence2fdEv`, `_ZNK7C2Fence4isHWEv` (+2 more in diff JSON); +exports (76): `_ZN7android10MediaCodec12needEnterDdmEv`, `_ZN7android10MediaCodec16tryCacheInputDdmERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec17handleLeftoverDdmEv`, `_ZN7android10MediaCodec19tryStartDdmDecodingERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec20fetchSendOutbufToDdmEv`, `_ZN7android10MediaCodec24returnAlloutputBufferDdmEv`, `_ZN7android10MediaCodec24sendDdmCachedBufferToHalEj`, `_ZN7android10MediaCodec28onHandleVideoServiceCallbackERKNS_2spINS_8AMessageEEE` (+68 more in diff JSON); -imports (1): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`
- Symbols changed `system/system/lib64/libstagefright.so`: -exports (1): `_ZN7android10MediaCodec11sDeviceNameE`; +imports (10): `_ZN7android13GraphicBuffer19fromAHardwareBufferEP15AHardwareBuffer`, `_ZN7android13GraphicBufferC1EPK13native_handleNS0_16HandleWrapMethodEjjijmj`, `_ZN7android31UnwrapNativeCodec2GrallocHandleEPK13native_handle`, `_ZN7android34_UnwrapNativeCodec2GrallocMetadataEPK13native_handlePjS3_S3_PmS3_S3_S4_S3_`, `_ZNK13C2GraphicView4dataEv`, `_ZNK13C2GraphicView6layoutEv`, `_ZNK7C2Fence2fdEv`, `_ZNK7C2Fence4isHWEv` (+2 more in diff JSON); +exports (76): `_ZN7android10MediaCodec12needEnterDdmEv`, `_ZN7android10MediaCodec16tryCacheInputDdmERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec17handleLeftoverDdmEv`, `_ZN7android10MediaCodec19tryStartDdmDecodingERKNS_2spINS_8AMessageEEE`, `_ZN7android10MediaCodec20fetchSendOutbufToDdmEv`, `_ZN7android10MediaCodec24returnAlloutputBufferDdmEv`, `_ZN7android10MediaCodec24sendDdmCachedBufferToHalEm`, `_ZN7android10MediaCodec28onHandleVideoServiceCallbackERKNS_2spINS_8AMessageEEE` (+68 more in diff JSON); -imports (1): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`
- Symbols changed `system_ext/lib/libmiperfturbo.so`: -exports (10): `_ZN7android16PerfTurboService24mFluencyQuotaCalculationE`, `_ZN7android9Frameinfo15isAccurateSceneEi`, `_ZN7android9perfturbo13MonitorThread14sendUploadTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23sendUploadFpsChangeTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFpsChangeCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFrameInfoCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZNSt3__16__treeINS_12__value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN7android17UploadFrameRecordEEENS_19__map_value_compareIS7_SA_NS_4lessIS7_EELb1EEENS5_ISA_EEE12__find_equalIS7_EERPNS_16__tree_node_baseIPvEENS_21__tree_const_iteratorISA_PNS_11__tree_nodeISA_SJ_EEiEERPNS_15__tree_end_nodeISL_EESM_RKT_`, `_ZNSt3__16__treeINS_12__value_typeINS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEN7android17UploadFrameRecordEEENS_19__map_value_compareIS7_SA_NS_4lessIS7_EELb1EEENS5_ISA_EEE30__emplace_hint_unique_key_argsIS7_JRKNS_4pairIKS7_S9_EEEEENSI_INS_15__tree_iteratorISA_PNS_11__tree_nodeISA_PvEEiEEbEENS_21__tree_const_iteratorISA_SR_iEERKT_DpOT0_` (+2 more in diff JSON); +imports (1): `_ZN6google8protobuf8internal14ArenaStringPtr3SetEONSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEPNS0_5ArenaE`; +exports (56): `_ZGVZN7android23FluencyQuotaCalculation11getInstanceEvE8instance`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos15FpsChangeBufferEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos9FpsRecordEJEEEPT_PS1_DpOT0_`, `_ZN6protos15FpsChangeBuffer12InternalSwapEPS0_`, `_ZN6protos15FpsChangeBuffer14_InternalParseEPKcPN6google8protobuf8internal12ParseContextE`, `_ZN6protos15FpsChangeBuffer21CheckTypeAndMergeFromERKN6google8protobuf11MessageLiteE`, `_ZN6protos15FpsChangeBuffer5ClearEv`, `_ZN6protos15FpsChangeBuffer8CopyFromERKS0_` (+48 more in diff JSON)
- Symbols changed `system_ext/lib64/libCastSdk-jni.so`: -exports (7): `_ZN11MiPlayUtils10WorkThread5startEv`, `_ZN13MiPlayCastSdk11isSetOuvLogE`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorClientProxyC1EPKcS2_`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorClientProxyC2EPKcS2_`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorServerProxyC1ENSt6__ndk112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES7_`, `_ZN13MiPlayCastSdk27MiPlayCastMirrorServerProxyC2ENSt6__ndk112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES7_`, `_ZN13MiPlayCastSdk9isValidIPERKNSt6__ndk112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE`; +imports (3): `__memcpy_chk`, `__vsprintf_chk`, `pthread_setname_np`; +exports (58): `Java_com_xiaomi_miplay_mediacastio_client_natives_MiplayCastClientNativeProxy_CastClientSetPackageName`, `Java_com_xiaomi_miplay_mediacastio_server_natives_MiplayCastServerNativeProxy_CastServerSetPackageName`, `Java_com_xiaomi_miplay_mediacastserver_MiplayCastService_releaseServerHandler`, `_Z10findKeyValNSt6__ndk112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_Z10initLoggerv`, `_Z16isValidServiceIDj`, `_Z22KeyToStringDealPrivacyRKNSt6__ndk112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_Z24setCastServicePacketNamePKc` (+50 more in diff JSON); -imports (1): `inet_addr`
- Symbols changed `system/system/lib/libstatslog.so`: -exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEixbb`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiixxiiiiibiiiiibbi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiixbib` (+2 more in diff JSON); +exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbibii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEixbbiS9_iiiiiiiiRKNS4_IPKcNS5_ISB_EEEES9_RKNS4_IxNS5_IxEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbibi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbibiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiixxiiiiibiiiiibbiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiixbibii` (+2 more in diff JSON)
- Symbols changed `system/system/lib64/libstatslog.so`: -exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEilbb`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbib`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiilliiiiibiiiiibbi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiilbib` (+2 more in diff JSON); +exports (10): `_ZN7android4util14addAStatsEventEP15AStatsEventListibibiibibbibii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiibiiiiiiiiiiiiiiRKNSt3__16vectorIiNS3_9allocatorIiEEEEilbbiS9_iiiiiiiiRKNS4_IPKcNS5_ISB_EEEES9_RKNS4_IlNS5_IlEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiibbibi`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiibibRKNSt3__16vectorIiNS3_9allocatorIiEEEEii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiibbibiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiiiiiiiiiiiiiiiiiiiiiiiiiibiiiiiibiiiiiiiiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiiilliiiiibiiiiibbiii`, `_ZN7android4util14addAStatsEventEP15AStatsEventListiiiilbibii` (+2 more in diff JSON)
- Symbols changed `system_ext/lib64/libmvpu_pattern_30.mtk.so`: +imports (10): `_ZN7MvpuQos10initializeEv`, `_ZN7MvpuQos11setCPUBoostEs`, `_ZN7MvpuQos11setDDRBoostEs`, `_ZN7MvpuQos11unsetThreadEi`, `_ZN7MvpuQos15setScenarioHintEi`, `_ZN7MvpuQos8activateEv`, `_ZN7MvpuQos9setThreadEi`, `_ZN7MvpuQosC1Ev` (+2 more in diff JSON); +exports (1): `mvpuSetPlayerOption`
- Symbols changed `system_ext/lib64/libmisensorserviceimpl.so`: +imports (9): `_ZN7android13AppOpsManager10checkOpRawEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`, `_ZN7android15elapsedRealtimeEv`, `_ZNK7android7String86lengthEv`, `__open_2`, `close`, `read`, `strncmp`, `strspn` (+1 more in diff JSON); +exports (13): `_ZN7android18ForegroundAppStateC1Elb`, `_ZN7android18ForegroundAppStateC2Elb`, `_ZN7android19MiSensorServiceImpl27dispatchSensorEventForShakeER15sensors_event_tj`, `_ZN7android19MiSensorServiceImpl27setUpdateForegroundAppStateEi`, `_ZN7android19SensorEventDispatch17removeOldestEntryEv`, `_ZN7android19SensorEventDispatch21getCallingPackageNameEj`, `_ZN7android19SensorEventDispatch21getForegroundAppStateEj`, `_ZN7android19SensorEventDispatch24updateForegroundAppStateEj` (+5 more in diff JSON); -imports (1): `_ZN7android13AppOpsManager6noteOpEiiRKNS_8String16E`
- Symbols changed `system_ext/lib/libmiui_service.so`: +imports (9): `_ZN7android20ibinderForJavaObjectEP7_JNIEnvP8_jobject`, `_ZN7android21defaultServiceManagerEv`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZN7android7BBinder12setInheritRtEb`, `_ZN7android7BBinder21setMinSchedulerPolicyEii`, `_ZN7android7String8C1ERKNS_8String16E`, `_ZN7android7String8D1Ev`, `_ZN7android8String16C1EPKDsj` (+1 more in diff JSON); +exports (1): `_ZN7android54register_com_miui_server_mirim_util_MiRimServiceNativeEP7_JNIEnv`; -imports (1): `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`
- Symbols changed `system_ext/lib64/libmiui_service.so`: +imports (9): `_ZN7android20ibinderForJavaObjectEP7_JNIEnvP8_jobject`, `_ZN7android21defaultServiceManagerEv`, `_ZN7android50register_com_android_server_am_MmPerfServiceNativeEP7_JNIEnv`, `_ZN7android7BBinder12setInheritRtEb`, `_ZN7android7BBinder21setMinSchedulerPolicyEii`, `_ZN7android7String8C1ERKNS_8String16E`, `_ZN7android7String8D1Ev`, `_ZN7android8String16C1EPKDsm` (+1 more in diff JSON); +exports (1): `_ZN7android54register_com_miui_server_mirim_util_MiRimServiceNativeEP7_JNIEnv`; -imports (1): `_ZN7android61register_com_miui_server_integratedmemory_MmPerfServiceNativeEP7_JNIEnv`
- Symbols changed `system/system/bin/surfaceflinger`: -exports (1): `_ZN7android3gui17BpSurfaceComposer35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS2_9allocatorIiEEEERKNS_2spINS0_23IRegionSamplingListenerEEE`; +imports (7): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC2ERKS5_mmRKS4_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEm`, `dlclose`, `dlerror`, `dlopen`, `dlsym`; +exports (95): `_ZN7android14UniReportEventEiii`, `_ZN7android18balancer_interface4hook11getInstanceEv`, `_ZN7android18balancer_interface4hook11newInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android18balancer_interface4hook13registerClassERNSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPFPvvENS2_4lessIS9_EENS7_INS2_4pairIKS9_SC_EEEEEERSG_SC_`, `_ZN7android18balancer_interface4hook16hook_module_exitEv`, `_ZN7android18balancer_interface4hook16hook_module_initEv`, `_ZN7android18balancer_interface4hook17HOOK_REGISTER_MAPE`, `_ZN7android18balancer_interface4hook21DefaultUnisocBalancer10registerIdEiliRKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE` (+87 more in diff JSON)
- Symbols changed `system_ext/bin/hypsys_system`: +imports (8): `_ZN7android14IPCThreadState4selfEv`, `_ZN7android4base5SplitERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZNK7android14IPCThreadState13getCallingUidEv`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEPNS_15basic_streambufIcS2_EE`, `_ZNSt3__16stoullERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `__memcpy_chk`, `dirname`, `strrchr`; -imports (35): `_ZN7android10IInterface8asBinderERKNS_2spIS0_EE`, `_ZN7android7RefBase12weakref_type7decWeakEPKv`, `_ZNK7android7RefBase10createWeakEPKv`, `__sendto_chk`, `__vsprintf_chk`, `dlclose`, `dlopen`, `dlsym` (+27 more in diff JSON)
- Symbols changed `system_ext/lib/libmisensorserviceimpl.so`: +imports (8): `_ZN7android13AppOpsManager10checkOpRawEiiRKNS_8String16ERKNSt3__18optionalIS1_EE`, `_ZN7android15elapsedRealtimeEv`, `_ZNK7android7String86lengthEv`, `__open_2`, `close`, `read`, `strncmp`, `strspn`; +exports (18): `_ZN7android18ForegroundAppStateC1Exb`, `_ZN7android18ForegroundAppStateC2Exb`, `_ZN7android19MiSensorServiceImpl27dispatchSensorEventForShakeER15sensors_event_tj`, `_ZN7android19MiSensorServiceImpl27setUpdateForegroundAppStateEi`, `_ZN7android19SensorEventDispatch17removeOldestEntryEv`, `_ZN7android19SensorEventDispatch21getCallingPackageNameEj`, `_ZN7android19SensorEventDispatch21getForegroundAppStateEj`, `_ZN7android19SensorEventDispatch24updateForegroundAppStateEj` (+10 more in diff JSON); -imports (1): `_ZN7android13AppOpsManager6noteOpEiiRKNS_8String16E`
- Symbols changed `system/system/lib64/libfs_mgr.so`: -exports (6): `_ZN9FsMgrStub12ImplInstanceE`, `_ZN9FsMgrStub12LibFsMgrImplE`, `_ZN9FsMgrStub15GetImplInstanceEv`, `_ZN9FsMgrStub19DestroyImplInstanceEv`, `_ZN9FsMgrStub25resizeF2fsWithAdjustedOvpEPKcS1_RKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN9FsMgrStub8StubLockE`; +imports (2): `_ZNSt3__14stolERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `property_get_bool`; +exports (1): `_Z26fs_mgr_is_hybrid_supportedv`; -imports (7): `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`, `dlclose`, `dlerror`, `dlopen`, `dlsym`
- Symbols changed `system/system/lib64/libfs_mgr_binder.so`: -exports (6): `_ZN9FsMgrStub12ImplInstanceE`, `_ZN9FsMgrStub12LibFsMgrImplE`, `_ZN9FsMgrStub15GetImplInstanceEv`, `_ZN9FsMgrStub19DestroyImplInstanceEv`, `_ZN9FsMgrStub25resizeF2fsWithAdjustedOvpEPKcS1_RKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN9FsMgrStub8StubLockE`; +imports (2): `_ZNSt3__14stolERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `property_get_bool`; +exports (1): `_Z26fs_mgr_is_hybrid_supportedv`; -imports (7): `_ZNSt3__15mutex4lockEv`, `_ZNSt3__15mutex6unlockEv`, `_ZNSt3__15mutexD1Ev`, `dlclose`, `dlerror`, `dlopen`, `dlsym`
- Symbols changed `system_ext/lib64/libmiperfturbo.so`: -exports (6): `_ZN7android16PerfTurboService24mFluencyQuotaCalculationE`, `_ZN7android9Frameinfo15isAccurateSceneEi`, `_ZN7android9perfturbo13MonitorThread14sendUploadTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23sendUploadFpsChangeTaskENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFpsChangeCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_21UploadFpsChangeRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`, `_ZN7android9perfturbo13MonitorThread23uploadFrameInfoCallbackENSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS_17UploadFrameRecordENS2_4lessIS9_EENS7_INS2_4pairIKS9_SA_EEEEEE`; +imports (1): `_ZN6google8protobuf8internal14ArenaStringPtr3SetEONSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEPNS0_5ArenaE`; +exports (56): `_ZGVZN7android23FluencyQuotaCalculation11getInstanceEvE8instance`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos15FpsChangeBufferEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN6protos9FpsRecordEJEEEPT_PS1_DpOT0_`, `_ZN6protos15FpsChangeBuffer12InternalSwapEPS0_`, `_ZN6protos15FpsChangeBuffer14_InternalParseEPKcPN6google8protobuf8internal12ParseContextE`, `_ZN6protos15FpsChangeBuffer21CheckTypeAndMergeFromERKN6google8protobuf11MessageLiteE`, `_ZN6protos15FpsChangeBuffer5ClearEv`, `_ZN6protos15FpsChangeBuffer8CopyFromERKS0_` (+48 more in diff JSON)
- Symbols changed `system_ext/lib/libmiinputflinger.so`: -exports (3): `_ZN7android20NativeMiInputManager22checkCallingPermissionEii`, `_ZN8gestures22AccelFilterInterpreter19RatioFromAccelCurveEPKNS0_12CurveSegmentEjf`, `_ZTv0_n32_N7android20NativeMiInputManager22checkCallingPermissionEii`; +imports (4): `_ZNSt3__112__get_sp_mutEPKv`, `_ZNSt3__18__sp_mut4lockEv`, `_ZNSt3__18__sp_mut6unlockEv`, `__android_log_buf_print`; +exports (47): `_ZN34AccelerationProfileManagerScroller11getInstanceEv`, `_ZN34AccelerationProfileManagerScroller12parseElementEP14_xmlTextReaderPKcNSt3__18functionIFvS3_EEE`, `_ZN34AccelerationProfileManagerScroller12parseProfileEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller21parseScreenDimensionsEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller5mLockE`, `_ZN34AccelerationProfileManagerScroller9sInstanceE`, `_ZN34AccelerationProfileManagerScrollerC1Ev`, `_ZN34AccelerationProfileManagerScrollerC2Ev` (+39 more in diff JSON)
- Symbols changed `system_ext/lib64/libmiinputflinger.so`: -exports (3): `_ZN7android20NativeMiInputManager22checkCallingPermissionEii`, `_ZN8gestures22AccelFilterInterpreter19RatioFromAccelCurveEPKNS0_12CurveSegmentEmf`, `_ZTv0_n64_N7android20NativeMiInputManager22checkCallingPermissionEii`; +imports (4): `_ZNSt3__112__get_sp_mutEPKv`, `_ZNSt3__18__sp_mut4lockEv`, `_ZNSt3__18__sp_mut6unlockEv`, `__android_log_buf_print`; +exports (47): `_ZN34AccelerationProfileManagerScroller11getInstanceEv`, `_ZN34AccelerationProfileManagerScroller12parseElementEP14_xmlTextReaderPKcNSt3__18functionIFvS3_EEE`, `_ZN34AccelerationProfileManagerScroller12parseProfileEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller21parseScreenDimensionsEP14_xmlTextReader`, `_ZN34AccelerationProfileManagerScroller5mLockE`, `_ZN34AccelerationProfileManagerScroller9sInstanceE`, `_ZN34AccelerationProfileManagerScrollerC1Ev`, `_ZN34AccelerationProfileManagerScrollerC2Ev` (+39 more in diff JSON)
- Symbols changed `system/system/lib64/libbootanimation.so`: +imports (7): `_ZNSt3__112__next_primeEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE3putEc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE5flushEv`, `_ZNSt3__14coutE`, `glDisableVertexAttribArray`, `sincosf`; +exports (29): `_ZN7android10mScreenOriE`, `_ZN7android13BootAnimation15drawProgressBarEiRKNS0_7DisplayE`, `_ZN7android13BootAnimation17drawProgressValueEPKcRKNS0_4FontEbPiS6_iffRKNS0_7DisplayE`, `_ZN7android13BootAnimation20drawProgresswithDescEiRKNS0_4FontEPNS0_7TextureERKNS0_7DisplayE`, `_ZN7android13BootAnimation21getImagScaleForHeightEPNS0_7TextureEi`, `_ZN7android13BootAnimation23drawRotatedTexturedQuadEffffRKNS0_7DisplayE`, `_ZN7android13BootAnimation23drawTexturedRoundedRectEffffRKNS0_7DisplayEf`, `_ZN7android13BootAnimation9drawImageEPNS0_7TextureEPiS3_ffRKNS0_7DisplayE` (+21 more in diff JSON)
- Symbols changed `system/system/lib/libaudiodumpextmtk.so`: +imports (7): `_ZN7android10mediautils9TimeCheckC1ENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEONS2_8functionIFvbfEEENS2_6chrono8durationIxNS2_5ratioILx1ELx1000000000EEEEESF_b`, `_ZN7android10mediautils9TimeCheckD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `property_set`, `pthread_exit`, `pthread_setname_np`, `pthread_setschedparam`; +exports (1): `_ZN7android12AudioDumpExt9dumpErrorEv`
- Symbols changed `system/system/lib64/libaudiodumpextmtk.so`: +imports (7): `_ZN7android10mediautils9TimeCheckC1ENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEONS2_8functionIFvbfEEENS2_6chrono8durationIxNS2_5ratioILl1ELl1000000000EEEEESF_b`, `_ZN7android10mediautils9TimeCheckD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `property_set`, `pthread_exit`, `pthread_setname_np`, `pthread_setschedparam`; +exports (1): `_ZN7android12AudioDumpExt9dumpErrorEv`
- Symbols changed `system/system/lib/libgui.so`: -exports (3): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKyS2_S4_`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`, `_ZN7android3gui17BpSurfaceComposer35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS2_9allocatorIiEEEERKNS_2spINS0_23IRegionSamplingListenerEEE`; +imports (3): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEj`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEj`; +exports (115): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKyS2_S4_PKc`, `_ZN7android14UniReportEventEiii`, `_ZN7android15BufferQueueCore19recordAcquireBufferEv`, `_ZN7android15BufferQueueCore19recordEnqueuedFrameEb`, `_ZN7android16TransactionState16setPerfFrameDataExxxx`, `_ZN7android16libgui_interface4hook11newInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android16libgui_interface4hook13registerClassERNSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPFPvvENS2_4lessIS9_EENS7_INS2_4pairIKS9_SC_EEEEEERSG_SC_`, `_ZN7android16libgui_interface4hook15hook_module_glbC1Ev` (+107 more in diff JSON)
- Symbols changed `system/system/lib64/libgui.so`: -exports (3): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKmS2_S4_`, `_ZN7android21SurfaceComposerClient35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS1_9allocatorIiEEEERKNS_2spINS_3gui23IRegionSamplingListenerEEE`, `_ZN7android3gui17BpSurfaceComposer35addRegionSamplingPixelColorListenerERKNSt3__16vectorIiNS2_9allocatorIiEEEERKNS_2spINS0_23IRegionSamplingListenerEEE`; +imports (3): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEm`; +exports (115): `_ZN7android13MiSurfaceStub11doNotifyFbcERKiRKmS2_S4_PKc`, `_ZN7android14UniReportEventEiii`, `_ZN7android15BufferQueueCore19recordAcquireBufferEv`, `_ZN7android15BufferQueueCore19recordEnqueuedFrameEb`, `_ZN7android16TransactionState16setPerfFrameDataEllll`, `_ZN7android16libgui_interface4hook11newInstanceERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android16libgui_interface4hook13registerClassERNSt3__13mapINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPFPvvENS2_4lessIS9_EENS7_INS2_4pairIKS9_SC_EEEEEERSG_SC_`, `_ZN7android16libgui_interface4hook15hook_module_glbC1Ev` (+107 more in diff JSON)
- Symbols changed `system_ext/lib64/libapu_mdw.so`: +imports (6): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__14stoiERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEPmi`, `_ZNSt3__19to_stringEj`, `_ZdlPvm`, `__cxa_rethrow`; +exports (30): `_ZN10ApuMdw_2_012apusysCmd_v612createSubCmdE18apusys_device_type`, `_ZN10ApuMdw_2_012apusysCmd_v612printPrivateEv`, `_ZN10ApuMdw_2_012apusysCmd_v617setDependencyPackEPNS_12apusysSubCmdES2_`, `_ZN10ApuMdw_2_012apusysCmd_v622createExecuteOrderListEv`, `_ZN10ApuMdw_2_012apusysCmd_v66submitEim`, `_ZN10ApuMdw_2_012apusysCmd_v68setParamE21apusys_cmd_param_typem`, `_ZN10ApuMdw_2_012apusysCmd_v69constructEv`, `_ZN10ApuMdw_2_012apusysCmd_v6C1EPNS_13apusysSessionE` (+22 more in diff JSON); -imports (3): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZdlPv`, `atoi`
- ... and 163 more symbol-changed binaries in diff JSON

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 8 | 6 | 32 | 254 | 0 |
| `odm` | 0 | 0 | 37 | 1144 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 18 | 19 | 208 | 1617 | 110 |
| `system` | 126 | 34 | 1197 | 2906 | 766 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 218 | 20 | 720 | 1958 | 455 |
| `vendor` | 1 | 0 | 33 | 6022 | 0 |
| `vendor_dlkm` | 0 | 0 | 5 | 248 | 0 |

> Note: 4 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `init_and_fstab:system/system/etc/init/hw/init.rc, packages:updated_md_table, native_binaries:added_md_list, native_binaries:symbols_changed_md_list`.
