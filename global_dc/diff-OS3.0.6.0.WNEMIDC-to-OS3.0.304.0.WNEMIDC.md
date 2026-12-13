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
<summary>Native ELF binaries & shared libraries (+238 / -15 / 38 DT_NEEDED changed, 571 rebuilt)</summary>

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

> Note: 3 diff hunk/table section(s) were truncated in Markdown/JSON (`init_and_fstab:system/system/etc/init/hw/init.rc, packages:updated_md_table, native_binaries:added_md_list`).
