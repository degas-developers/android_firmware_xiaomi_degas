# Firmware Diff: `OS1.0.5.0.UNETRXM` -> `OS1.0.6.0.UNETRXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Turkey (`tr`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.5.0.UNETRXM` | `OS1.0.6.0.UNETRXM` |
| Build Date | 2024-10-31 | 2024-11-25 |
| HyperOS | 1.0 | 1.0 |
| Android | 14.0 | 14.0 |
| Security Patch | 2024-10-01 | 2024-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 20 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 3 functional (43 build-metadata props) |
| VINTF HAL changes | 0 |
| APKs added / removed / updated | +1 / -0 / ~36 |
| APEX modules added / removed / updated | +0 / -0 / ~2 |
| Partition filesystem entries | +6 / -0 / ~835 (13052 unchanged, 427 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.57-android14-11-g2de3ba70f288-ab11985038` -> `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~216 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~1 entries
- **Kernel modules (`.ko`)**: 512 -> 512 (+0 / -0 / ~512 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Vermagic group (452 modules in `vendor_boot`, `vendor_dlkm`): `6.1.57-android14-11-g2d7ba0d64f2f SMP preempt mod_unload modversions aarch64` -> `6.1.78-android14-11-ga1e277088b4b SMP preempt mod_unload modversions aarch64`
  - Changed: `vendor_boot/lib/modules/8250_mtk.ko`
  - Changed: `vendor_boot/lib/modules/adapter_class.ko`
  - Changed: `vendor_boot/lib/modules/adsp.ko`
  - Changed: `vendor_boot/lib/modules/aee_aed.ko`
  - Changed: `vendor_boot/lib/modules/aee_hangdet.ko`
  - Changed: `vendor_boot/lib/modules/aee_rs.ko`
  - Changed: `vendor_boot/lib/modules/arm_dsu_pmu.ko`
  - Changed: `vendor_boot/lib/modules/bootprof.ko`
  - Changed: `vendor_boot/lib/modules/bq28z610.ko`
  - Changed: `vendor_boot/lib/modules/bus-parity.ko`
  - Changed: `vendor_boot/lib/modules/cache-parity.ko`
  - Changed: `vendor_boot/lib/modules/charger_class.ko`
  - Changed: `vendor_boot/lib/modules/clk-bringup.ko`
  - Changed: `vendor_boot/lib/modules/clk-chk-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-common.ko`
  - Changed: `vendor_boot/lib/modules/clk-dbg-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-disable-unused.ko`
  - Changed: `vendor_boot/lib/modules/clk-fmeter-mt6897.ko`
  - Changed: `vendor_boot/lib/modules/clk-mt6897-adsp.ko`
  - Changed: `vendor_boot/lib/modules/clk-mt6897-bus.ko`
  - ... and 432 more in this group in diff JSON
- Vermagic group (60 modules in `system_dlkm`): `6.1.57-android14-11-g2de3ba70f288-ab11985038 SMP preempt mod_unload modversions aarch64` -> `6.1.78-android14-11-gb6577b760481-ab12075023 SMP preempt mod_unload modversions aarch64`
  - Changed: `system_dlkm/lib/modules/6lowpan.ko`
  - Changed: `system_dlkm/lib/modules/8021q.ko`
  - Changed: `system_dlkm/lib/modules/aqc111.ko`
  - Changed: `system_dlkm/lib/modules/asix.ko`
  - Changed: `system_dlkm/lib/modules/ax88179_178a.ko`
  - Changed: `system_dlkm/lib/modules/bluetooth.ko`
  - Changed: `system_dlkm/lib/modules/bsd_comp.ko`
  - Changed: `system_dlkm/lib/modules/btbcm.ko`
  - Changed: `system_dlkm/lib/modules/btqca.ko`
  - Changed: `system_dlkm/lib/modules/btsdio.ko`
  - Changed: `system_dlkm/lib/modules/can-bcm.ko`
  - Changed: `system_dlkm/lib/modules/can-dev.ko`
  - Changed: `system_dlkm/lib/modules/can-gw.ko`
  - Changed: `system_dlkm/lib/modules/can-raw.ko`
  - Changed: `system_dlkm/lib/modules/can.ko`
  - Changed: `system_dlkm/lib/modules/cdc-acm.ko`
  - Changed: `system_dlkm/lib/modules/cdc_eem.ko`
  - Changed: `system_dlkm/lib/modules/cdc_ether.ko`
  - Changed: `system_dlkm/lib/modules/cdc_ncm.ko`
  - Changed: `system_dlkm/lib/modules/diag.ko`
  - ... and 40 more in this group in diff JSON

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
-ro.bootimage.build.date=Thu Oct 31 13:43:34 UTC 2024
-ro.bootimage.build.date.utc=1730382214
-ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys
+ro.bootimage.build.date=Mon Nov 25 12:32:42 UTC 2024
+ro.bootimage.build.date.utc=1732537962
+ro.bootimage.build.fingerprint=Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.5.0.UNETRXM
+ro.bootimage.build.version.incremental=V816.0.6.0.UNETRXM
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
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `311451a8aea1` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `0efbaf959dce` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.39 MiB | 0 B | `0db8fb5ac881` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `74fbdbb3ef7d` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `1613aa217b94` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.4 KiB | 0 B | `6ed69fbb2786` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `a517cd124f14` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `7a1cd489de13` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `9d92291fca2b` | - |
| `images/crclist.txt` | changed | 579 B | 581 B | +2 B | `ad0ecdfe5cb4` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `f2cc17989243` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `03c71395ecf4` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 90.1 KiB | 0 B | `fe7db5cc4c84` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `2f45aa1ccc8d` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `03ecc8d82d34` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `3f4807dee141` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `4db5b6e1a2cd` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | 0 B | `e2365c7b06e0` | `b2c0c7d76_202410311348` -> `b2c0c7d76_202411251237` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `af7e14344158` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `ef3c87d09d76` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.5 KiB | 0 B | `f527e951f932` | - |
| `images/modem.img` | changed | 87.30 MiB | 87.28 MiB | -22.9 KiB | `6c876b96528b` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P25_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `4b4fac29ba87` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `6e1fbfa802d2` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 733.3 KiB | 0 B | `2600c97510e6` | `20241031-134807` -> `20241125-123734` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | 0 B | `5571c82b28e2` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | 0 B | `fc361e64521e` | - |
| `images/sparsecrclist.txt` | changed | 743 B | 725 B | -18 B | `624d2879b693` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 20.8 KiB | 0 B | `633fcd22f214` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `5e0b863ca2d6` | - |
| `images/super.img` | changed | 7.13 GiB | 7.16 GiB | +34.29 MiB | `e61115a8ec59` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `a71152b25e5e` | - |
| `images/userdata.img` | changed | 816.18 MiB | 637.66 MiB | -178.52 MiB | `4b7ef785be69` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `f732d85af82c` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `702a0aa8bb24` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `962bc4972ea1` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.83 MiB | 0 B | `2cca57151daa` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `0d51f8d06372` | - |
| `misc.txt` | changed | 155 B | 155 B | 0 B | `c2d045f10ab1` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x9c85ef78
-init_boot_a 0x67fe1def
-mcupm_a 0x4ae8f482
-mcf_ota_a 0x36c7c430
-gz_a 0xa608916b
-spmfw_a 0x62f818c9
-mvpu_algo_a 0x36c51293
-pi_img_a 0xb182d4b
-connsys_bt_a 0x8fd804fb
-connsys_gnss_a 0x5846e819
-vbmeta_vendor_a 0x36afbe46
-connsys_wifi_a 0x7305dfeb
-preloader2 0xc49fae5e
-dtbo_a 0x89565042
-gpueb_a 0x7961fd4f
-vbmeta_a 0x85d19ba8
-scp_a 0x2d6d5011
-boot_a 0xa5f6030
-preloader1 0xc49fae5e
-lk_a 0xd0921537
-ccu_a 0x711724ee
-vcp_a 0x6d20792e
-apusys_a 0x6c4a5e7b
-dpm_a 0x5b304957
-sspm_a 0x8ee48fc2
-tee_a 0xd64accfa
-vbmeta_system_a 0x9fa7ed26
-logo_a 0x8d8af10c
+vendor_boot_a 0x3e73d00a
+init_boot_a 0xd073406c
+mcupm_a 0x32bdfb65
+mcf_ota_a 0x8eadbacd
+gz_a 0xdf288740
+spmfw_a 0xd1a42937
+mvpu_algo_a 0x59b77bd4
+pi_img_a 0xe98c4069
+connsys_bt_a 0xfa4914fb
+connsys_gnss_a 0xe39c5b5e
+vbmeta_vendor_a 0x8d420262
+connsys_wifi_a 0x6fbfa8ae
+preloader2 0xbf61afeb
+dtbo_a 0x6dbe27a6
+gpueb_a 0x8d4fd2e2
+vbmeta_a 0xd5d07df3
+scp_a 0xcd64db67
+boot_a 0x546a1307
+preloader1 0xbf61afeb
+lk_a 0x51329a1a
+ccu_a 0xa7dd5c5b
+vcp_a 0x1163b66f
+apusys_a 0xf1d4b90b
+dpm_a 0x96b09eaa
+sspm_a 0x9691e110
+tee_a 0xca679e9e
+vbmeta_system_a 0xcbbdf2e6
+logo_a 0x9932002d
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 58 0x8f346342 0x96d36285 0xc358822c 0x499abe55 0xb29fb470 0x26633f5b 0x22a77fe8 0x1396dc2a 0x4452d7b2 0xf0c2a5c4 0x8a5f64c5 0xa9e0fd68 0xfa185caa 0x68db65b1 0x99fd7c66 0x87637efc 0xec0f8e34 0x86e02c2a 0x8a29a731 0x66411711 0x79b5bac7 0x8209bca9 0x3bcbe77e 0x301686a0 0x348d76c5 0x880c7f62 0x9a7e72e4 0xe64bb27f 0xdb145f0c 0x57723990 0x7e743df9 0x75459000 0x9c19bc6e 0x9dadcd25 0xdfc26442 0xc50aadc 0x80dc82f7 0x38208164 0x34dd209f 0x9c64cfb3 0x268b2de0 0x185787af 0xa3f68865 0x473e30a 0x2d02a64 0x7a3b5b70 0x7fa0a094 0xedeae834 0x55afeb6e 0xe81ac092 0x38c182 0xfe6052a1 0x9e9ef848 0x321a1cdf 0x3319d832 0x6a3c2eac 0x1be1ed96 0x8205b730
-userdata 7 0x184f975c 0x3d870a77 0xf6546717 0x278b769b 0x183502b 0xa4d6432 0x29993ad7
+super 58 0x90ac8772 0x96d36285 0x48d153bb 0x3ff8cf9d 0xb29fb470 0x26633f5b 0xe9e3a670 0x19462d6b 0x2e8ac851 0x409a65c 0x14a3e3af 0xdf2afb8 0x3a15f5d1 0xfb457153 0xa0b90e54 0xc6211363 0x53c9982d 0xa3d3e9f5 0xabb1b371 0xb3aafd7a 0x264b2d97 0x98f2950d 0x23c5798e 0xebbf9c9b 0xfb2c1100 0x5a52bf84 0xe34630d1 0x57b0e508 0xe5f4e227 0xcb55d8b5 0x33906fc9 0xcfb4070e 0x68100a65 0x95ee113b 0x8ddf8e3 0xa7eecb19 0xf9304920 0x2d379258 0x8abe5527 0xe1fbd15c 0x5b600597 0xf17fb004 0xd653513a 0xd29367b1 0xe170e523 0xd4361a77 0xd01a84b1 0x57b15e43 0xb98e2313 0x2fb56069 0xfe37e4a5 0xcd21be71 0x3a8f06a6 0xf0311e7f 0xfc40c920 0xb1ae4ec7 0xbb1c455c 0xaf8a21c2
+userdata 5 0x5edc31e8 0x11b6f977 0xd9bf1f96 0xb453e2f7 0xf374a609
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 674.80 MiB | 674.99 MiB | +192.0 KiB | 120 -> 120 |
| `odm` | `main_a` | unchanged | 890.48 MiB | 890.48 MiB | 0 B | 1053 -> 1053 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.84 GiB | 2.88 GiB | +34.18 MiB | 1656 -> 1656 |
| `system` | `main_a` | resized | 664.65 MiB | 664.64 MiB | -8.0 KiB | 3058 -> 3058 |
| `system_dlkm` | `main_a` | resized | 7.12 MiB | 7.10 MiB | -20.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 521.02 MiB | 521.07 MiB | +52.0 KiB | 1651 -> 1657 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | -4.0 KiB | 6024 -> 6024 |
| `vendor_dlkm` | `main_a` | resized | 16.99 MiB | 16.99 MiB | +4.0 KiB | 249 -> 249 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.5.0.UNETRXM` | `OS1.0.6.0.UNETRXM` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `system` | `ro.build.version.security_patch` | changed | `2024-10-01` | `2024-11-01` |

<details>
<summary>Build-metadata property updates (43 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Oct 31 13:43:34 UTC 2024` | `Mon Nov 25 12:32:42 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1730382214` | `1732537962` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Oct 31 13:43:34 UTC 2024` | `Mon Nov 25 12:32:42 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1730382214` | `1732537962` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `product` | `ro.product.build.date` | `Thu Oct 31 13:39:24 UTC 2024` | `Mon Nov 25 12:32:35 UTC 2024` |
| `product` | `ro.product.build.date.utc` | `1730381964` | `1732537955` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_tr/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/missi:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `product` | `ro.product.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `system` | `ro.build.date` | `Thu Oct 31 13:39:22 UTC 2024` | `Mon Nov 25 12:32:34 UTC 2024` |
| `system` | `ro.build.date.utc` | `1730381962` | `1732537954` |
| `system` | `ro.build.description` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.5.0.UNETRXM release-keys` | `missi_phone_global_only64-user 14 UP1A.231005.007 V816.0.6.0.UNETRXM release-keys` |
| `system` | `ro.build.host` | `pangu-build-component-system-296813-9xlmz-1zd7s-zgv3b` | `pangu-build-component-system-342193-3lz85-44002-vmchg` |
| `system` | `ro.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `system` | `ro.system.build.date` | `Thu Oct 31 13:39:22 UTC 2024` | `Mon Nov 25 12:32:34 UTC 2024` |
| `system` | `ro.system.build.date.utc` | `1730381962` | `1732537954` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `system` | `ro.system.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Oct 31 13:43:34 UTC 2024` | `Mon Nov 25 12:32:42 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1730382214` | `1732537962` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Oct 31 13:39:22 UTC 2024` | `Mon Nov 25 12:32:34 UTC 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1730381962` | `1732537954` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Oct 31 13:43:34 UTC 2024` | `Mon Nov 25 12:32:42 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1730382214` | `1732537962` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Oct 31 13:43:34 UTC 2024` | `Mon Nov 25 12:32:42 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1730382214` | `1732537962` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/degas_tr/degas:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Thu Oct 31 13:39:22 UTC 2024` | `Mon Nov 25 12:32:34 UTC 2024` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1730381962` | `1732537954` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.5.0.UNETRXM:user/release-keys` | `Android/missi_phone_global/missi:14/UP1A.231005.007/V816.0.6.0.UNETRXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.5.0.UNETRXM` | `V816.0.6.0.UNETRXM` |

</details>

## VINTF HALs, Features, Init & SELinux

- VINTF HAL manifests: no changes
- Init `.rc` & `fstab`: +0 / -0 / ~0 files
- SELinux policy: types +0/-0, attributes +0/-0, allow rules 23338 -> 23338 (+0), contexts +0/-0

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+1 / -0 / ~38)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apk | `com.xiaomi.touchservice` | added | `14` | +48.4 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `340090000` | 0 B |
| apex | `com.android.virt` | updated | `2` -> `2` | 0 B |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.6` -> `3.6.7.9` | +395.9 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `14` | 0 B |
| apk | `com.android.chrome` | updated | `126.0.6478.71` -> `130.0.6723.86` | +1.93 MiB |
| apk | `com.android.nfc` | updated | `14` -> `14` | -40 B |
| apk | `com.android.thememanager` | updated | `2.6.1.19-global` -> `2.6.2.10-global` | +1.93 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `15.26.37.28.arm64` -> `15.40.34.28.arm64` | +1.79 MiB |
| apk | `com.google.android.trichromelibrary` | updated | `126.0.6478.71` -> `130.0.6723.86` | +33.84 MiB |
| apk | `com.google.android.webview` | updated | `126.0.6478.71` -> `130.0.6723.86` | +928.3 KiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.20` -> `3.1.0.21` | +4.1 KiB |
| apk | `com.miui.aod` | updated | `RELEASE-2130.0.0.0-08121540` -> `RELEASE-2132.0.0.0-11040945` | +8.0 KiB |
| apk | `com.miui.cit` | updated | `0.6.8` -> `0.8.1` | +55.6 KiB |
| apk | `com.miui.cloudbackup` | updated | `1.12.1.6.15.5` -> `1.12.1.6.15.6` | +12.3 KiB |
| apk | `com.miui.cloudservice` | updated | `1.12.0.2.40` -> `1.12.0.2.70` | +168.0 KiB |
| apk | `com.miui.compass` | updated | `15.0.21.0` -> `15.0.23.0` | 0 B |
| apk | `com.miui.gallery` | updated | `3.7.2.2-global` -> `3.7.2.5-global` | +84.2 KiB |
| apk | `com.miui.mediaeditor` | updated | `1.7.7.20.1-global` -> `1.7.7.21-global` | +63.9 KiB |
| apk | `com.miui.micloudsync` | updated | `1.12.0.0.35` -> `1.12.0.0.40` | 0 B |
| apk | `com.miui.miwallpaper` | updated | `3.5.1-ALPHA-10141444` -> `3.5.2-ALPHA-11151734` | -2.1 KiB |
| apk | `com.miui.notes` | updated | `7.7.7` -> `7.8.4` | -1.06 MiB |
| apk | `com.miui.qr` | updated | `2024_08_08_02_39` -> `2024_11_14_17_12` | +3 B |
| apk | `com.miui.screenshot` | updated | `RELEASE-1.4.113-06271450` -> `RELEASE-1.4.122-10151355` | +12.2 KiB |
| apk | `com.miui.securitycenter` | updated | `9.3.4-241022.1.1` -> `9.5.3-241121.1.1` | +28.0 KiB |
| apk | `com.miui.settings.rro.device.type.overlay` | updated | `1.0` -> `1.0` | +208.0 KiB |
| apk | `com.miui.systemui.carriers.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.xiaomi.scanner` | updated | `13.2204.8` -> `13.2204.10` | +1.03 MiB |
| apk | `com.android.externalstorage` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.phone` | updated | `14` -> `14` | 0 B |
| apk | `com.android.providers.contacts` | updated | `14` -> `14` | 0 B |
| apk | `com.android.security.fsverity_metadata.system` | updated | `14` -> `14` | 0 B |
| apk | `com.android.carrierconfig` | updated | `1.0.0` -> `1.0.0` | 0 B |
| apk | `com.android.provision` | updated | `14` -> `14` | +4.0 KiB |
| apk | `com.android.security.fsverity_metadata.system_ext` | updated | `14` -> `14` | 0 B |
| apk | `com.android.settings` | updated | `14` -> `14` | +12.2 KiB |
| apk | `com.android.systemui` | updated | `20230316.0` -> `20230316.0` | +4.0 KiB |
| apk | `com.lbe.security.miui` | updated | `1.8.4` -> `1.8.4` | 0 B |
| apk | `com.miui.rom` | updated | `1.11.0.0` -> `1.11.0.0` | 0 B |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+0 / -0 / 0 DT_NEEDED changed, 3 symbol ABI changed, 18 rebuilt)</summary>

- Symbols changed `vendor/bin/monitor_ee_crash`: +imports (2): `access`, `inotify_rm_watch`
- Symbols changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +exports (2): `VP8LHuffmanTablesAllocate`, `VP8LHuffmanTablesDeallocate`
- Symbols changed `vendor/lib64/libmtkmipc-ril.so`: +exports (1): `_ZN16RtmCatController16handleSimRefreshERKN7android2spI10RfxMessageEE`

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 0 | 0 | 2 | 118 | 0 |
| `odm` | 0 | 0 | 20 | 1033 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 0 | 0 | 107 | 1549 | 79 |
| `system` | 0 | 0 | 261 | 2797 | 243 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 6 | 0 | 116 | 1535 | 105 |
| `vendor` | 0 | 0 | 27 | 5997 | 0 |
| `vendor_dlkm` | 0 | 0 | 239 | 10 | 0 |

> Note: 1 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `kernel_modules:changed_md_list`.
