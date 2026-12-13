# Firmware Diff: `OS3.0.306.0.WNEEUXM` -> `OS4.0.2.0.XNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| Build Date | 2026-09-16 | 2026-11-14 |
| HyperOS | 3.1 | 4.0 |
| Android | 16.0 | 17.0 |
| Security Patch | 2026-09-01 | 2026-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` | `Linux version 6.1.162-android14-11-gddab21e1a7ae-ab16416853` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 8 resized, 1 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=False, dtbo=True, modem=True |
| Functional property changes (metadata churn) | 127 functional (60 build-metadata props) |
| VINTF HAL changes | 380 |
| APKs added / removed / updated | +24 / -11 / ~350 |
| APEX modules added / removed / updated | +4 / -1 / ~34 |
| Partition filesystem entries | +1309 / -1442 / ~5342 (10134 unchanged, 1956 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.157-android14-11-g78a0a76cd7b7-ab15497637` -> `Linux version 6.1.162-android14-11-gddab21e1a7ae-ab16416853`

- **`init_boot.img`**: `ramdisk`: +0 / -0 / ~4 entries
- **`vendor_boot.img`**: cmdline: `bootopt=64S3,32N2,64N2` -> `bootopt=64S3,32N2,64N2 erofs.reserved_pages=64`; `vendor_ramdisk00_type1`: +3 / -1 / ~235 entries; `vendor_ramdisk01_recovery`: +18 / -0 / ~9 entries
- **Kernel modules (`.ko`)**: 516 -> 524 (+9 / -1 / ~515 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Added: `vendor_boot/lib/modules/dynamic_readahead.ko`
- Added: `vendor_boot/lib/modules/mi_wq_dynamic_priority.ko`
- Added: `vendor_boot/lib/modules/node_cache.ko`
- Added: `vendor_dlkm/lib/modules/cpq.ko`
- Added: `vendor_dlkm/lib/modules/lb.ko`
- Added: `vendor_dlkm/lib/modules/mi_mempool.ko`
- Added: `vendor_dlkm/lib/modules/mi_reclaim.ko`
- Added: `vendor_dlkm/lib/modules/os_cpu_perf_actuator.ko`
- Added: `vendor_dlkm/lib/modules/rss_monitor.ko`
- Removed: `vendor_boot/lib/modules/cpq.ko`
- Vermagic group (455 modules in `vendor_boot`, `vendor_dlkm`): `6.1.157-android14-11-g817c5bb85e20 SMP preempt mod_unload modversions aarch64` -> `6.1.162-android14-11-g4b36dc6da5fe SMP preempt mod_unload modversions aarch64`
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
  - ... and 435 more in this group in diff JSON
- Vermagic group (60 modules in `system_dlkm`): `6.1.157-android14-11-g78a0a76cd7b7-ab15497637 SMP preempt mod_unload modversions aarch64` -> `6.1.162-android14-11-gddab21e1a7ae-ab16416853 SMP preempt mod_unload modversions aarch64`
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
<summary>Ramdisk config diffs (7 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -9,15 +9,17 @@
 ro.product.bootimage.name=missi
 ro.product.exaid.supported=false
-ro.bootimage.build.date=Wed Sep 16 21:41:44 CST 2026
-ro.bootimage.build.date.utc=1789566104
-ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys
-ro.bootimage.build.id=BP2A.250605.031.A3
+ro.bootimage.build.date=Sat Nov 14 00:41:24 CST 2026
+ro.bootimage.build.date.utc=1794588084
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:17/CP2A.260605.016/OS4.0.2.0.XNEEUXM:user/release-keys
+ro.bootimage.build.id=CP2A.260605.016
+ro.bootimage.build.uuid=cHNyxucc2lKXszZULRjG4bl8Y7iMh1LWFz79IYmrJjE
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS3.0.306.0.WNEEUXM
-ro.bootimage.build.version.release=16
-ro.bootimage.build.version.release_or_codename=16
-ro.bootimage.build.version.sdk=36
-ro.bootimage.build.version.sdk_full=36.0
+ro.bootimage.build.version.incremental=OS4.0.2.0.XNEEUXM
+ro.bootimage.build.version.release=17
+ro.bootimage.build.version.release_or_codename=17
+ro.bootimage.build.version.sdk=37
+ro.bootimage.build.version.sdk_full=37.0
 # end of file
 
+
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_file_contexts
+++ b/vendor_ramdisk00_type1:vendor_file_contexts
@@ -122,4 +122,5 @@
 /(vendor|odm|system/vendor)/etc/charger(/.*)?       u:object_r:batteryantiaging_cfg_file:s0
 /(vendor|system/vendor|odm)/bin/hw/mfp-daemon   u:object_r:hal_fingerprint_default_exec:s0
+/(vendor|system/vendor)/bin/hw/snapshot_clear                         u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/nvram_agent_binder                                     u:object_r:mtk_hal_nvramagent_exec:s0
 /(vendor|system/vendor)/bin/hw/camerahalserver                                              u:object_r:mtk_hal_camera_exec:s0
@@ -128,4 +129,5 @@
 /(odm|vendor|system/vendor)/bin/init_thh_mitee     u:object_r:hal_mtdservice_default_exec:s0
 /(odm|vendor/odm|system/vendor)/bin/mrmd_mitee     u:object_r:hal_mrm_default_exec:s0
+/(vendor|system/vendor)/bin/hw/memoryCloudCtrl                          u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/install-recovery\.sh                              u:object_r:vendor_install_recovery_exec:s0
 /(vendor|system/vendor)/lib(64)?/libhwbinder.so u:object_r:same_process_hal_file:s0
@@ -173,4 +175,5 @@
 /(odm|vendor|system/vendor)/bin/vendor\.xiaomi\.hardware\.otrpagent2   u:object_r:hal_otrpagent_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.qti\.sla\.service\@1\.0-service u:object_r:hal_slaservice_qti_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.fbo-service     u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.atrace@1\.0-service         u:object_r:hal_atrace_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.gatekeeper-service          u:object_r:hal_gatekeeper_default_exec:s0
@@ -185,4 +188,5 @@
 /(vendor|system/vendor)/bin/hw/vendor\.nxp\.hardware\.nfc@1\.2-service     u:object_r:hal_nfc_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.weaver-service\.nxp          u:object_r:hal_weaver_default_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.swap-service     u:object_r:hal_swap_default_exec:s0
 /(vendor|odm)/bin/hw/vendor\.novatek\.hardware\.visdisplaysrv-service u:object_r:hal_visdisplaysrv_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.evs(.*)?          u:object_r:hal_evs_default_exec:s0
@@ -217,5 +221,4 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.media\.c2@1\.2-mediatek                   u:object_r:mtk_hal_c2_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.cld@1.0-service     u:object_r:hal_cld_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.fbo@1.0-service     u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.can-service  u:object_r:hal_can_socketcan_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.gatekeeper@1\.0-service     u:object_r:hal_gatekeeper_default_exec:s0
@@ -230,5 +233,4 @@
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.micharge-service     u:object_r:hal_micharge_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.xiaomi\.hardware\.mimd@1\.0-service      u:object_r:hal_mimd_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.swap@1.0-service     u:object_r:hal_swap_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.input\.processor-service     u:object_r:hal_input_processor_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.power\.stats@1\.0-service   u:object_r:hal_power_stats_default_exec:s0
@@ -1013,4 +1015,5 @@
 /dev/block/by-name/lk(_[ab])?                       u:object_r:lk_block_device:s0
 /dev/block/by-name/gz([12]|_[ab])                   u:object_r:gz_block_device:s0
+/vendor/bin/hw/vendor.xiaomi.hardware.uniperf-service u:object_r:hal_uniperf_default_exec:s0
 /dev/block/by-name/dpm.*                            u:object_r:dpm_block_device:s0
 /data/vendor/t6/tkcore.log u:object_r:tkcore_log_file:s0
@@ -1231,6 +1234,22 @@
 /vendor/firmware/valhall-1691526.wa u:object_r:same_process_hal_file:s0
 /sys/devices/platform/fingerprint(/.*)?         u:object_r:vendor_sysfs_fp:s0
-/sys/devices/platform/soc/1d84000.ufshc/ufseua(/.*)?    u:object_r:sysfs_memory:s0
-/sys/devices/platform/soc/112b0000.ufshci/ufseua(/.*)?  u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/1d84000.ufshc/ufseua(/.*)?		      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/1d84000.ufshc/ufssnapshot(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/1d84000.ufshc/ufs_monitor(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/112b0000.ufshci/ufseua(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufseua(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/e1a40000.dwc_ufs/ufseua(/.*)?	              u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/cc340000.dwc_ufs/ufseua(/.*)?	              u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufscld/frag_level                       u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/112b0000.ufshci/ufssnapshot(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufssnapshot(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/112b0000.ufshci/ufs_monitor(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufs_monitor(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/e1a40000.dwc_ufs/ufssnapshot(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/cc340000.dwc_ufs/ufssnapshot(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/e1a40000.dwc_ufs/ufs_monitor(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/cc340000.dwc_ufs/ufs_monitor(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/attributes/wb_cur_buf                   u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/attributes/wb_avail_buf                 u:object_r:sysfs_memory:s0
 /sys/devices/platform/soc/11d04000.i2c/i2c-7/7-0055/power_supply/bms(/.*)?  	u:object_r:sysfs_usb_supply:s0
 /sys/devices/platform/soc/11012000.spi2/spi_master/spi2/spi2.0/wakeup(/.*)?   u:object_r:sysfs_wakeup:s0
@@ -1243,4 +1262,5 @@
 /sys/devices/platform/soc/11d04000.i2c/i2c-7/7-0066/power_supply/cp_master(/.*)?		u:object_r:sysfs_ti_battery:s0
 /sys/devices/platform/soc/11d04000.i2c/i2c-7/7-0065/power_supply/cp_master(/.*)?		u:object_r:sysfs_ti_battery:s0
+/sys/devices/platform/soc/16810000.ufshci/geometry_descriptor/raw_device_capacity u:object_r:sysfs_memory:s0
 /sys/devices/platform/soc/11280000.i2c/i2c-5/5-0034/11280000.i2c:mt6375@34:mtk_gauge/power_supply/battery(/.*)?                      u:object_r:sysfs_battery_supply:s0
 /sys/bus/i2c/drivers/awinic_haptic/[0-9]+-00+[a-z0-9]+[a-z0-9]/f0_value  u:object_r:sysfs_f0_value:s0
@@ -1314,4 +1334,5 @@
 /dev/camlog                       u:object_r:camlog_device:s0
 /dev/tz_vfs      u:object_r:teei_vfs_device:s0
+/dev/xr_fbt           u:object_r:xr_fbt_device:s0
 /dev/nq-nci                                 u:object_r:nfc_device:s0
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_property_contexts
+++ b/vendor_ramdisk00_type1:vendor_property_contexts
@@ -912,4 +912,14 @@
 # MIUI ADD: Kernel_32bitTranslate
 ro.vendor.mi_fake_32bit_support                   u:object_r:vendor_mi_32bit_prop:s0
+
+# MIUI ADD: Stability_StabilityEnhance s2_reboot_time
+ro.vendor.s2_reboot_time u:object_r:vendor_stability_s2_prop:s0
+# END Stability_StabilityEnhance s2_reboot_time
+
+# MIUI ADD: WIFI_BugFixUpstream
+ro.vendor.ril.oem.wifimac    u:object_r:vendor_ril_oem_prop:s0
+# END WIFI_BugFixUpstream
+
+ro.vendor.ril.oem.btmac    u:object_r:vendor_ril_oem_prop:s0
 
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
@@ -1501,8 +1511,12 @@
 #line 1 "vendor/xiaomi/proprietary/memory_tools/mi_ric/sepolicy/common/property_contexts"
 vendor.mi_ric.is.valid                             u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.dfq.ctrl                             u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.ctrl                              u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.starttime                         u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.worktime                          u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.workgap                           u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.initialized                          u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.upload                               u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.start				   u:object_r:vendor_mi_ric_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1510,4 +1524,8 @@
 vendor.ffu.is.valid     u:object_r:vendor_ffu_prop:s0
 vendor.ffu.is.start     u:object_r:vendor_ffu_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "vendor/xiaomi/proprietary/memory_fbo/fbo/aidl/default/sepolicy/property_contexts"
+persist.vendor.memory.fbo2status        u:object_r:vendor_fbo_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1525,4 +1543,10 @@
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
+#line 1 "vendor/xiaomi/proprietary/uniperf/sepolicy/mtk/platform_common/property_contexts"
+# for uniperf log debug level
+persist.vendor.uniperf.debug.loglevel u:object_r:vendor_uniperf_debug:s0
+
+# for uniperf trace debug
+persist.vendor.uniperf.debug.trace u:object_r:vendor_uniperf_debug:s0
 #line 1 "system/sepolicy/reqd_mask/property_contexts"
 # empty property_contexts file - this file is used to generate an empty
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_service_contexts
+++ b/vendor_ramdisk00_type1:vendor_service_contexts
@@ -174,6 +174,9 @@
 android.hardware.vibrator.IVibrator/vibratorfeature                          u:object_r:hal_vibrator_service:s0
 sla_management                                       u:object_r:sla_service:s0
+vendor.xiaomi.hardware.fbo.IFbo/default   u:object_r:hal_fbo_service:s0
+vendor.xiaomi.hardware.swap.ISwap/default   u:object_r:hal_swap_service:s0
 vendor.xiaomi.cit.wifi.IWifiService/default  u:object_r:hal_cit_wifi_service:s0
 vendor.novatek.hardware.visdisplaysrv.IVisdisplaysrv/default         u:object_r:hal_visdisplaysrv_service:s0
 vendor.xiaomi.hardware.videoservice.IVideoService/default   u:object_r:hal_videoservice_service:s0
+vendor.xiaomi.hardware.uniperf.IUniperf/default u:object_r:hal_uniperf_service:s0
 vendor.xiaomi.hardware.seaaudio.ISeaAudio/default                       u:object_r:hal_seaaudio_service:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_file_contexts
+++ b/vendor_ramdisk01_recovery:vendor_file_contexts
@@ -122,4 +122,5 @@
 /(vendor|odm|system/vendor)/etc/charger(/.*)?       u:object_r:batteryantiaging_cfg_file:s0
 /(vendor|system/vendor|odm)/bin/hw/mfp-daemon   u:object_r:hal_fingerprint_default_exec:s0
+/(vendor|system/vendor)/bin/hw/snapshot_clear                         u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/nvram_agent_binder                                     u:object_r:mtk_hal_nvramagent_exec:s0
 /(vendor|system/vendor)/bin/hw/camerahalserver                                              u:object_r:mtk_hal_camera_exec:s0
@@ -128,4 +129,5 @@
 /(odm|vendor|system/vendor)/bin/init_thh_mitee     u:object_r:hal_mtdservice_default_exec:s0
 /(odm|vendor/odm|system/vendor)/bin/mrmd_mitee     u:object_r:hal_mrm_default_exec:s0
+/(vendor|system/vendor)/bin/hw/memoryCloudCtrl                          u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/install-recovery\.sh                              u:object_r:vendor_install_recovery_exec:s0
 /(vendor|system/vendor)/lib(64)?/libhwbinder.so u:object_r:same_process_hal_file:s0
@@ -169,4 +171,5 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.nqnfc-service\.nxp               u:object_r:hal_nfc_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.qti\.sla\.service\@1\.0-service u:object_r:hal_slaservice_qti_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.fbo-service     u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.atrace@1\.0-service         u:object_r:hal_atrace_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.gatekeeper-service          u:object_r:hal_gatekeeper_default_exec:s0
@@ -181,4 +184,5 @@
 /(vendor|system/vendor)/bin/hw/vendor\.nxp\.hardware\.nfc@1\.2-service     u:object_r:hal_nfc_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.weaver-service\.nxp          u:object_r:hal_weaver_default_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.swap-service     u:object_r:hal_swap_default_exec:s0
 /(vendor|odm)/bin/hw/vendor\.novatek\.hardware\.visdisplaysrv-service u:object_r:hal_visdisplaysrv_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.evs(.*)?          u:object_r:hal_evs_default_exec:s0
@@ -213,5 +217,4 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.media\.c2@1\.2-mediatek                   u:object_r:mtk_hal_c2_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.cld@1.0-service     u:object_r:hal_health_storage_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.fbo@1.0-service     u:object_r:hal_fbo_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.can-service  u:object_r:hal_can_socketcan_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.gatekeeper@1\.0-service     u:object_r:hal_gatekeeper_default_exec:s0
@@ -226,5 +229,4 @@
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.micharge-service     u:object_r:hal_micharge_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.xiaomi\.hardware\.mimd@1\.0-service      u:object_r:hal_mimd_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.swap@1.0-service     u:object_r:hal_swap_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.input\.processor-service     u:object_r:hal_input_processor_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.power\.stats@1\.0-service   u:object_r:hal_power_stats_default_exec:s0
@@ -1008,4 +1010,5 @@
 /dev/block/by-name/lk(_[ab])?                       u:object_r:lk_block_device:s0
 /dev/block/by-name/gz([12]|_[ab])                   u:object_r:gz_block_device:s0
+/vendor/bin/hw/vendor.xiaomi.hardware.uniperf-service u:object_r:hal_uniperf_default_exec:s0
 /dev/block/by-name/dpm.*                            u:object_r:dpm_block_device:s0
 /data/vendor/t6/tkcore.log u:object_r:tkcore_log_file:s0
@@ -1226,6 +1229,22 @@
 /vendor/firmware/valhall-1691526.wa u:object_r:same_process_hal_file:s0
 /sys/devices/platform/fingerprint(/.*)?         u:object_r:vendor_sysfs_fp:s0
-/sys/devices/platform/soc/1d84000.ufshc/ufseua(/.*)?    u:object_r:sysfs_memory:s0
-/sys/devices/platform/soc/112b0000.ufshci/ufseua(/.*)?  u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/1d84000.ufshc/ufseua(/.*)?		      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/1d84000.ufshc/ufssnapshot(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/1d84000.ufshc/ufs_monitor(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/112b0000.ufshci/ufseua(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufseua(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/e1a40000.dwc_ufs/ufseua(/.*)?	              u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/cc340000.dwc_ufs/ufseua(/.*)?	              u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufscld/frag_level                       u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/112b0000.ufshci/ufssnapshot(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufssnapshot(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/112b0000.ufshci/ufs_monitor(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/ufs_monitor(/.*)?  	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/e1a40000.dwc_ufs/ufssnapshot(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/cc340000.dwc_ufs/ufssnapshot(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/e1a40000.dwc_ufs/ufs_monitor(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/cc340000.dwc_ufs/ufs_monitor(/.*)?	      u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/attributes/wb_cur_buf                   u:object_r:sysfs_memory:s0
+/sys/devices/platform/soc/16810000.ufshci/attributes/wb_avail_buf                 u:object_r:sysfs_memory:s0
 /sys/devices/platform/soc/11d04000.i2c/i2c-7/7-0055/power_supply/bms(/.*)?  	u:object_r:sysfs_usb_supply:s0
 /sys/devices/platform/soc/11012000.spi2/spi_master/spi2/spi2.0/wakeup(/.*)?   u:object_r:sysfs_wakeup:s0
@@ -1238,4 +1257,5 @@
 /sys/devices/platform/soc/11d04000.i2c/i2c-7/7-0066/power_supply/cp_master(/.*)?		u:object_r:sysfs_ti_battery:s0
 /sys/devices/platform/soc/11d04000.i2c/i2c-7/7-0065/power_supply/cp_master(/.*)?		u:object_r:sysfs_ti_battery:s0
+/sys/devices/platform/soc/16810000.ufshci/geometry_descriptor/raw_device_capacity u:object_r:sysfs_memory:s0
 /sys/devices/platform/soc/11280000.i2c/i2c-5/5-0034/11280000.i2c:mt6375@34:mtk_gauge/power_supply/battery(/.*)?                      u:object_r:sysfs_battery_supply:s0
 /sys/bus/i2c/drivers/awinic_haptic/[0-9]+-00+[a-z0-9]+[a-z0-9]/f0_value  u:object_r:sysfs_f0_value:s0
@@ -1309,4 +1329,5 @@
 /dev/camlog                       u:object_r:camlog_device:s0
 /dev/tz_vfs      u:object_r:teei_vfs_device:s0
+/dev/xr_fbt           u:object_r:xr_fbt_device:s0
 /dev/nq-nci                                 u:object_r:nfc_device:s0
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_property_contexts
+++ b/vendor_ramdisk01_recovery:vendor_property_contexts
@@ -912,4 +912,14 @@
 # MIUI ADD: Kernel_32bitTranslate
 ro.vendor.mi_fake_32bit_support                   u:object_r:vendor_mi_32bit_prop:s0
+
+# MIUI ADD: Stability_StabilityEnhance s2_reboot_time
+ro.vendor.s2_reboot_time u:object_r:vendor_stability_s2_prop:s0
+# END Stability_StabilityEnhance s2_reboot_time
+
+# MIUI ADD: WIFI_BugFixUpstream
+ro.vendor.ril.oem.wifimac    u:object_r:vendor_ril_oem_prop:s0
+# END WIFI_BugFixUpstream
+
+ro.vendor.ril.oem.btmac    u:object_r:vendor_ril_oem_prop:s0
 
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
@@ -1495,8 +1505,12 @@
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/memory_tools/mi_ric/sepolicy/common/property_contexts"
 vendor.mi_ric.is.valid                             u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.dfq.ctrl                             u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.ctrl                              u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.starttime                         u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.worktime                          u:object_r:vendor_mi_ric_prop:s0
 vendor.mi_ric.io.workgap                           u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.initialized                          u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.upload                               u:object_r:vendor_mi_ric_prop:s0
+vendor.mi_ric.start				   u:object_r:vendor_mi_ric_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1504,4 +1518,8 @@
 vendor.ffu.is.valid     u:object_r:vendor_ffu_prop:s0
 vendor.ffu.is.start     u:object_r:vendor_ffu_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/memory_fbo/fbo/aidl/default/sepolicy/property_contexts"
+persist.vendor.memory.fbo2status        u:object_r:vendor_fbo_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1519,4 +1537,10 @@
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/uniperf/sepolicy/mtk/platform_common/property_contexts"
+# for uniperf log debug level
+persist.vendor.uniperf.debug.loglevel u:object_r:vendor_uniperf_debug:s0
+
+# for uniperf trace debug
+persist.vendor.uniperf.debug.trace u:object_r:vendor_uniperf_debug:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/system/sepolicy/reqd_mask/property_contexts"
 # empty property_contexts file - this file is used to generate an empty
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_service_contexts
+++ b/vendor_ramdisk01_recovery:vendor_service_contexts
@@ -170,6 +170,9 @@
 android.hardware.vibrator.IVibrator/vibratorfeature                          u:object_r:hal_vibrator_service:s0
 sla_management                                       u:object_r:sla_service:s0
+vendor.xiaomi.hardware.fbo.IFbo/default   u:object_r:hal_fbo_service:s0
+vendor.xiaomi.hardware.swap.ISwap/default   u:object_r:hal_swap_service:s0
 vendor.xiaomi.cit.wifi.IWifiService/default  u:object_r:hal_cit_wifi_service:s0
 vendor.novatek.hardware.visdisplaysrv.IVisdisplaysrv/default         u:object_r:hal_visdisplaysrv_service:s0
 vendor.xiaomi.hardware.videoservice.IVideoService/default   u:object_r:hal_videoservice_service:s0
+vendor.xiaomi.hardware.uniperf.IUniperf/default u:object_r:hal_uniperf_service:s0
 vendor.xiaomi.hardware.seaaudio.ISeaAudio/default                       u:object_r:hal_seaaudio_service:s0
```

</details>

- **`dtbo_0`**: changed (86.4 KiB -> 86.4 KiB; +0 / -0 nodes, 1 property delta; subsystems: power)

<details>
<summary>DTS unified diff for dtbo_0</summary>

```diff
--- a/dtbo_0.dts
+++ b/dtbo_0.dts
@@ -3598,4 +3598,5 @@
 
 		__overlay__ {
+			power-off-time-sec = <0x01>;
 
 			home {
```

</details>
- **`vendor_boot_dtb_0`**: unchanged

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `54e519db3979` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `83402f66e561` | - |
| `images/audio_dsp.img` | changed | 7.37 MiB | 7.37 MiB | 0 B | `e1c1c888793d` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `3f6c9dae8119` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `50ab82f0cac7` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `d6bcefedf606` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `517497f99aa4` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `b6da40d69be5` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `9fc6c7fa5266` | - |
| `images/crclist.txt` | changed | 580 B | 579 B | -1 B | `89885713bfce` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `55c6786a7daa` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `e036529badba` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `daf0d05477dd` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `5772e0f760e0` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `d20850fdfd64` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `84860620ce15` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `83b302b43349` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | -16 B | `dc0a52d9518b` | `84c6ff760_202609161344` -> `7480ba38c_202611131641` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `8ebc4aca3946` | - |
| `images/mcf_ota.img` | changed | 31.98 MiB | 31.98 MiB | 0 B | `672d7b84213c` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `d2e352947858` | - |
| `images/modem.img` | changed | 87.35 MiB | 87.37 MiB | +16.6 KiB | `e46241a6fef2` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P39_2026` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P42`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P42_2026` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `46d5c4952974` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `92fcbe270da3` | - |
| `images/preloader_degas.bin` | changed | 732.9 KiB | 732.9 KiB | -64 B | `1f508bba9741` | `20260916-134459` -> `20261113-164119` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `2dc84b20e9a8` | - |
| `images/scp.img` | changed | 3.19 MiB | 3.19 MiB | 0 B | `0aa019a134bb` | - |
| `images/sparsecrclist.txt` | changed | 856 B | 878 B | +22 B | `166a60e90a27` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `84adb35aa7eb` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `7ce5568ba559` | - |
| `images/super.img` | changed | 8.33 GiB | 8.50 GiB | +168.62 MiB | `19b20a9851bf` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `d408d542a05d` | - |
| `images/userdata.img` | changed | 964.65 MiB | 964.65 MiB | 0 B | `7da4f110a9e1` | - |
| `images/vbmeta.img` | changed | 12.0 KiB | 12.0 KiB | 0 B | `efd8c2056c31` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `faa594a16f40` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `8552e64a67cf` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `12e184dc434f` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `780674b0c399` | - |
| `misc.txt` | changed | 158 B | 154 B | -4 B | `d63e0a7bebb4` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xd4418c70
-init_boot_a 0x79a031dd
-mcupm_a 0xb9845e6f
-mcf_ota_a 0x79eb8fcd
-gz_a 0x64244295
-spmfw_a 0x271059f
-mvpu_algo_a 0x5465d749
-pi_img_a 0x36e553eb
-connsys_bt_a 0x2925cb57
-connsys_gnss_a 0x8315b7d2
-vbmeta_vendor_a 0xd1503092
-connsys_wifi_a 0x945615f3
-preloader2 0x5c5c2101
-dtbo_a 0x5ebde3bd
-gpueb_a 0x45027be7
-vbmeta_a 0x1b6ea1c7
-scp_a 0x77f54cd6
-boot_a 0x46a51747
-preloader1 0x5c5c2101
-lk_a 0x37a27fa7
-ccu_a 0x7e69c0bb
-vcp_a 0xfdf7e87e
-apusys_a 0x568a8045
-dpm_a 0xc4f10d2f
-sspm_a 0x25855796
-tee_a 0x30e961c1
-vbmeta_system_a 0xff7b8c07
-logo_a 0xf5f0c42e
+vendor_boot_a 0x39a984e2
+init_boot_a 0x7abe4f7a
+mcupm_a 0xac51a7a3
+mcf_ota_a 0xb00aed5f
+gz_a 0xe8485592
+spmfw_a 0x30b65a14
+mvpu_algo_a 0x4114c7cc
+pi_img_a 0x3d5763d4
+connsys_bt_a 0xa38a5fe2
+connsys_gnss_a 0x93012aff
+vbmeta_vendor_a 0xdfbe57af
+connsys_wifi_a 0xc8f70bbf
+preloader2 0x394f317e
+dtbo_a 0x2a4f4d7a
+gpueb_a 0xec9adb1
+vbmeta_a 0xb198fcea
+scp_a 0xf07d1876
+boot_a 0xf7d0e708
+preloader1 0x394f317e
+lk_a 0x89bf673f
+ccu_a 0xdd7a7a51
+vcp_a 0xac010d32
+apusys_a 0x99e3a8a2
+dpm_a 0xfd9d6dac
+sspm_a 0xcfaf10f5
+tee_a 0xfcf99d1e
+vbmeta_system_a 0x7e4f0ada
+logo_a 0x8005d24
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 67 0x19f44714 0x80471780 0x12e95cd6 0x6531fc0 0x40b78aa9 0x84e805d1 0xb8c48c41 0x2b287cc6 0x4773bfb6 0xeefe6843 0xa3cfb56c 0x45127610 0xfd3e43d4 0x6e3f141d 0x7b9df96 0xde0c35d0 0xa4319052 0x159a66dd 0x6baae409 0xc6c79e28 0x380adfd4 0x95b60572 0xd90a712e 0x3953a7aa 0x62a4d68 0x9ad17471 0x3f6b46d3 0xe5a1bb26 0x2da860b6 0x1bd47251 0x7f520d9a 0xce145017 0x9ee126eb 0x5446e99f 0xf88813be 0x2d0bf2d3 0x6b7fb0d2 0xcb68fc9c 0x45a24d4a 0xe4e33cc5 0x191d46d2 0x24e418e6 0x14197972 0xd3a36bf4 0x77909435 0x23f38349 0x67c2b4c5 0x6ff1dc2a 0x489b1b4a 0x77c99bce 0xe0632096 0x4ca0e5bc 0x26ed1f63 0x9c83c6e7 0x59823361 0x56f085b9 0xa7fc226 0x6bdfabfd 0xf09250a1 0xa5b587f6 0x496289b3 0xbd603454 0x472d0d17 0x8e44213a 0x4bc87f96 0x95df8de1 0x77db81fb
-userdata 8 0xb93b61e6 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
+super 69 0x2047a06e 0xfc188d1d 0x4b961a70 0x28e7b24a 0xd351b92f 0x71368def 0x63f2aa6e 0x84f4b554 0xf2298e42 0x7fa9d98b 0x3b939ae2 0xaa33facc 0x717260ee 0xa44c381f 0x9f70edd4 0xb5dbe394 0x61a32b93 0xfbca000c 0x6238af2 0x7fe05940 0x4e763633 0xccec9487 0xf6ce6bb8 0x29ad5033 0x557e2a16 0x8b74899e 0x52d14acc 0x6d022c09 0xc6c617b1 0x9e41fb83 0xbe001471 0x59b0135f 0x8d93034a 0x377c1c4f 0xe22e63e1 0xc4aee8a 0x79465741 0x404dcbaf 0x383f6d63 0x9cb1a55 0x30e03f08 0x29f4883d 0x78f6ad03 0x919e6da1 0x152cb933 0xd45bbb9b 0xa1743ffe 0x33c45de1 0xd9ec215e 0xc980fbaf 0x7ae378bb 0xc3c20945 0x68c09202 0xecbecfe6 0x9c94a6f2 0xe76f299 0xc633b448 0x7ad667cd 0xf9e8fa0e 0xa0ea2ea4 0xc29ac5a5 0x1293e651 0xa1ae78d0 0x8f1d22f8 0xfad2ab42 0xc922be2c 0xd0e87d42 0xa59d2d9f 0x9d4c5121
+userdata 8 0x785969cd 0xc0845a57 0x65778157 0x378443db 0x62f91ee1 0xceb28691 0xf5ca01b4 0x1bdc882c
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 889.23 MiB | 965.83 MiB | +76.60 MiB | 380 -> 411 |
| `mi_product` | `main_a` | added | - | 340.0 KiB | +340.0 KiB | 0 -> 22 |
| `odm` | `main_a` | resized | 895.48 MiB | 895.54 MiB | +52.0 KiB | 1181 -> 1185 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.28 GiB | 3.71 GiB | +442.64 MiB | 1851 -> 1924 |
| `system` | `main_a` | resized | 839.61 MiB | 912.03 MiB | +72.42 MiB | 4225 -> 4669 |
| `system_dlkm` | `main_a` | resized | 7.13 MiB | 7.14 MiB | +8.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 908.62 MiB | 986.64 MiB | +78.02 MiB | 2896 -> 3036 |
| `vendor` | `main_a` | resized | 1.60 GiB | 1.11 GiB | -501.00 MiB | 6056 -> 5203 |
| `vendor_dlkm` | `main_a` | resized | 17.20 MiB | 17.37 MiB | +168.0 KiB | 253 -> 259 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `bluetooth.device_id.product_id` | added | - | `0x1200` |
| `mi_ext` | `bluetooth.device_id.vendor_id` | added | - | `0x038F` |
| `mi_ext` | `persist.sys.enable_rtmode_uclamp` | added | - | `true` |
| `mi_ext` | `persist.sys.enable_sched_gpu_threads` | added | - | `true` |
| `mi_ext` | `persist.sys.power_mode_support` | added | - | `true` |
| `mi_ext` | `persist.sys.pre_startup` | added | - | `true` |
| `mi_ext` | `persist.sys.rebootdialog` | added | - | `true` |
| `mi_ext` | `persist.sys.smartpower.limit.max.refresh.rate` | added | - | `120` |
| `mi_ext` | `persist.sys.stability.smartfocusio.v1` | added | - | `on` |
| `mi_ext` | `persist.sys.stability.smartfocusio.v3` | added | - | `on` |
| `mi_ext` | `persist.vendor.connsys.coredump.mode` | added | - | `1` |
| `mi_ext` | `persist.vendor.vonr_setting_support` | added | - | `1` |
| `mi_ext` | `ro.ai.os.version.code` | changed | `4` | `7` |
| `mi_ext` | `ro.ai.os.version.name` | changed | `OS3.1` | `OS4.0` |
| `mi_ext` | `ro.build.version.smr_baseversion` | removed | `OS3.0.305.0.WNEEUXM` | - |
| `mi_ext` | `ro.logd.size.crash` | added | - | `256K` |
| `mi_ext` | `ro.logd.size.events` | added | - | `1M` |
| `mi_ext` | `ro.logd.size.kernel` | added | - | `64K` |
| `mi_ext` | `ro.logd.size.security` | added | - | `64K` |
| `mi_ext` | `ro.mi.os.version.code` | changed | `3` | `4` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `mi_ext` | `ro.mi.os.version.name` | changed | `OS3.0` | `OS4.0` |
| `mi_ext` | `ro.mi.xms.version.incremental` | changed | `C09` | `D02` |
| `mi_ext` | `ro.vendor.build.ab_ota_partitions` | added | - | `apusys,audio_dsp,boot,ccu,connsys_bt,connsys_gnss,connsys_wifi,countrycode,dpm,dtbo,gpueb,gz,init_boot,lk,logo,mcf_ota,mcupm,modem,mvpu_algo,odm,odm_dlkm,pi_img,preloader_raw,product,scp,spmfw,sspm,system,system_dlkm,system_ext,tee,vbmeta,vbmeta_system,vbmeta_vendor,vcp,vendor,vendor_boot,vendor_dlkm,mi_product,mi_ext` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `24` | `25` |
| `mi_ext` | `setupwizard.feature.enable_restore_anytime` | added | - | `true` |
| `mi_product` | `ro.mi.version.mi_product` | added | - | `empty` |
| `odm` | `persist.vendor.touchfeature.ticketgrab.enable` | removed | `true` | - |
| `odm` | `ro.miui.support.enable_lite_factory_reset` | added | - | `1` |
| `odm` | `ro.miui.support.sensor.stuck_detect` | added | - | `true` |
| `odm` | `ro.vendor.display.uiservice.enable` | added | - | `true` |
| `odm` | `ro.vendor.display.uiservice_track.enable` | added | - | `true` |
| `odm` | `ro.vendor.s2_reboot_time` | added | - | `11` |
| `product` | `bluetooth.device_id.product_id` | added | - | `0x1200` |
| `product` | `bluetooth.device_id.vendor_id` | added | - | `0x038F` |
| `product` | `dalvik.vm.usap_pool_size_max` | added | - | `2` |
| `product` | `persist.berserk.mode.support` | removed | `true` | - |
| `product` | `persist.iorapd.log.verbose` | added | - | `false` |
| `product` | `persist.iorapd.preRead_timeout_ms` | added | - | `1000` |
| `product` | `persist.sys.computilityV2.cpulevel` | added | - | `2` |
| `product` | `persist.sys.computilityV2.devicelevel` | added | - | `2` |
| `product` | `persist.sys.computilityV2.gpulevel` | added | - | `2` |
| `product` | `persist.sys.computilityV2.version` | added | - | `2026` |
| `product` | `persist.sys.miui_animator_sched.bigcores` | changed | `4-6` | `4-7` |
| `product` | `persist.sys.remote_to_recents` | added | - | `true` |
| `product` | `persist.sys.stability.MultiCacheEnable` | added | - | `true` |
| `product` | `persist.sys.stability.PrereadEnable` | changed | `false` | `true` |
| `product` | `persist.sys.stability.SmartCacheEnable` | added | - | `true` |
| `product` | `persist.sys.stability.node_cache` | added | - | `on` |
| `product` | `persist.sys.stability.smartfocusio.v1` | added | - | `on` |
| `product` | `persist.sys.stability.smartfocusio.v3` | added | - | `on` |
| `product` | `ro.appsearch.feature.enable_isolated_storage` | removed | `""` | - |
| `product` | `ro.build.type` | added | - | `user` |
| `product` | `ro.build.version.all_codenames` | added | - | `REL` |
| `product` | `ro.build.version.codename` | added | - | `REL` |
| `product` | `ro.build.version.known_codenames` | added | - | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake,VanillaIceCream,Baklava,CANARY,CinnamonBun` |
| `product` | `ro.build.version.min_supported_target_sdk` | added | - | `28` |
| `product` | `ro.build.version.preview_sdk` | added | - | `0` |
| `product` | `ro.build.version.preview_sdk_fingerprint` | added | - | `REL` |
| `product` | `ro.build.version.release` | added | - | `17` |
| `product` | `ro.build.version.release_or_codename` | added | - | `17` |
| `product` | `ro.build.version.release_or_preview_display` | added | - | `17` |
| `product` | `ro.build.version.sdk` | added | - | `37` |
| `product` | `ro.build.version.sdk_full` | added | - | `37.0` |
| `product` | `ro.build.version.security_patch` | added | - | `2026-11-01` |
| `product` | `ro.com.google.gmsversion` | changed | `16_202603` | `17_202608` |
| `product` | `ro.config.miui_otamonitor_enable` | added | - | `true` |
| `product` | `ro.mi.os.logs.romtype` | added | - | `commercial` |
| `product` | `ro.product.ab_ota_partitions` | changed | `init_boot,product,system,system_ext,vendor` | `init_boot,product,system,system_ext` |
| `product` | `ro.product.build.16k_page.enabled` | removed | `false` | - |
| `product` | `ro.product.build.version.release` | changed | `16` | `17` |
| `product` | `ro.product.build.version.release_or_codename` | changed | `16` | `17` |
| `product` | `ro.product.build.version.sdk` | changed | `36` | `37` |
| `product` | `ro.product.build.version.sdk_full` | changed | `36.0` | `37.0` |
| `product` | `ro.product.cpu.abi` | added | - | `arm64-v8a` |
| `product` | `ro.product.locale` | added | - | `en-GB` |
| `product` | `ro.wifi.channels` | added | - | `""` |
| `product` | `setupwizard.theme` | changed | `glif_v3_light` | `glif_expressive` |
| `product` | `traced.relay_producer_port` | added | - | `vsock://-1:2010` |
| `system` | `apexd.config.compressed_apex` | added | - | `true` |
| `system` | `dalvik.vm.image-dex2oat-Xmx` | changed | `64m` | `512m` |
| `system` | `hwservicemanager.always_sets_disabled` | added | - | `true` |
| `system` | `hypervisor.memory_share.supported` | added | - | `true` |
| `system` | `persist.pcc.audit_mode.batching.enabled` | added | - | `1` |
| `system` | `persist.pcc.audit_mode.batching.flush_time_ms` | added | - | `10000` |
| `system` | `persist.pcc.audit_mode.batching.max_batch_size` | added | - | `100` |
| `system` | `persist.pcc.audit_mode.enabled` | added | - | `0` |
| `system` | `persist.pcc.audit_mode.max_log_file_size_kb` | added | - | `10240` |
| `system` | `persist.pcc.audit_mode.max_log_files` | added | - | `10` |
| `system` | `persist.sys.gps.selfRecovery` | removed | `3` | - |
| `system` | `persist.vendor.bluetooth.le.scan.bypass` | added | - | `com.google.android.mosey` |
| `system` | `pm.dexopt.bg-dexopt-ex` | added | - | `speed-profile` |
| `system` | `ro.build.backported_fixes.alias_bitset.long_list` | changed | `18` | `114` |
| `system` | `ro.build.product` | removed | `missi` | - |
| `system` | `ro.build.version.known_codenames` | changed | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake,VanillaIceCream,Baklava` | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake,VanillaIceCream,Baklava,CANARY,CinnamonBun` |
| `system` | `ro.build.version.release` | changed | `16` | `17` |
| `system` | `ro.build.version.release_or_codename` | changed | `16` | `17` |
| `system` | `ro.build.version.release_or_preview_display` | changed | `16` | `17` |
| `system` | `ro.build.version.sdk` | changed | `36` | `37` |
| `system` | `ro.build.version.sdk_full` | changed | `36.0` | `37.0` |
| `system` | `ro.build.version.security_patch` | changed | `2026-09-01` | `2026-11-01` |
| `system` | `ro.build.version.trunk` | changed | `16` | `17` |
| `system` | `ro.llndk.api_level` | changed | `202504` | `202604` |
| `system` | `ro.mediatek.version.branch` | changed | `alps-mp-b0.mssi1.tc8sp3` | `alps-mp-a17q2.mssi1.cs2` |
| `system` | `ro.mediatek.version.release` | changed | `alps-mp-b0.mp1.tc8sp3-V1` | `alps-mp-a17q2.mp1.cs2-pre10` |
| `system` | `ro.product.system.brand` | changed | `Android` | `Xiaomi` |
| `system` | `ro.product.system.device` | changed | `generic` | `missi` |
| `system` | `ro.product.system.model` | changed | `mainline` | `missi` |
| `system` | `ro.product.system.name` | changed | `mainline` | `missi` |
| `system` | `ro.system.build.version.release` | changed | `16` | `17` |
| `system` | `ro.system.build.version.release_or_codename` | changed | `16` | `17` |
| `system` | `ro.system.build.version.sdk` | changed | `36` | `37` |
| `system` | `ro.system.build.version.sdk_full` | changed | `36.0` | `37.0` |
| `system` | `ro.vendor.mdlog_customize` | added | - | `0` |
| `system_ext` | `persist.miui.thirdappopt_enable` | added | - | `true` |
| `system_ext` | `persist.sys.hyper_view_scale` | added | - | `true` |
| `system_ext` | `persist.sys.stability.f2fsTrackEnable` | added | - | `true` |
| `system_ext` | `persist.sys.stability.gcImproveEnable.808` | added | - | `true` |
| `system_ext` | `persist.sys.stability.picwatch` | added | - | `true` |
| `system_ext` | `ro.control_privapp_permissions` | changed | `disable` | `enforce` |
| `system_ext` | `ro.system_ext.build.version.release` | changed | `16` | `17` |
| `system_ext` | `ro.system_ext.build.version.release_or_codename` | changed | `16` | `17` |
| `system_ext` | `ro.system_ext.build.version.sdk` | changed | `36` | `37` |
| `system_ext` | `ro.system_ext.build.version.sdk_full` | changed | `36.0` | `37.0` |
| `vendor` | `ro.hardware.fp.bigdata.support.device` | added | - | `true` |
| `vendor` | `ro.product.build.16k_page.enabled` | added | - | `false` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2026-08-01` | `2026-11-01` |

<details>
<summary>Build-metadata property updates (60 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `mi_ext` | `ro.build.version.incremental` | - | `OS4.0.2.0.XNEEUXM` |
| `odm` | `ro.odm.build.date` | `Wed Sep 16 13:39:24 UTC 2026` | `Fri Nov 13 16:38:14 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1789565964` | `1794587894` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Wed Sep 16 13:39:24 UTC 2026` | `Fri Nov 13 16:38:14 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1789565964` | `1794587894` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `product` | `ro.build.date` | - | `Sat Nov 14 00:42:31 CST 2026` |
| `product` | `ro.build.date.utc` | - | `1794588151` |
| `product` | `ro.build.description` | - | `degas-user 17 CP2A.260605.016 OS4.0.2.0.XNEEUXM release-keys` |
| `product` | `ro.build.display.id` | - | `CP2A.260605.016` |
| `product` | `ro.build.flavor` | - | `miproduct_degas-user` |
| `product` | `ro.build.host` | - | `pangu-build-component-system-866435-mpp3w-4j5dq-vb00n` |
| `product` | `ro.build.id` | - | `CP2A.260605.016` |
| `product` | `ro.build.tags` | - | `release-keys` |
| `product` | `ro.build.user` | - | `builder` |
| `product` | `ro.build.uuid` | - | `YQ47uUV7He_lU9TdP3xvhvD9x-eYiBYL1dqzdcNxqB4` |
| `product` | `ro.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `product` | `ro.product.build.date` | `Wed Sep 16 21:42:30 CST 2026` | `Sat Nov 14 00:42:31 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1789566150` | `1794588151` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/degas/missi:17/CP2A.260605.016/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `product` | `ro.product.build.id` | `BP2A.250605.031.A3` | `CP2A.260605.016` |
| `product` | `ro.product.build.uuid` | - | `YQ47uUV7He_lU9TdP3xvhvD9x-eYiBYL1dqzdcNxqB4` |
| `product` | `ro.product.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `system` | `ro.build.date` | `Wed Sep 16 21:41:44 CST 2026` | `Sat Nov 14 00:41:24 CST 2026` |
| `system` | `ro.build.date.utc` | `1789566104` | `1794588084` |
| `system` | `ro.build.description` | `missi-user 16 BP2A.250605.031.A3 OS3.0.306.0.WNEEUXM release-keys` | `missi-user 17 CP2A.260605.016 OS4.0.2.0.XNEEUXM release-keys` |
| `system` | `ro.build.display.id` | `BP2A.250605.031.A3` | `CP2A.260605.016` |
| `system` | `ro.build.host` | `pangu-build-component-system-702529-p8782-g65f5-wdgzw` | `pangu-build-component-system-866435-mpp3w-4j5dq-vb00n` |
| `system` | `ro.build.id` | `BP2A.250605.031.A3` | `CP2A.260605.016` |
| `system` | `ro.build.uuid` | - | `cHNyxucc2lKXszZULRjG4bl8Y7iMh1LWFz79IYmrJjE` |
| `system` | `ro.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `system` | `ro.system.build.date` | `Wed Sep 16 21:41:44 CST 2026` | `Sat Nov 14 00:41:24 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1789566104` | `1794588084` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:17/CP2A.260605.016/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `system` | `ro.system.build.id` | `BP2A.250605.031.A3` | `CP2A.260605.016` |
| `system` | `ro.system.build.uuid` | - | `cHNyxucc2lKXszZULRjG4bl8Y7iMh1LWFz79IYmrJjE` |
| `system` | `ro.system.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Wed Sep 16 13:39:24 UTC 2026` | `Fri Nov 13 16:38:14 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1789565964` | `1794587894` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Wed Sep 16 21:41:44 CST 2026` | `Sat Nov 14 00:41:24 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1789566104` | `1794588084` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/missi/missi:17/CP2A.260605.016/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.id` | `BP2A.250605.031.A3` | `CP2A.260605.016` |
| `system_ext` | `ro.system_ext.build.uuid` | - | `cHNyxucc2lKXszZULRjG4bl8Y7iMh1LWFz79IYmrJjE` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Wed Sep 16 13:39:24 UTC 2026` | `Fri Nov 13 16:38:14 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1789565964` | `1794587894` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Wed Sep 16 13:39:24 UTC 2026` | `Fri Nov 13 16:38:14 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1789565964` | `1794587894` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS3.0.306.0.WNEEUXM` | `OS4.0.2.0.XNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.306.0.WNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS4.0.2.0.XNEEUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.audio.core` (format=aidl;transport=;versions=1-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.audio.effect` (format=aidl;transport=;versions=1-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.authsecret` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.audiocontrol` (format=aidl;transport=;versions=2-6;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.can` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.evs` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.ivn` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.occupant_awareness` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.remoteaccess` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.automotive.vehicle` (format=aidl;transport=;versions=1-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.biometrics.face` (format=aidl;transport=;versions=3-5;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.biometrics.fingerprint` (format=aidl;transport=;versions=3-5;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth.audio` (format=aidl;transport=;versions=3-6;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth.finder` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth.gatt` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth.lmp_event` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth.ranging` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.bluetooth.socket` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.boot` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.broadcastradio` (format=aidl;transport=;versions=1-3;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.camera.provider` (format=aidl;transport=;versions=1-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.cas` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.confirmationui` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.contexthub` (format=aidl;transport=;versions=3-5;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.drm` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.dumpstate` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.gatekeeper` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.gnss` (format=aidl;transport=;versions=2-7;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202604.xml:android.hardware.graphics.allocator` (format=aidl;transport=;versions=1-3;fqnames=)
- ... and 168 more added HALs in diff JSON
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.aidl.mtdservice`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.aidl.tidaservice`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mfidoca`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mlipay`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mtdservice`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.soterservice`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.tidaservice`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.vsimapp`
- HAL removed: `product/etc/vintf/touch_framework_compatibility_matrix.xml:vendor.xiaomi.hw.touchfeature`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.atrace`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.audio`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.audio.effect`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.authsecret`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.automotive.audiocontrol`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.automotive.can`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.automotive.evs`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.automotive.occupant_awareness`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.automotive.sv`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.automotive.vehicle`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.biometrics.face`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.biometrics.fingerprint`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.bluetooth`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.bluetooth.audio`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.boot`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.broadcastradio`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.camera.provider`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.cas`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.confirmationui`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.contexthub`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.drm`
- ... and 118 more removed HALs in diff JSON
- HAL changed: `odm/etc/vintf/manifest/vendor.xiaomi.hardware.vibratorfeature.service.xml:android.hardware.vibrator` (`format=aidl;transport=;versions=;fqnames=IVibrator/vibratorfeature` -> `format=aidl;transport=;versions=;fqnames=IVibrator/default,IVibrator/vibratorfeature`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.config` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.data` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.messaging` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.modem` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.network` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.sim` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.radio.voice` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.7.xml:android.hardware.radio.config` (`format=aidl;transport=;versions=;fqnames=` -> `format=hidl;transport=;versions=1.3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.config` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.data` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.ims` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.messaging` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.modem` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.network` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.sim` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.voice` (`format=aidl;transport=;versions=1-4;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.soundtrigger3` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:com.google.android.moseyservice` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.audio` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.engineermode` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.gnss` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkpower` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkpower_applist` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkradioex.ntn` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.pq_aidl` (`format=aidl;transport=;versions=1-7;fqnames=` -> `format=aidl;transport=;versions=1-10;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.blackbox` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.micharge` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=hidl;transport=;versions=1.0;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.radio` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/manifest/android.system.keystore2-service.xml:android.system.keystore2` (`format=aidl;transport=;versions=5;fqnames=IKeystoreService/default` -> `format=aidl;transport=;versions=6;fqnames=IKeystoreService/default`)
- ... and 4 more changed HALs in diff JSON
- System features: +2 / -0 (+`com.google.android.feature.GEMINI_POWER_MENU`, +`com.google.android.feature.qsb_at_bottom`)
- Init `.rc` & `fstab`: +25 / -8 / ~53 files
- SELinux policy: types +129/-58, attributes +1860/-1806, allow rules 24888 -> 25714 (+826), contexts +366/-65

<details>
<summary>Init `.rc` & `fstab` details (+25 / -8 / ~53)</summary>

- Added: `mi_ext/etc/init/clinetid_rsa_terr_gio3_1234.rc`
- Added: `system/system/etc/init/aisealhostservice.rc`
- Added: `system/system/etc/init/aoad.rc`
- Added: `system/system/etc/init/casefolding_remover.rc`
- Added: `system/system/etc/init/hidservice.rc`
- Added: `system/system/etc/init/init-perfetto.rc`
- Added: `system/system/etc/init/kcmdlinemodprobe.rc`
- Added: `system/system/etc/init/media.codeclist.generator.rc`
- Added: `system/system/etc/init/mieed.rc`
- Added: `system/system/etc/init/mmd.rc`
- Added: `system/system/etc/init/pipelineinfosuploader.rc`
- Added: `system/system/etc/init/zygote_next.rc`
- Added: `system_ext/etc/init/com.xiaomi.perfobserve.rc`
- Added: `system_ext/etc/init/init.gptresize.rc`
- Added: `system_ext/etc/init/init.mtk.system_ext.rc`
- Added: `system_ext/etc/init/kpoc_rtc_reboot.rc`
- Added: `system_ext/etc/init/mipatch_engine.rc`
- Added: `system_ext/etc/init/mosey.rc`
- Added: `system_ext/etc/init/scx_daemon.rc`
- Added: `vendor/etc/init/ddr_freq.rc`
- Added: `vendor/etc/init/ufs_utils.rc`
- Added: `vendor/etc/init/vendor.memoryCloudCtrl.rc`
- Added: `vendor/etc/init/vendor.xiaomi.hardware.fbo-service.rc`
- Added: `vendor/etc/init/vendor.xiaomi.hardware.swap-service.rc`
- Added: `vendor/etc/init/vendor.xiaomi.hardware.uniperf-service.rc`
- Removed: `system/system/etc/init/duraspeed.rc`
- Removed: `system/system/etc/init/init-mmd-prop.rc`
- Removed: `system/system/etc/init/otapreopt.rc`
- Removed: `system/system/etc/init/wificond.rc`
- Removed: `system_ext/etc/init/miuibooster.rc`
- Removed: `system_ext/etc/init/mtk_usermodehelper.rc`
- Removed: `vendor/etc/init/vendor.xiaomi.hardware.fbo@1.0-service.rc`
- Removed: `vendor/etc/init/vendor.xiaomi.hardware.swap@1.0-service.rc`

**`product/etc/init/init.miui.opcust.rc`**

```diff
--- a/product/etc/init/init.miui.opcust.rc
+++ b/product/etc/init/init.miui.opcust.rc
@@ -2,12 +2,15 @@
     mkdir /opcust 0775 system system
 
-on init
-    mkdir /opcust 0775 system system
+on early-init && property:ro.opcust.avb.enforce=
+    setprop ro.opcust.avb.enforce 0
 
-on fs
+on fs && property:ro.opcust.avb.enforce=0
+     wait ${ro.miui.block_device_path}/opcust 0.1
+     mount ext4 ${ro.miui.block_device_path}/opcust  /opcust ro noatime nosuid nodev barrier=1
+
+on late-fs && property:ro.opcust.avb.enforce=1
+    # BSPSecurity_VerifiedBoot: opcust 分区完整性保护入口
     wait ${ro.miui.block_device_path}/opcust 0.1
-    mount ext4 ${ro.miui.block_device_path}/opcust  /opcust ro noatime nosuid nodev barrier=1
-    chown system system /opcust
-    chmod 0775 /opcust
+    xiaomi_mount_opcust
 
 on post-fs
```

**`system/system/etc/init/aconfigd.rc`**

```diff
--- a/system/system/etc/init/aconfigd.rc
+++ b/system/system/etc/init/aconfigd.rc
@@ -1,3 +1,3 @@
-service system_aconfigd_mainline_init /system/bin/aconfigd-system mainline-init
+service early_system_aconfigd_platform_init /system/bin/aconfigd-system early-platform-init
     class core
     user system
@@ -24,4 +24,11 @@
     socket aconfigd_system stream 666 system system
 
+on early-init
+    mkdir /metadata/aconfig 0775 root system
+    mkdir /metadata/aconfig/flags 0770 root system
+    mkdir /metadata/aconfig/maps 0775 root system
+    mkdir /metadata/aconfig/boot 0775 root system
+    exec_start early_system_aconfigd_platform_init
+
 on post-fs
     mkdir /metadata/aconfig 0775 root system
```

**`system/system/etc/init/android.system.suspend-service.rc`**

```diff
--- a/system/system/etc/init/android.system.suspend-service.rc
+++ b/system/system/etc/init/android.system.suspend-service.rc
@@ -4,2 +4,5 @@
     group system wakelock
     capabilities BLOCK_SUSPEND
+
+on init && property:ro.board.api_level=202604
+    chown system system /sys/module/suspend/parameters/pm_fs_abort
```

**`system/system/etc/init/apexd.rc`**

```diff
--- a/system/system/etc/init/apexd.rc
+++ b/system/system/etc/init/apexd.rc
@@ -9,5 +9,5 @@
     # CAP_CHOWN, CAP_DAC_OVERRIDE, CAP_DAC_READ_SEARCH required for apexdata snapshot & restore
     # CAP_SYS_ADMIN is required to access device-mapper and to use mount syscall
-    capabilities CHOWN DAC_OVERRIDE DAC_READ_SEARCH FOWNER SYS_ADMIN
+    capabilities CHOWN DAC_OVERRIDE DAC_READ_SEARCH FOWNER SYS_ADMIN MKNOD
 
 service apexd-bootstrap /system/bin/apexd --bootstrap
@@ -19,5 +19,5 @@
     # CAP_SYS_ADMIN is required to access device-mapper and to use mount syscall
     # apexd-bootstrap doesn't manage apexdata snapshot & restore, hence no need for other capabilities.
-    capabilities SYS_ADMIN
+    capabilities SYS_ADMIN MKNOD
 
 service apexd-snapshotde /system/bin/apexd --snapshotde
@@ -29,2 +29,5 @@
     # apexd-snapshotde doesn't mount APEXes, hence no need for SYS_ADMIN capability
     capabilities CHOWN DAC_OVERRIDE DAC_READ_SEARCH FOWNER
+
+on property:apexd.debug.lsof=*
+    exec u:r:su:s0 root root -- /system/bin/sh /system/bin/apexd-lsof.sh ${apexd.debug.lsof}
```

**`system/system/etc/init/atrace.rc`**

```diff
--- a/system/system/etc/init/atrace.rc
+++ b/system/system/etc/init/atrace.rc
@@ -64,5 +64,4 @@
     chmod 0666 /sys/kernel/debug/tracing/events/cpuhp/cpuhp_pause/enable
     chmod 0666 /sys/kernel/tracing/events/cpuhp/cpuhp_pause/enable
-
     # MIUI DEL: Display_Displayfeature
     # chmod 0666 /sys/kernel/debug/tracing/events/power/gpu_frequency/enable
@@ -71,9 +70,10 @@
     # chmod 0666 /sys/kernel/tracing/events/power/gpu_work_period/enable
     # END Display_Displayfeature
-
     chmod 0666 /sys/kernel/debug/tracing/events/power/suspend_resume/enable
     chmod 0666 /sys/kernel/tracing/events/power/suspend_resume/enable
     chmod 0666 /sys/kernel/debug/tracing/events/cpufreq_interactive/enable
     chmod 0666 /sys/kernel/tracing/events/cpufreq_interactive/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/devfreq/devfreq_frequency/enable
+    chmod 0666 /sys/kernel/tracing/events/devfreq/devfreq_frequency/enable
     chmod 0666 /sys/kernel/debug/tracing/events/vmscan/mm_vmscan_direct_reclaim_begin/enable
     chmod 0666 /sys/kernel/tracing/events/vmscan/mm_vmscan_direct_reclaim_begin/enable
@@ -130,12 +130,8 @@
     chmod 0666 /sys/kernel/debug/tracing/events/dma_fence/enable
     chmod 0666 /sys/kernel/tracing/events/dma_fence/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/kmem/dmabuf_rss_stat/enable
+    chmod 0666 /sys/kernel/tracing/events/kmem/dmabuf_rss_stat/enable
     chmod 0666 /sys/kernel/debug/tracing/events/kmem/rss_stat/enable
     chmod 0666 /sys/kernel/tracing/events/kmem/rss_stat/enable
-    chmod 0666 /sys/kernel/debug/tracing/events/kmem/ion_heap_grow/enable
-    chmod 0666 /sys/kernel/tracing/events/kmem/ion_heap_grow/enable
-    chmod 0666 /sys/kernel/debug/tracing/events/kmem/ion_heap_shrink/enable
-    chmod 0666 /sys/kernel/tracing/events/kmem/ion_heap_shrink/enable
-    chmod 0666 /sys/kernel/debug/tracing/events/ion/ion_stat/enable
-    chmod 0666 /sys/kernel/tracing/events/ion/ion_stat/enable
     chmod 0666 /sys/kernel/debug/tracing/events/mm_event/mm_event_record/enable
     chmod 0666 /sys/kernel/tracing/events/mm_event/mm_event_record/enable
@@ -339,4 +335,6 @@
 
 # Handle hyp tracing instance
+# NOTE: starting with android16-6.12 kernel hypervisor tracing instance is renamed
+# from /sys/kernel/tracing/hyp to /sys/kernel/tracing/hypervisor
 on late-init && property:ro.boot.hypervisor.vm.supported=1
 
@@ -344,18 +342,28 @@
     chmod 0440 /sys/kernel/debug/tracing/hyp/trace_clock
     chmod 0440 /sys/kernel/tracing/hyp/trace_clock
+    chmod 0440 /sys/kernel/debug/tracing/hypervisor/trace_clock
+    chmod 0440 /sys/kernel/tracing/hypervisor/trace_clock
 
     chmod 0660 /sys/kernel/debug/tracing/hyp/buffer_size_kb
     chmod 0660 /sys/kernel/tracing/hyp/buffer_size_kb
+    chmod 0660 /sys/kernel/debug/tracing/hypervisor/buffer_size_kb
+    chmod 0660 /sys/kernel/tracing/hypervisor/buffer_size_kb
 
     chmod 0660 /sys/kernel/debug/tracing/hyp/tracing_on
     chmod 0660 /sys/kernel/tracing/hyp/tracing_on
+    chmod 0660 /sys/kernel/debug/tracing/hypervisor/tracing_on
+    chmod 0660 /sys/kernel/tracing/hypervisor/tracing_on
 
 # Tracing disabled by default
     write /sys/kernel/debug/tracing/hyp/tracing_on 0
     write /sys/kernel/tracing/hyp/tracing_on 0
+    write /sys/kernel/debug/tracing/hypervisor/tracing_on 0
+    write /sys/kernel/tracing/hypervisor/tracing_on 0
 
 # Read and truncate the hyp trace.
     chmod 0660 /sys/kernel/debug/tracing/hyp/trace
     chmod 0660 /sys/kernel/tracing/hyp/trace
+    chmod 0660 /sys/kernel/debug/tracing/hypervisor/trace
+    chmod 0660 /sys/kernel/tracing/hypervisor/trace
 
 # Read and truncate the per-CPU kernel trace.
@@ -364,53 +372,127 @@
     chmod 0660 /sys/kernel/debug/tracing/hyp/per_cpu/cpu0/trace
     chmod 0660 /sys/kernel/tracing/hyp/per_cpu/cpu0/trace
+    chmod 0660 /sys/kernel/debug/tracing/hypervisor/per_cpu/cpu0/trace
+    chmod 0660 /sys/kernel/tracing/hypervisor/per_cpu/cpu0/trace
+
     chmod 0660 /sys/kernel/debug/tracing/hyp/per_cpu/cpu1/trace
     chmod 0660 /sys/kernel/tracing/hyp/per_cpu/cpu1/trace
+    chmod 0660 /sys/kernel/debug/tracing/hypervisor/per_cpu/cpu1/trace
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/audioserver.rc`**

```diff
--- a/system/system/etc/init/audioserver.rc
+++ b/system/system/etc/init/audioserver.rc
@@ -7,6 +7,7 @@
     group audio camera drmrpc media mediadrm net_bt net_bt_admin net_bw_acct wakelock log system
 # END Audio_DecoupledMtk
-# MIUI ADD: Audio_TurboPerf
-    capabilities BLOCK_SUSPEND SYS_NICE
+# MIUI MOD: Audio_TurboPerf
+    #capabilities BLOCK_SUSPEND SYS_NICE WAKE_ALARM
+    capabilities BLOCK_SUSPEND WAKE_ALARM SYS_NICE
 # END Audio_TurboPerf
     # match rtprio cur / max with sensor service as we handle AR/VR HID sensor data.
```

**`system/system/etc/init/credstore.rc`**

```diff
--- a/system/system/etc/init/credstore.rc
+++ b/system/system/etc/init/credstore.rc
@@ -3,2 +3,5 @@
     user credstore
     group credstore
+#MIUI ADD: BSPSecurity_Mainline
+    disabled
+#END BSPSecurity_Mainline
```

**`system/system/etc/init/drmserver_dynamic.rc`**

```diff
--- a/system/system/etc/init/drmserver_dynamic.rc
+++ b/system/system/etc/init/drmserver_dynamic.rc
@@ -1,7 +1,9 @@
 import /system/etc/init/hw/drmserver.${ro.zygote}.rc
 
-on property:drm.service.enabled=true
-    start drm
+# MIUI ADD: Video_BugFixUpstream
+#on property:drm.service.enabled=true
+#    start drm
 
-on property:drm.service.enabled=1
-    start drm
+#on property:drm.service.enabled=1
+#    start drm
+# END Video_BugFixUpstream
```

**`system/system/etc/init/dumpstate.rc`**

```diff
--- a/system/system/etc/init/dumpstate.rc
+++ b/system/system/etc/init/dumpstate.rc
@@ -20,4 +20,22 @@
     user root
 
+# MIUI ADD: Stability_StabilityEnhance
+# dumpstate_q is same as dumpstate but with vibration disabled (-q).
+service dumpstate_q /system/bin/dumpstate -s -q
+    socket dumpstate stream 0660 shell log
+    class main
+    disabled
+    oneshot
+    user root
+
+# dumpstatez_q is same as dumpstatez but with vibration disabled (-q).
+service dumpstatez_q /system/bin/dumpstate -S -q
+    socket dumpstate stream 0660 shell log
+    class main
+    disabled
+    oneshot
+    user root
+# END Stability_StabilityEnhance
+
 # bugreportd starts dumpstate binder service and makes it wait for a listener to connect.
 service bugreportd /system/bin/dumpstate -w
@@ -35,4 +53,5 @@
     disabled
     oneshot
+    user root
 # END DumpState_LiteBugReport
 
```

**`system/system/etc/init/hw/init.rc`**

```diff
--- a/system/system/etc/init/hw/init.rc
+++ b/system/system/etc/init/hw/init.rc
@@ -14,4 +14,7 @@
 # Cgroups are mounted right before early-init using list from /etc/cgroups.json
 on early-init
+    # Allow bootchart to capture from the beginning of second-stage init.
+    mkdir /dev/bootchart 0755 root root
+    bootchart start
     # MIUI ADD: Stability_DebugEnhance
     write /proc/bootprof "INIT:early-init"
@@ -65,6 +68,6 @@
     setrlimit nice 40 40
 
-    # Allow up to 32K FDs per process
-    setrlimit nofile 32768 32768
+    # Allow up to 32Ki FDs per process by default, expandable to 512Ki.
+    setrlimit nofile 32768 524288
 
     # set RLIMIT_MEMLOCK to 64KB
@@ -98,9 +101,27 @@
     mount tracefs tracefs /sys/kernel/tracing gid=3012
 
+    # Run the init_dev_config service to configure the device.
+    exec_start init_dev_config
+
+    # Fix permissions before apexd reads /metadata
+    restorecon /metadata
+
+    # MIUI ADD: OTA_StabilityEnhance
+    # MiPatch: create mount point and load patches before APEX bootstrap to ensure patched files
+    # are in place before any APEX or system process reads them.
+    mkdir /dev/mipatch 0700 root root
+    restorecon_recursive /dev/mipatch
+    mkdir /mipatch 0755 root root
+    xiaomi_mount_mipatch
+    exec_start mipatch_engine_prepare
+    xiaomi_apply_mipatch_plan /dev/mipatch/result.json
+    exec_start mipatch_engine_finalize
+    # END OTA_StabilityEnhance
+
     # Run apexd-bootstrap so that APEXes that provide critical libraries
     # become available. Note that this is executed as exec_start to ensure that
     # the libraries are available to the processes started after this statement.
     exec_start apexd-bootstrap
-    perform_apex_config --bootstrap
+    perform_apex_config
 
     # These must already exist by the time boringssl_self_test32 / boringssl_self_test64 run.
@@ -128,4 +149,12 @@
     chmod 0771 /tmp
 
+    # MIUI ADD: BSPSecurity_SelinuxBugFix
+    # Raise the avc cache_threshold
+    write /sys/fs/selinux/avc/cache_threshold 1024
+    # END BSPSecurity_SelinuxBugFix
+
+on early-init && property:ro.boot.bootchart.enabled=""
+    rmdir /dev/bootchart
+
 # MIUI ADD: Performance_MemoryEnhance
 on property:sys.boot_completed=1
@@ -133,5 +162,4 @@
     write /dev/memcg/protected-app/memory.anno_writeback_protected 1
     write /dev/memcg/protected-app/memory.anno_writeback_control 1
-    write /dev/memcg/mimd/critical1/memory.anno_writeback_protected 1
 # END Performance_MemoryEnhance
 
@@ -166,4 +194,5 @@
     mkdir /dev/cpuctl/system-background
     mkdir /dev/cpuctl/dex2oat
+    # move foreground_window to the bottom to preserve the original order
     mkdir /dev/cpuctl/foreground_window
     chown system system /dev/cpuctl
@@ -261,4 +290,16 @@
     # END Performance_PerformanceEnhance
 
+    # MIUI ADD: Power_ScreenOffBgLoadControl
+    mkdir /dev/cpuctl/scroff-bghighload
+    chown system system /dev/cpuctl/scroff-bghighload
+    chown system system /dev/cpuctl/scroff-bghighload/tasks
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/hw/init.usb.rc`**

```diff
--- a/system/system/etc/init/hw/init.usb.rc
+++ b/system/system/etc/init/hw/init.usb.rc
@@ -23,9 +23,4 @@
 on property:vendor.sys.usb.adb.disabled=*
     setprop sys.usb.adb.disabled ${vendor.sys.usb.adb.disabled}
-
-# Set default value on sys.usb.configfs early in boot sequence. It will be
-# overridden in `on boot` action of init.hardware.rc.
-on init
-    setprop sys.usb.configfs 0
 
 # Used to disable USB when switching states
```

**`system/system/etc/init/hw/init.zygote32.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote32.rc
+++ b/system/system/etc/init/hw/init.zygote32.rc
@@ -22,2 +22,8 @@
     task_profiles ProcessCapacityHigh MaxPerformance
     critical window=${zygote.critical_window.minute:-off} target=zygote-fatal
+    # The stdio implementation for arm32/x86 stores fds in a short.
+    # This is part of the ABI, so 32Ki is the max for nofile for ilp32.
+    rlimit nofile 32768 32768
+    # MIUI ADD: Performance_MemoryEnhance
+    use_thp true
+    # END Performance_MemoryEnhance
```

**`system/system/etc/init/hw/init.zygote64.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote64.rc
+++ b/system/system/etc/init/hw/init.zygote64.rc
@@ -22,2 +22,5 @@
     task_profiles ProcessCapacityHigh MaxPerformance
     critical window=${zygote.critical_window.minute:-off} target=zygote-fatal
+    # MIUI ADD: Performance_MemoryEnhance
+    use_thp true
+    # END Performance_MemoryEnhance
```

**`system/system/etc/init/hw/init.zygote64_32.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote64_32.rc
+++ b/system/system/etc/init/hw/init.zygote64_32.rc
@@ -10,2 +10,8 @@
     onrestart restart zygote
     task_profiles ProcessCapacityHigh MaxPerformance
+    # The stdio implementation for arm32/x86 stores fds in a short.
+    # This is part of the ABI, so 32Ki is the max for nofile for ilp32.
+    rlimit nofile 32768 32768
+    # MIUI ADD: Performance_MemoryEnhance
+    use_thp true
+    # END Performance_MemoryEnhance
```

**`system/system/etc/init/lmkd.rc`**

```diff
--- a/system/system/etc/init/lmkd.rc
+++ b/system/system/etc/init/lmkd.rc
@@ -30,4 +30,7 @@
     setprop lmkd.reinit ${sys.boot_completed:-0}
 
+on property:persist.device_config.lmkd_native.relaxed_available_memory=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
+
 on property:persist.device_config.lmkd_native.swap_free_low_percentage=*
     setprop lmkd.reinit ${sys.boot_completed:-0}
@@ -37,4 +40,7 @@
 
 on property:persist.device_config.lmkd_native.psi_complete_stall_ms=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
+
+on property:persist.device_config.lmkd_native.psi_window_size_ms=*
     setprop lmkd.reinit ${sys.boot_completed:-0}
 
@@ -64,4 +70,12 @@
     setprop lmkd.reinit ${sys.boot_completed:-0}
 
+on property:persist.device_config.lmkd_native.swap_compression_ratio_div=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
+
 on property:persist.device_config.lmkd_native.lowmem_min_oom_score=*
     setprop lmkd.reinit ${sys.boot_completed:-0}
+
+# MIUI ADD: Camera_CameraOpt
+on property:persist.vendor.camera.cloud.lmkd.skip_psi=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
+# END Camera_CameraOpt
```

**`system/system/etc/init/mediametrics.rc`**

```diff
--- a/system/system/etc/init/mediametrics.rc
+++ b/system/system/etc/init/mediametrics.rc
@@ -1,2 +1,7 @@
+# MIUI ADD: Audio_MIUIAudioMemory
+on post-fs-data
+    mkdir /data/misc/mediametrics 0700 media media
+# END Audio_MIUIAudioMemory
+
 service mediametrics /system/bin/mediametrics
     class main
@@ -4,3 +9,5 @@
     group media
     ioprio rt 4
-    task_profiles ProcessCapacityHigh HighPerformance
+    task_profiles ProcessCapacityHigh HighPerformance MaxIoPriority
+    # we may update this from a module
+    updatable
```

**`system/system/etc/init/mtectrl.rc`**

```diff
--- a/system/system/etc/init/mtectrl.rc
+++ b/system/system/etc/init/mtectrl.rc
@@ -13,11 +13,19 @@
 # limitations under the License.
 
-on property:arm64.memtag.bootctl=* && property:ro.arm64.memtag.bootctl_supported=1
+on property:arm64.memtag.bootctl=*
+  trigger mtectrl_update
+
+on property:persist.device_config.runtime_native_boot.bootloader_override=*
+  trigger mtectrl_update
+
+on property:persist.vendor.mte_launcher.enable_mte=*
+  trigger mtectrl_update
+
+on mtectrl_update && property:ro.arm64.memtag.bootctl_supported=1
   wait_for_prop arm64.memtag.bootctl_loaded 1
-  exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} ${persist.device_config.runtime_native_boot.bootloader_override:-default}
-
-on property:persist.device_config.runtime_native_boot.bootloader_override=* && property:ro.arm64.memtag.bootctl_supported=1
-  wait_for_prop arm64.memtag.bootctl_loaded 1
-  exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} ${persist.device_config.runtime_native_boot.bootloader_override:-default}
+  exec -- /system/bin/mtectrl \
+      ${arm64.memtag.bootctl:-none} \
+      ${persist.device_config.runtime_native_boot.bootloader_override:-default} \
+      ${persist.vendor.mte_launcher.enable_mte:-false}
 
 # adbd gets initialized in init, so run before that. this makes sure that the
@@ -28,5 +36,7 @@
 on shutdown && property:ro.arm64.memtag.bootctl_supported=1 && property:arm64.memtag.bootctl_loaded=*
   # This doesn't use wait_for_prop to not stall the shutdown.
-  exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} ${persist.device_config.runtime_native_boot.bootloader_override:-default}
+  exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} \
+      ${persist.device_config.runtime_native_boot.bootloader_override:-default} \
+      ${persist.vendor.mte_launcher.enable_mte:-false}
 
 on property:persist.device_config.runtime_native_boot.bootloader_override=force_on
```

**`system/system/etc/init/netbpfload.rc`**

```diff
--- a/system/system/etc/init/netbpfload.rc
+++ b/system/system/etc/init/netbpfload.rc
@@ -1,71 +1,69 @@
+# 2026 2 37 0 0 # 26q2 sdk/api level 37.0 - Android 17 Cinnamon Bun QPR0
+
+# The above line contains the following fields:
+#   y - year (ie. 2026)
+#   q - quarter (ie. 1, which means Q1)
+#       (together this gives '2026q1' or '26Q1')
+#   a - major Android sdk/api level (ie. 36)
+#   b - minor Android sdk/api level (ie. 1)
+#       (together this gives '36.1')
+#   c - subrelease (ie. 1)
+#       this goes up by 1 every quarter when major/minor sdk/api don't change
+#
+# Notes:
+# - 25q3 (as visible below) has a buggy quarter (2 instead of 3)...
+# - This is parsed in BpfUtils.h which ignores year/quarter:
+#   get_api_level_full() returns 100a + 10b + 2c + 1u
+#   where u means unreleased and is 1 if codename != 'REL'.
+# - There's some extra sanity checking in NetBpfLoad.cpp,
+#   which exists mostly to log this during bootup.
+#
+# Previous versions (for documentation)
+# 2026 1 36 1 1 # 26q1 sdk/api level 36.1 - Android 16 QPR3
+# 2025 4 36 1 0 # 25q4 sdk/api level 36.1 - Android 16 QPR2
+# 2025 2 36 0 1 # 25q3 sdk/api level 36.0 - Android 16 QPR1
 # 2025 2 36 0 0 # 25q2 sdk/api level 36.0 - Android 16 Baklava QPR0
+# (versions before A16 do not include anything here)
+
+# It is important that we start bpfloader after:
+#   - /sys/fs/bpf is already mounted,
+#   - apex (incl. rollback) is initialized (so that we can load bpf
+#     programs shipped as part of apex mainline modules)
+#   - logd is ready for us to log stuff
+#
+# At the same time we want to be as early as possible to reduce races and thus
+# failures (before memory is fragmented, and cpu is busy running tons of other
+# stuff) and we absolutely want to be before netd and the system boot slot is
+# considered to have booted successfully.
+on load-bpf-programs
+    # Temporarily relax access to kallsyms so that bpfloader can resolve kernel symbols
+    # at load time.
+    #
+    # NOTE: Still requires CAP_SYSLOG and sepolicy allow rules to read /proc/kallsyms
+    write /proc/sys/kernel/kptr_restrict 1
+
+    # 'exec_start' is synchronous, a successful bpfloader invocation will
+    # result in 'bpf.progs_loaded' property being set to '1'.
+    exec_start bpfloader
+
+    # Wait for bpf programs to be loaded before proceeding.
+    # (this will hang if bpfloader fails)
+    wait_for_prop bpf.progs_loaded 1
+
+    # Restore kallsyms protection after bpf programs have been loaded.
+    # This has to happen after bpfloader has already terminated.
+    write /proc/sys/kernel/kptr_restrict 2
+
+    # At this point 'bpf.progs_loaded' is guaranteed to be '1'
+    exec_start netd1shot
+    start netd
 
 # Note: This will actually execute /apex/com.android.tethering/bin/netbpfload
 # by virtue of 'service bpfloader' being overridden by the apex shipped .rc
-# Warning: most of the below settings are irrelevant unless the apex is missing.
+# Warning: the below settings are irrelevant unless the apex is missing.
 service bpfloader /system/bin/false
-    # netbpfload will do network bpf loading, then execute /system/bin/bpfloader
-    #! capabilities CHOWN SYS_ADMIN NET_ADMIN
-    # The following group memberships are a workaround for lack of DAC_OVERRIDE
-    # and allow us to open (among other things) files that we created and are
-    # no longer root owned (due to CHOWN) but still have group read access to
-    # one of the following groups.  This is not perfect, but a more correct
-    # solution requires significantly more effort to implement.
-    #! group root graphics network_stack net_admin net_bw_acct net_bw_stats net_raw system
+    disabled # started on demand via trigger
     user root
-    #
-    # Set RLIMIT_MEMLOCK to 1GiB for bpfloader
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/netd.rc`**

```diff
--- a/system/system/etc/init/netd.rc
+++ b/system/system/etc/init/netd.rc
@@ -1,3 +1,19 @@
+# This should be similar to proper 'netd' below, this is merely a quick self test during bootup.
+# If this invocation fails during a mainline module update it should trigger a module rollback.
+service netd1shot /system/bin/netd oneshot
+    disabled # only started once bpf programs are loaded
+    class main
+    capabilities CHOWN DAC_OVERRIDE DAC_READ_SEARCH FOWNER IPC_LOCK KILL NET_ADMIN NET_BIND_SERVICE NET_RAW SETUID SETGID
+    user root
+    group root net_admin
+    rlimit memlock 1073741824 1073741824
+    updatable
+    # these two only apply to 'netd1shot'
+    oneshot
+    reboot_on_failure reboot,netd1shot-fail
+
+# Keep in sync with 'netd1shot' above.
 service netd /system/bin/netd
+    disabled # only started once bpf programs are loaded
     class main
     capabilities CHOWN DAC_OVERRIDE DAC_READ_SEARCH FOWNER IPC_LOCK KILL NET_ADMIN NET_BIND_SERVICE NET_RAW SETUID SETGID
@@ -6,13 +22,14 @@
     # apparently some older kernels do not honour CAP_IPC_LOCK for eBPF map allocation
     rlimit memlock 1073741824 1073741824
+    # sockets are only needed for the 'real' netd
     socket dnsproxyd stream 0660 root inet
     socket mdns stream 0660 root system
     socket fwmarkd stream 0660 root inet
+    # netd is not updatable, but depends on libs provided by tethering apex.
+    # Mark it as updatable so init won't start it until all APEX packages are ready.
+    updatable
+    # for obvious reasons 'onrestart' doesn't apply to netd1shot above
     onrestart restart zygote
     onrestart restart zygote_secondary
-    # b/121354779: netd itself is not updatable, but on startup it dlopen()s the resolver library
-    # from the DNS resolver APEX. Mark it as updatable so init won't start it until all APEX
-    # packages are ready.
-    updatable
 
 # Moved from external/android-clat/vendor-464xlat.rc. Since
```

**`system/system/etc/init/perfetto.rc`**

```diff
--- a/system/system/etc/init/perfetto.rc
+++ b/system/system/etc/init/perfetto.rc
@@ -21,5 +21,7 @@
     group nobody
     task_profiles ProcessCapacityHigh
-
+    capabilities SYS_NICE
+
+# MIUI ADD: Performance_AppLaunchEnhance
 service traced_lite /system/bin/traced
     class late_start
@@ -30,4 +32,5 @@
     group nobody
     task_profiles CPUSET_SP_BACKGROUND
+# END Performance_AppLaunchEnhance
 
 # traced_relay relays its local producer's data to a central traced service
@@ -58,7 +61,8 @@
     onrestart exec_background - nobody shell -- /system/bin/traced_probes --cleanup-after-crash
     file /dev/kmsg w
-    capabilities DAC_READ_SEARCH
+    capabilities DAC_READ_SEARCH SYS_NICE
     shared_kallsyms
 
+# MIUI ADD: Performance_AppLaunchEnhance
 service traced_probes_lite /system/bin/traced_probes
     class late_start
@@ -75,4 +79,5 @@
     capabilities DAC_READ_SEARCH
     shared_kallsyms
+# END Performance_AppLaunchEnhance
 
 on property:persist.device_config.global_settings.sys_traced=1
@@ -124,4 +129,5 @@
     start traced_probes
 
+# MIUI ADD: Performance_AppLaunchEnhance
 on property:ro.config.low_ram.threshold_gb=99 && property:ro.config.low_ram.version=2 && property:persist.traced.taskprofile.background=true
     stop traced
@@ -129,4 +135,5 @@
     start traced_lite
     start traced_probes_lite
+# END Performance_AppLaunchEnhance
 
 # Reset the Perfetto guard rail state on boot:
@@ -148,10 +155,10 @@
 # into a trigger, and then check whether we should start tracing when the
 # trigger fires.
-on perfetto_maybe_trace_on_boot && property:persist.debug.perfetto.boottrace=1 && property:persist.traced.enable=1
+# sys.trace.traced_started is set by traced after listen()ing on the consumer
+# socket. Without this, perfetto could try to connect to traced before traced
+# is ready to listen. 
+on perfetto_maybe_trace_on_boot && property:persist.debug.perfetto.boottrace=1 && property:persist.traced.enable=1 && property:sys.trace.traced_started=1
     setprop persist.debug.perfetto.boottrace ""
     rm /data/misc/perfetto-traces/boottrace.perfetto-trace
-    # Set by traced after listen()ing on the consumer socket. Without this,
-    # perfetto could try to connect to traced before traced is ready to listen.
-    wait_for_prop sys.trace.traced_started 1
     start perfetto_trace_on_boot
 
@@ -203,15 +210,59 @@
 
 # MIUI ADD: WMS_LogEnhance
+# 开机默认是normal AOT模式
+on boot
+    setprop sys.perfetto.sysui_persistent.mode normal
+# 进入MTBF后设置MTBF AOT模式
+on property:persist.mtbf.test=true
+    setprop sys.perfetto.sysui_persistent.mode mtbf
+
+on property:persist.omni.test=true
+    setprop sys.perfetto.sysui_persistent.mode mtbf
+
+# 退出MTBF模式后设置normal AOT模式
+on property:persist.mtbf.test=false && property:persist.omni.test=false
+    setprop sys.perfetto.sysui_persistent.mode normal
+# UserRoot设备开机设置AOT属性
 on property:ro.build.type=user && property:ro.debuggable=1 && property:persist.debug.perfetto.persistent_sysui_tracing_for_bugreport=""
     setprop persist.debug.perfetto.persistent_sysui_tracing_for_bugreport 1
-# END WMS_LogEnhance
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/prefetch.rc`**

```diff
--- a/system/system/etc/init/prefetch.rc
+++ b/system/system/etc/init/prefetch.rc
@@ -16,12 +16,12 @@
 #
 # Example:
-#   on early-init && property:ro.prefetch_boot.enabled=true
-#     start prefetch_replay
-#
-#   on init && property:ro.prefetch_boot.enabled=true
-#     start prefetch_record
-#
-#   on property:sys.boot_completed=1 && property:ro.prefetch_boot.enabled=true
-#     setprop prefetch_boot.record_stop 1
+   on early-init && property:ro.prefetch_boot.enabled=true
+     start prefetch_replay
+
+   on init && property:ro.prefetch_boot.enabled=true
+     start prefetch_record
+
+   on property:sys.boot_completed=1 && property:ro.prefetch_boot.enabled=true
+     setprop prefetch_boot.record_stop 1
 
 service prefetch_record /system/bin/prefetch record --duration ${ro.prefetch_boot.duration_s:-0}
@@ -31,7 +31,20 @@
     oneshot
 
-service prefetch_replay /system/bin/prefetch replay --io-depth ${ro.prefetch_boot.io_depth:-2} --max-fds ${ro.prefetch_boot.max_fds:-1024}
+service prefetch_replay /system/bin/prefetch replay --io-depth ${ro.prefetch_boot.io_depth:-2} --max-fds ${ro.prefetch_boot.max_fds:-1024} --record-metrics true
     user root
     group root system
     disabled
     oneshot
+
+service prefetch_apex_record /system/bin/prefetch record --duration ${ro.prefetch_boot.duration_s:-0} --include-mount-prefix /apex --tracing-instance prefetch_apex --build-fingerprint-path /metadata/prefetch/apex_build_fingerprint
+    user root
+    group root system
+    disabled
+    oneshot
+
+service prefetch_apex_replay /system/bin/prefetch replay --io-depth ${ro.prefetch_boot.io_depth:-2} --max-fds ${ro.prefetch_boot.max_fds:-1024} --path /metadata/prefetch/prefetch_apex.pack --build-fingerprint-path /metadata/prefetch/apex_build_fingerprint --record-metrics true
+    user root
+    group root system
+    disabled
+    oneshot
+
```

**`system/system/etc/init/servicemanager.rc`**

```diff
--- a/system/system/etc/init/servicemanager.rc
+++ b/system/system/etc/init/servicemanager.rc
@@ -12,7 +12,4 @@
     onrestart restart audioserver
     onrestart restart gatekeeperd
-    # MIUI ADD: Performance_DecoupledSprd
-    onrestart restart vold
-    # END Performance_DecoupledSprd
     onrestart class_restart --only-enabled main
     onrestart class_restart --only-enabled hal
```

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -11,7 +11,7 @@
     task_profiles DisplayPerformance
     # END Performance_PerformanceEnhance
-    # MIUI ADD: Performance_TurboSched
-    writepid /sys/module/metis/parameters/common_persist_vip_task /proc/mi_mem_engine/sf_pid
-    # END Performance_TurboSched
+    # MIUI ADD: PerformanceEnhance
+    writepid /proc/mi_mem_engine/sf_pid /sys/module/metis/parameters/common_persist_vip_task
+    # END PerformanceEnhance
 
 # FIXME:Need to confirm
```

**`system/system/etc/init/uncrypt.rc`**

```diff
--- a/system/system/etc/init/uncrypt.rc
+++ b/system/system/etc/init/uncrypt.rc
@@ -11,4 +11,5 @@
     disabled
     oneshot
+    user root
 # END Recovery_StabilityEnhance
 
```

**`system/system/etc/init/update_engine.rc`**

```diff
--- a/system/system/etc/init/update_engine.rc
+++ b/system/system/etc/init/update_engine.rc
@@ -1,4 +1,49 @@
 # LINT.IfChange
-service update_engine /system/bin/update_engine --logtostderr --logtofile --foreground
+# MIUI MOD: OTA_StabilityEnhance
+# service update_engine /system/bin/update_engine --logtostderr --logtofile --foreground
+#     class late_start
+#     user root
+# # MIUI ADD: Build_DecoupledSprd
+# #    group root system wakelock inet cache media_rw everybody audio
+# ifdef(`XIAOMI_PLATFORM_SPRD',
+#     `undivert(`update_engine.xiaomi.rc-sprd')',
+#     `undivert(`update_engine.xiaomi.rc-default')')dnl
+# # END Build_DecoupledSprd
+#     task_profiles OtaProfiles
+#     disabled
+#
+# on property:ro.boot.slot_suffix=*
+#     enable update_engine
+
+# ========== 懒加载模式服务(新方案) ==========
+# 按需启动,由 waitForService 触发 lazy service 机制拉起
+service update_engine_lazy /system/bin/update_engine --logtostderr --logtofile --foreground
+    class late_start
+    interface aidl android.os.UpdateEngineService
+    interface aidl android.os.UpdateEngineStableService
+    user root
+# MIUI ADD: Build_DecoupledSprd
+#    group root system wakelock inet cache media_rw everybody audio
+# Xiaomi update_engine.rc for not SPRD platform
+
+# MIUI MOD: Build_DecoupledSprd
+    group root system wakelock inet cache media_rw
+# END Build_DecoupledSprd
+# END Build_DecoupledSprd
+    task_profiles OtaProfiles
+    disabled
+    oneshot
+
+# 开机自动触发 merge: 通过 update_engine_client 拉起 lazy service 并发送 merge 命令
+service ue_merge_trigger /system/bin/update_engine_client --start_ue_once --merge --follow
+    class late_start
+    user root
+    group system shell
+    disabled
+    oneshot
+
+# ========== 常驻模式服务(云控禁用时使用) ==========
+# 与原始 update_engine.rc 保持完全一致,保证回滚后行为不变
+service update_engine_resident /system/bin/update_engine --logtostderr --logtofile --foreground
     class late_start
     user root
@@ -14,5 +59,15 @@
     disabled
 
+# ========== 云控策略 ==========
+# 默认懒加载;云控禁用(persist.sys.update_engine.mem_opt_disable=1)时覆盖为常驻
 on property:ro.boot.slot_suffix=*
-    enable update_engine
+    enable ue_merge_trigger
+    start  ue_merge_trigger
+
+on property:ro.boot.slot_suffix=* && property:persist.sys.update_engine.mem_opt_disable=1
+    stop   ue_merge_trigger
+    stop   update_engine_lazy
+    enable update_engine_resident
+    start  update_engine_resident
+# END OTA_StabilityEnhance
 # LINT.ThenChange(update_engine_nostats.rc)
```
- Modified (inline diff cap reached; compare full snapshots): `system/system/etc/init/wifi.rc`
- Modified (inline diff cap reached; compare full snapshots): `system/system/etc/ueventd.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/fstab.other`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/emdlogger.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/hw/init.aee.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/hw/meta_init.system.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/hypsys_system.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.hbt.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.hybrid_control.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.hyos_spawner.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.milletmonitor.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.misight.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.miui.cameraopt.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.miui.ext.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.nativedebug.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.xiaomi.cammsger.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/magt.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/memory.fbo.native@1.0-service.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/mobile_log_d.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/netdiag.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/android.hardware.security.keymint-service.strongbox.nxp.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/ddr_training.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/ffu.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/hw/init.mt6897.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/hw/init.project.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/mi_ic.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/mi_ric.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/tee-supplicant.rc`

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+28 / -12 / ~384)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.google.android.gmssystem` | added | `2632320` | +147.88 MiB |
| apex | `com.google.android.crashrecovery` | added | `370547060` | +216.6 KiB |
| apex | `com.google.android.profiling` | added | `371020260` | +1016.6 KiB |
| apex | `com.google.android.uprobestats` | added | `370549240` | +1.73 MiB |
| apk | `com.google.android.overlay.aicoreconfig` | added | `1.0` | +3.4 KiB |
| apk | `com.google.android.overlay.settings.safetycenter` | added | `1.0` | +88.3 KiB |
| apk | `com.google.android.verifier` | added | `1.0.866414232` | +2.96 MiB |
| apk | `com.google.android.verifier.overlay` | added | `17` | +8.3 KiB |
| apk | `com.hyper.gallery.plugin` | added | `5.4.2.9-global` | +19.47 MiB |
| apk | `com.mediatek.frameworksystemresoverlay` | added | `17` | +8.3 KiB |
| apk | `com.miui.misightservice` | added | `1.0.0.8.20261027001` | +7.98 MiB |
| apk | `com.miui.powerinsight.overlay` | added | `17` | +12.4 KiB |
| apk | `com.miui.settings.rro.common.overlay` | added | `1.0` | +45.06 MiB |
| apk | `com.xiaomi.finddevice` | added (moved from `system_ext`) | `20.0.8` | +5.85 MiB |
| apk | `com.xiaomi.mis` | added | `3.60.3-2026091517` | +23.13 MiB |
| apk | `com.android.appsearch.aiseal.config` | added | `17` | +8.5 KiB |
| apk | `com.android.contactspicker` | added | `17` | +4.01 MiB |
| apk | `com.android.eyedropper` | added | `17` | +1.79 MiB |
| apk | `com.android.privatespace` | added | `17` | +2.52 MiB |
| apk | `com.android.server.telecomui` | added | `17` | +447.3 KiB |
| apk | `com.android.wm.shell` | added | `17` | +3.58 MiB |
| apk | `com.mediatek.display.pqtuningbridge` | added | `17` | +1.48 MiB |
| apk | `com.miui.powerinsight` | added | `17` | +2.75 MiB |
| apk | `com.xiaomi.apn` | added | `29.0.0` | +101.0 KiB |
| apk | `com.xiaomi.carrierconfig` | added | `1.0.0` | +554.9 KiB |
| apk | `com.xiaomi.ecc` | added | `4.0.0` | +28.5 KiB |
| apk | `com.google.uwb.resources.overlay` | added | `1.0` | +8.3 KiB |
| apk | `com.mediatek.uwb.resources.overlay` | added | `1.0` | +8.3 KiB |
| apex | `com.android.bt` | removed | `360499999` | -45.77 MiB |
| apk | `com.ebay.carrier` | removed | `android-30` | -7.3 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | removed | `16` | -102.1 KiB |
| apk | `com.google.android.gms` | removed | `26.04.38 (260400-867839860)` | -199.27 MiB |
| apk | `com.google.android.onetimeinitializer` | removed | `16-14848146` | -1.04 MiB |
| apk | `com.miui.safetycenter.config.overlay` | removed | `16` | -8.3 KiB |
| apk | `com.android.providers.media` | removed | `16` | -953.4 KiB |
| apk | `com.android.statementservice` | removed | `1.0` | -1.88 MiB |
| apk | `com.mediatek.duraspeed` | removed | `3.0` | -141.2 KiB |
| apk | `com.mediatek.smartratswitch.service` | removed | `16` | -344.7 KiB |
| apk | `com.miui.daemon` | removed | `2.2.2` | -1.65 MiB |
| apk | `com.xiaomi.finddevice` | removed (moved to `product`) | `20.0.6` | -5.26 MiB |
| apex | `com.android.apex.cts.shim` | updated | `1` -> `1` | 0 B |
| apex | `com.android.i18n` | updated | `1` -> `1` | +1.71 MiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | +1.08 MiB |
| apex | `com.android.virt` | updated | `3` -> `370399999` | -44.0 KiB |
| apex | `com.google.android.adbd` | updated | `360528200` -> `370547060` | +764.0 KiB |
| apex | `com.google.android.adservices` | updated | `360918020` -> `370547060` | -484.0 KiB |
| apex | `com.google.android.appsearch` | updated | `360845360` -> `370549320` | +16.0 KiB |
| apex | `com.google.android.art` | updated | `360910040` -> `371000140` | +1.24 MiB |
| apex | `com.google.android.cellbroadcast` | updated | `360913060` -> `371017160` | +356.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `360528200` -> `371017160` | -1.60 MiB |
| apex | `com.google.android.conscrypt` | updated | `360913040` -> `370549380` | +332.0 KiB |
| apex | `com.google.android.devicelock` | updated | `343201000` -> `344503000` | +84.0 KiB |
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
| apex | `com.android.compos` | updated | `3` -> `370399999` | +1.05 MiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | +24.0 KiB |
| apex | `com.android.vndk.v33` | updated | `1` -> `1` | -84.0 KiB |
| apex | `com.android.vndk.v34` | updated | `1` -> `1` | +28.0 KiB |
| apk | `com.aura.oobe.vodafone` | updated | `8.4.2.0` -> `20.26.0.1.48` | +6.95 MiB |
| apk | `com.dti.telefonica` | updated | `23.0.20-1192` -> `24.0.15-1674` | +2.20 MiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `7.2.2R` -> `7.2.5R` | -488.3 KiB |
| apk | `com.google.ambient.streaming` | updated | `1.0` -> `1.1.2` | +4.1 KiB |
| apk | `com.google.android.apps.bard` | updated | `1.0.795460806` -> `1.0.946899233` | +292.6 KiB |
| apk | `com.google.android.apps.magazines` | updated | `5.97.0.597036872` -> `5.146.0.833830951` | +377.6 KiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20260126_00_RC00.phone_dynamic` -> `messages.android_20260720_05_RC00.phone_dynamic` | +30.84 MiB |
| apk | `com.google.android.apps.setupwizard.searchselector` | updated | `1.36.839559840` -> `1.36.962592890` | +1.16 MiB |
| apk | `com.google.android.apps.subscriptions.red` | updated | `1.268.772611286` -> `1.291.842200972` | +829.5 KiB |
| apk | `com.google.android.as` | updated | `B.19.playstore.oemfull.836618692` -> `C.5.playstore.oemfull.948771517` | +6.39 MiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.836669443` -> `1.0.release.960885322` | +1.86 MiB |
| apk | `com.google.android.calendar` | updated | `2026.02.0-854937005-release` -> `2026.21.0-924344952-release` | +1.15 MiB |
| apk | `com.google.android.contacts` | updated | `4.70.28.852482159` -> `4.84.30.948689135` | +436.9 KiB |
| apk | `com.google.android.dialer` | updated | `204.0.852029473` -> `231.0.952151464` | -1.82 MiB |
| apk | `com.google.android.overlay.gmsconfig.asi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.mi.appfinder` | updated | `1.5.11` -> `1.22.6` | +5.31 MiB |
| apk | `com.mi.global.bbs` | updated | `5.4.37` -> `5.4.40` | -1.60 MiB |
| apk | `com.mi.global.shop` | updated | `4.29.0` -> `4.37.2` | -3.52 MiB |
| apk | `com.mi.globalbrowser` | updated | `14.54.0.1-gn` -> `14.54.0.10-gn` | +4.0 KiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.48` -> `13.33.61` | +2.15 MiB |
| apk | `com.miui.compass` | updated | `16.2.8.0` -> `17.1.7.0` | +727.4 KiB |
| apk | `com.miui.cotaservice` | updated | `3.0.0` -> `3.0.0` | 0 B |
| apk | `com.miui.euicc` | updated | `4.0.8.1` -> `5.1.2.1` | 0 B |
| apk | `com.miui.huanji` | updated | `4.5.6.2` -> `4.6.2.4` | +187.7 KiB |
| apk | `com.miui.yellowpage` | updated | `23.0.260506` -> `24.0.260928` | +555.9 KiB |
| apk | `com.orange.aura.oobe` | updated | `9.1.42.1` -> `20.22.0.0.46` | +4.80 MiB |
| apk | `com.orange.update` | updated | `6.4.3` -> `6.5.2` | +220.2 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.250811` -> `2.0.260714` | -5.84 MiB |
| apk | `com.xiaomi.calendar` | updated | `G-17.1.8` -> `G-18.0.10` | -1.76 MiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.23` -> `3.6.7.27` | -418.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.5.03` -> `2.5.39` | +241.1 KiB |
| apk | `com.xiaomi.mipicks` | updated | `602-12.4.5.1` -> `602-15.2.4.0` | +12.13 MiB |
| apk | `de.telekom.tsc` | updated | `A17.02.00` -> `A17.03.00` | +58.0 KiB |
| apk | `org.ifaa.aidl.manager` | updated | `1.0.250812` -> `1.0.260714` | -5.78 MiB |
| apk | `android.aosp.overlay` | updated | `16` -> `17` | 0 B |
| apk | `android.aosp.overlay.telephony` | updated | `16` -> `17` | 0 B |
| apk | `android.auto_generated_characteristics_rro` | updated | `16` -> `17` | +72 B |
| apk | `android.autoinstalls.config.Xiaomi.model` | updated | `1` -> `1` | 0 B |
| apk | `android.miui.home.launcher.res` | updated | `16` -> `17` | 0 B |
| apk | `android.miui.overlay` | updated | `16` -> `17` | 0 B |
| apk | `android.miui.overlay.telephony` | updated | `16` -> `17` | 0 B |
| apk | `android.miui.poco.launcher.res` | updated | `16` -> `17` | 0 B |
| apk | `com.android.angle` | updated | `100` -> `100` | +293.3 KiB |
| apk | `com.android.bluetooth.overlay` | updated | `16` -> `17` | 0 B |
| apk | `com.android.camera` | updated | `6.4.000470.0` -> `6.7.000570.4` | +15.41 MiB |
| apk | `com.android.chrome` | updated | `143.0.7499.192` -> `150.0.7871.186` | +2.73 MiB |
| apk | `com.android.companiondevicemanager.auto_generated_characteristics_rro` | updated | `16` -> `17` | 0 B |
| apk | `com.android.deskclock` | updated | `17.61.0` -> `18.31.0` | +694.2 KiB |
| apk | `com.android.dreams.phototable` | updated | `16` -> `17` | 0 B |
| apk | `com.android.hotwordenrollment.okgoogle` | updated | `16` -> `17` | -553.3 KiB |
| apk | `com.android.hotwordenrollment.xgoogle` | updated | `16` -> `17` | -497.2 KiB |
| apk | `com.android.imsserviceentitlement` | updated | `16` -> `17` | +725.0 KiB |
| apk | `com.android.inputsettings.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.hole` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.waterfall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.gestural` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.threebutton` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.transparent` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.managedprovisioning.overlay` | updated | `16` -> `17` | 0 B |
| apk | `com.android.networkstack.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.nfc` | updated | `16` -> `17` | -3.05 MiB |
| apk | `com.android.overlay.circletosearch` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmscontactprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmssettingprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmssettings` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.systemui` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.android.phone.auto_generated_characteristics_rro` | updated | `16` -> `17` | 0 B |
| apk | `com.android.phone.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.10.21.103` -> `26.07.01.106` | +170.3 KiB |
| apk | `com.android.providers.settings.overlay` | updated | `16` -> `17` | 0 B |
| apk | `com.android.providers.telephony.auto_generated_characteristics_rro` | updated | `16` -> `17` | +16.0 KiB |
| apk | `com.android.providers.telephony.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.role.notes.enabled` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.server.telecom.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.settings.intelligence` | updated | `16` -> `17` | +76.4 KiB |
| apk | `com.android.settings.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.soundrecorder` | updated | `7.8.9.3-bc34f3e22` -> `8.1.10-f70e15704` | -1.04 MiB |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.systemui.navigation.bar.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.systemui.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.android.theme.font.notoserifsource` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `3.0.5.14-global` -> `3.4.1.31-global` | +1.34 MiB |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.updater` | updated | `9.3.5` -> `9.7.5` | +2.48 MiB |
| apk | `com.android.vending` | updated | `50.1.33-29 [0] [PR] 867780628` -> `52.6.26-34 [0] [PR] 959312099` | -1.09 MiB |
| apk | `com.android.wifi.resources.xiaomi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.bsp.catchlog` | updated | `1.5.3` -> `1.7.2` | -127.8 KiB |
| apk | `com.google.android.accessibility.switchaccess` | updated | `1.16.1.798952610` -> `1.17.0.892789133` | +417.0 KiB |
| apk | `com.google.android.aicore` | updated | `0.stub.oem.aicore_stub_for_android_B_RC02.728786427` -> `0.stub.oem.stub_aicore_20260302.01_RC00.877448964` | 0 B |
| apk | `com.google.android.apps.docs` | updated | `2.26.027.4.all.alldpi` -> `2.26.307.6.all.alldpi` | +2.60 MiB |
| apk | `com.google.android.apps.maps` | updated | `25.27.04.777251107` -> `26.23.01.924285238` | +48.29 MiB |
| apk | `com.google.android.apps.photos` | updated | `7.59.0.856624550` -> `7.86.0.956040398` | +5.63 MiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.833807547` -> `1.0.966305932` | +6.67 MiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2026.01.08.855751933.1-release_gms` -> `2026.06.25.937868381.0-release_gms` | +830.0 KiB |
| apk | `com.google.android.apps.tachyon` | updated | `342.0.855104646.duo.android_20260112.01_p0` -> `370.0.954867028.duo.android_20260727.00_p2` | +3.99 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.36.834316632 (787857)` -> `1.45.943090596 (856337)` | +4.88 MiB |
| apk | `com.google.android.apps.youtube.music` | updated | `9.03.52` -> `9.31.51` | +3.15 MiB |
| apk | `com.google.android.cellbroadcastreceiver.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.google.android.cellbroadcastservice.overlay.miui` | updated | `16` -> `17` | 0 B |
| apk | `com.google.android.configupdater` | updated | `16-14848146` -> `36.0.7` | +2.62 MiB |
| apk | `com.google.android.gm` | updated | `2025.12.29.855765709.Release` -> `2026.07.27.955297563.Release` | +19.29 MiB |
| apk | `com.google.android.gms.location.history` | updated | `1.2` -> `1.2` | -20.0 KiB |
| apk | `com.google.android.gms.supervision` | updated | `1.0.800961816.phone` -> `1.0.881395152.phone` | +1.89 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `17.5.42.ve.arm64` -> `17.46.15.ve.arm64` | +17.97 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `16.5.2.838613058-release-arm64-v8a` -> `17.8.4.939743344-release-arm64-v8a` | +3.35 MiB |
| apk | `com.google.android.marvin.talkback` | updated | `16.2.0.855052621` -> `17.0.1.926549743` | +663.4 KiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-09-01S+` -> `2026-06-01S+` | +4.0 KiB |
| apk | `com.google.android.overlay.devicelockcontroller` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.common` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.geotz` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.gsa` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.personalsafety` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.photos` | updated | `1.0` -> `1.0` | 0 B |
| ... | `... and 234 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+395 / -230 / 591 DT_NEEDED changed, 1658 rebuilt)</summary>

- Added `system/system/bin/aisealhostservice` (aarch64)
- Added `system/system/bin/aoad` (aarch64)
- Added `system/system/bin/bpftool` (aarch64)
- Added `system/system/bin/casefolding_remover` (aarch64)
- Added `system/system/bin/evemu-record` (aarch64)
- Added `system/system/bin/hidservice` (aarch64)
- Added `system/system/bin/kcmdlinemodprobe` (aarch64)
- Added `system/system/bin/mediacodeclist_generator` (aarch64)
- Added `system/system/bin/mieed` (aarch64)
- Added `system/system/bin/mmd` (aarch64)
- Added `system/system/bin/mmd_setup` (aarch64)
- Added `system/system/bin/pipelineinfosuploader` (aarch64)
- Added `system/system/bin/zygote_next` (aarch64)
- Added `system/system/lib/aconfig_libgui_flags_c_lib.so` (arm)
- Added `system/system/lib/adb_jni_pairing_server_flags_cc_lib.so` (arm)
- Added `system/system/lib/android.hardware.audio.common-V5-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.core-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.core.sounddose-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.sounddose-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.contexthub-V5-ndk.so` (arm)
- Added `system/system/lib/android.hardware.drm-V2-ndk.so` (arm)
- Added `system/system/lib/android.hardware.gnss-V7-cpp.so` (arm)
- Added `system/system/lib/android.hardware.graphics.common-V7-ndk.so` (arm)
- Added `system/system/lib/android.hardware.graphics.composer3-V5-ndk.so` (arm)
- Added `system/system/lib/android.hardware.media.c2-V2-ndk.so` (arm)
- Added `system/system/lib/android.hardware.power-V7-ndk.so` (arm)
- Added `system/system/lib/android.hardware.radio-V5-ndk.so` (arm)
- Added `system/system/lib/android.hardware.radio.config@1.1.so` (arm)
- Added `system/system/lib/android.hardware.radio.config@1.2.so` (arm)
- Added `system/system/lib/android.hardware.radio.config@1.3.so` (arm)
- Added `system/system/lib/android.hardware.radio@1.5.so` (arm)
- Added `system/system/lib/android.hardware.radio@1.6.so` (arm)
- Added `system/system/lib/android.hardware.usb.flags-aconfig-cc-lib.so` (arm)
- Added `system/system/lib/android.hardware.vibrator-V4-ndk.so` (arm)
- Added `system/system/lib/android.media.audio-aconfig-cc.so` (arm)
- Added `system/system/lib/android.media.audio.common.types-V5-cpp.so` (arm)
- Added `system/system/lib/android.media.audio.common.types-V5-ndk.so` (arm)
- Added `system/system/lib/android.media.audio.eraser.types-V2-ndk.so` (arm)
- Added `system/system/lib/android.media.codec-aconfig-cc.so` (arm)
- Added `system/system/lib/attentionmanager_native_aidl-cpp.so` (arm)
- Added `system/system/lib/chre_flags_c_lib.so` (arm)
- Added `system/system/lib/com.fingerprints.fpc.extension-V1-ndk.so` (arm)
- Added `system/system/lib/contexthub_data_flow.so` (arm)
- Added `system/system/lib/dropboxmanager_aidl-cpp.so` (arm)
- Added `system/system/lib/lib-camera-compatibility-info-api.so` (arm)
- Added `system/system/lib/libFraunhoferAAC.so` (arm)
- Added `system/system/lib/libaaudio_internal_builder.so` (arm)
- Added `system/system/lib/libaaudio_internal_core.so` (arm)
- Added `system/system/lib/libaaudio_internal_fifo.so` (arm)
- ... and 345 more added binaries in diff JSON
- Removed `system/system/bin/mini-keyctl` (aarch64)
- Removed `system/system/bin/otapreopt` (aarch64)
- Removed `system/system/bin/otapreopt_chroot` (aarch64)
- Removed `system/system/bin/wificond` (aarch64)
- Removed `system/system/lib/android.frameworks.schedulerservice@1.0.so` (arm)
- Removed `system/system/lib/android.frameworks.stats@1.0.so` (arm)
- Removed `system/system/lib/android.hardware.audio.common-V4-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.core-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.core.sounddose-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.effect-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.sounddose-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.biometrics.fingerprint@2.1.so` (arm)
- Removed `system/system/lib/android.hardware.configstore-utils.so` (arm)
- Removed `system/system/lib/android.hardware.configstore@1.0.so` (arm)
- Removed `system/system/lib/android.hardware.configstore@1.1.so` (arm)
- Removed `system/system/lib/android.hardware.drm-V1-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.gnss-V6-cpp.so` (arm)
- Removed `system/system/lib/android.hardware.graphics.composer3-V4-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.ir@1.0.so` (arm)
- Removed `system/system/lib/android.hardware.light@2.0.so` (arm)
- Removed `system/system/lib/android.hardware.media.c2-V1-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.memtrack@1.0.so` (arm)
- Removed `system/system/lib/android.hardware.power-V6-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.radio-V4-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.radio.deprecated@1.0.so` (arm)
- Removed `system/system/lib/android.hardware.vibrator-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.vr@1.0.so` (arm)
- Removed `system/system/lib/android.media.audio.common.types-V1-ndk.so` (arm)
- Removed `system/system/lib/android.media.audio.common.types-V4-cpp.so` (arm)
- Removed `system/system/lib/android.media.audio.common.types-V4-ndk.so` (arm)
- Removed `system/system/lib/android.media.audio.eraser.types-V1-ndk.so` (arm)
- Removed `system/system/lib/android.os.flags-aconfig-cc-host.so` (arm)
- Removed `system/system/lib/libPlatformProperties.so` (arm)
- Removed `system/system/lib/libaaudio_internal.so` (arm)
- Removed `system/system/lib/libandroid_log_sys.dylib.so` (arm)
- Removed `system/system/lib/libbitflags.dylib.so` (arm)
- Removed `system/system/lib/libcutils_bindgen.dylib.so` (arm)
- Removed `system/system/lib/libinputflinger_base.so` (arm)
- Removed `system/system/lib/libinputreader.so` (arm)
- Removed `system/system/lib/liblibc.dylib.so` (arm)
- Removed `system/system/lib/libmemoffset.dylib.so` (arm)
- Removed `system/system/lib/libnblog.so` (arm)
- Removed `system/system/lib/libnix.dylib.so` (arm)
- Removed `system/system/lib/libonce_cell.dylib.so` (arm)
- Removed `system/system/lib/libprotobuf-cpp-full.so` (arm)
- Removed `system/system/lib/libprotobuf-cpp-lite.so` (arm)
- Removed `system/system/lib/librustutils.dylib.so` (arm)
- Removed `system/system/lib/libschedulerservicehidl.so` (arm)
- Removed `system/system/lib/libsystem_properties_bindgen_sys.dylib.so` (arm)
- Removed `system/system/lib/mediametricsservice-aidl-cpp.so` (arm)
- ... and 180 more removed binaries in diff JSON
- Dependencies changed `system/system/bin/aconfigd-system`: +libkernlog.dylib.so; -libclap_lex.dylib.so
- Dependencies changed `system/system/bin/apexd`: +libprotobuf-cpp-full-6.33.5.so; -apexd_flags_c_lib.so,libprotobuf-cpp-full.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/audioserver`: +android.hardware.audio.core.sounddose-V4-ndk.so,android.media.audio.common.types-V5-cpp.so,libaaudio_internal_core.so,libaaudio_internal_fifo.so,libaaudio_internal_mmap.so,libaaudio_internal_utils.so,libaudiobase.so,libaudioflinger.so,libaudiopolicyservice.so,libperfsense.so,libtinyxml2.so,libuniperf_client_system.so; -android.hardware.audio.core.sounddose-V3-ndk.so,android.media.audio.common.types-V4-cpp.so,libPlatformProperties.so,libaaudio_internal.so,libnblog.so
- Dependencies changed `system/system/bin/blank_screen`: -android.hardware.light@2.0.so,libhidlbase.so
- Dependencies changed `system/system/bin/bootanimation`: +libbootanimation_preapex.so,libxqos.so; -libbootanimation.so
- Dependencies changed `system/system/bin/bootstat`: +libstatssocket.so; -libstatslog.so
- Dependencies changed `system/system/bin/bpfloader`: +libenv_filter.dylib.so,libregex_automata.dylib.so,librustutils.dylib.so
- Dependencies changed `system/system/bin/bugreportz`: +libprocessgroup.so
- Dependencies changed `system/system/bin/cameraserver`: +android.companion.virtualdevice.flags-aconfig-cc.so,android.hardware.graphics.common-V7-ndk.so,libcameracompatbilityinfo.so,libstatspull.so,libstatssocket.so,lights_flags_cc_lib.so,process_info_service_aidl-cpp.so; -android.hardware.graphics.common-V6-ndk.so,libguiflags.so,media_permission-aidl-cpp.so
- Dependencies changed `system/system/bin/credstore`: +android.hardware.security.keymint-V5-ndk.so; -android.hardware.security.keymint-V4-ndk.so
- Dependencies changed `system/system/bin/dmctl`: +libcrypto_utils.so,liblp.so
- Dependencies changed `system/system/bin/dumpstate`: +android.os.flags-aconfig-cc-host.so,libgui.so,libprocessgroup.so; -android.hardware.dumpstate@1.0.so,android.hardware.dumpstate@1.1.so
- Dependencies changed `system/system/bin/gatekeeperd`: +android.hardware.security.keymint-V5-ndk.so; -android.hardware.security.keymint-V4-ndk.so,lib_android_keymaster_keymint_utils.so
- Dependencies changed `system/system/bin/gpu_counter_producer`: +libbase.so
- Dependencies changed `system/system/bin/gpuservice`: +libprotobuf-cpp-lite-6.33.5.so,libstatslog_gpustats.so; -gpuservice_multiuser_flags_c_lib.so,libaconfig_storage_read_api_cc.so,libprotobuf-cpp-lite.so,libstatslog.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/hw/android.system.suspend-service`: +libbpf_minimal.so; -libhidlbase.so
- Dependencies changed `system/system/bin/idmap2`: +libaconfig_storage_read_api_cc.so,liblog.so,libprotobuf-cpp-lite-6.33.5.so,server_configurable_flags.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/idmap2d`: +libaconfig_storage_read_api_cc.so,liblog.so,libprotobuf-cpp-lite-6.33.5.so,server_configurable_flags.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/incidentd`: +libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/init`: +lib_opcust_mount_helper.so,libcrypto.so,libjsoncpp.so,libssl.so; -libkeyutils.so
- Dependencies changed `system/system/bin/kcmdlinectrl`: +lib_com_android_kcmdline_cc_flags.so
- Dependencies changed `system/system/bin/keystore2`: +libdl.so
- Dependencies changed `system/system/bin/keystore_cli_v2`: +android.system.keystore2-V6-ndk.so,libprotobuf-cpp-lite-6.33.5.so; -android.system.keystore2-V5-ndk.so,libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/logcat`: +libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/logd`: +liburingutils.so,logd_flags_c_lib.so
- Dependencies changed `system/system/bin/lpdumpd`: +libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/lshal`: +apex_aidl_interface-cpp.so,libbinder.so,packagemanager_aidl-cpp.so
- Dependencies changed `system/system/bin/mediametrics`: +mediametricsservice-aidl-V1-cpp.so; -mediametricsservice-aidl-cpp.so,packagemanager_aidl-cpp.so
- Dependencies changed `system/system/bin/ndc`: +netd_aidl_interface-V18-cpp.so; -netd_aidl_interface-V17-cpp.so
- Dependencies changed `system/system/bin/netd`: +libaconfig_storage_read_api_cc.so,netd_aidl_interface-V18-cpp.so; -netd_aidl_interface-V17-cpp.so
- Dependencies changed `system/system/bin/odsign`: +libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/prng_seeder`: +libaho_corasick.dylib.so; -libclap_lex.dylib.so
- Dependencies changed `system/system/bin/run-as`: +activitymanager_structured_aidl-cpp.so,libbinder.so,libutils.so
- Dependencies changed `system/system/bin/sfdo`: -libclap_lex.dylib.so
- Dependencies changed `system/system/bin/simpleperf`: +libpcre2.so,libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/snapshotctl`: +libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so,libstatslog.so
- Dependencies changed `system/system/bin/spkcal`: +libaudiobase.so
- Dependencies changed `system/system/bin/storaged`: +android.hardware.health-V5-ndk.so,libprotobuf-cpp-lite-6.33.5.so; -android.hardware.health-V4-ndk.so,libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/surfaceflinger`: +android.hardware.graphics.common-V7-ndk.so,android.hardware.graphics.composer3-V5-ndk.so,android.hardware.power-V7-ndk.so,libmisight.so,libperfetto_c.so,libprotobuf-cpp-lite-6.33.5.so,libsf_metadata.so,libskuparser_cpp.so,libstatslog_surfaceflinger_bootstrap.so,libsurfaceflinger_common_shared.so,libxqos.so,vendor.mediatek.framework.mtksf_ext-V11-ndk.so; -android.hardware.configstore-utils.so,android.hardware.configstore@1.0.so,android.hardware.configstore@1.1.so,android.hardware.graphics.common-V6-ndk.so,android.hardware.graphics.composer3-V4-ndk.so,android.hardware.power-V6-ndk.so,android.os.flags-aconfig-cc-host.so,libgralloc_extra_sys.so,libprotobuf-cpp-lite.so,libstatslog_surfaceflinger.so,vendor.mediatek.framework.mtksf_ext-V9-ndk.so
- Dependencies changed `system/system/bin/update_engine`: +libext2_uuid.so,libfec_rs.so,libgptresize.so,libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/update_verifier`: +libprotobuf-cpp-lite-6.33.5.so; -libprotobuf-cpp-lite.so
- Dependencies changed `system/system/bin/usbd`: +android.hardware.usb.gadget-V2-ndk.so,libaconfig_storage_read_api_cc.so; -android.hardware.usb.gadget-V1-ndk.so
- Dependencies changed `system/system/bin/virtual_camera`: +libcamera_client.so,libmediandk.so
- Dependencies changed `system/system/bin/vold`: +android.system.keystore2-V6-ndk.so,libfec_rs.so; -android.system.keystore2-V5-ndk.so,libkeyutils.so
- Dependencies changed `system/system/lib/aaudio-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/android.companion.virtual.virtualdevice_aidl-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/android.hardware.common-V2-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/android.hardware.common.fmq-V1-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/android.hardware.graphics.allocator-V2-ndk.so`: +android.hardware.graphics.common-V7-ndk.so; -android.hardware.graphics.common-V6-ndk.so
- Dependencies changed `system/system/lib/android.hardware.power.stats-V1-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/android.hardware.tv.input-V3-ndk.so`: +android.media.audio.common.types-V5-ndk.so; -android.media.audio.common.types-V1-ndk.so
- Dependencies changed `system/system/lib/android.os.statsbootstrap_aidl-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/android.system.suspend.control-V1-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/android.system.suspend.control.internal-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/audio-permission-aidl-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/audioclient-types-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/audioflinger-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/audiopolicy-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/audiopolicy-types-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/av-audio-types-aidl-ndk.so`: +android.hardware.audio.core-V4-ndk.so; -android.hardware.audio.core-V3-ndk.so
- Dependencies changed `system/system/lib/av-types-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/capture_state_listener-aidl-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/dynamic_instrumentation_manager_aidl-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/effect-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so,libcutils.so
- Dependencies changed `system/system/lib/framework-permission-aidl-cpp.so`: -libcutils.so
- Dependencies changed `system/system/lib/graphicbuffersource-aidl-ndk.so`: +android.hardware.graphics.common-V7-ndk.so; -android.hardware.graphics.common-V6-ndk.so
- Dependencies changed `system/system/lib/libEGL.so`: +libapexsupport.so; -android.hardware.configstore-utils.so,android.hardware.configstore@1.0.so,libaconfig_storage_read_api_cc.so
- Dependencies changed `system/system/lib/libRSCpuRef.so`: +libbase.so
- Dependencies changed `system/system/lib/libSurfaceFlingerProp.so`: -android.hardware.configstore-utils.so,android.hardware.configstore@1.0.so,android.hardware.configstore@1.1.so
- Dependencies changed `system/system/lib/libaaudio.so`: +android.media.audio.common.types-V5-cpp.so,com.android.media.aaudio-aconfig-cc.so,com.android.media.audioserver-aconfig-cc.so,libaaudio_internal_builder.so,libaaudio_internal_core.so,libaaudio_internal_fifo.so,libaaudio_internal_legacy.so,libaaudio_internal_mmap.so,libaaudio_internal_utils.so,libaudiobase.so; -framework-permission-aidl-cpp.so,libaaudio_internal.so,libaudioclient.so,libmediautils.so
- Dependencies changed `system/system/lib/libandroid.so`: +android.hardware.power-V7-ndk.so,libcom.android.tethering.connectivity_native.so; -android.hardware.configstore-utils.so,android.hardware.configstore@1.0.so,android.hardware.power-V6-ndk.so
- Dependencies changed `system/system/lib/libandroid_net.so`: +libcom.android.tethering.connectivity_native.so
- Dependencies changed `system/system/lib/libandroid_runtime.so`: +aconfig_text_flags_c_lib.so,android.hardware.contexthub-V5-ndk.so,android.media.audio.common.types-V5-cpp.so,chre_flags_c_lib.so,contexthub_data_flow.so,libaudiobase.so,libcameracompatbilityinfo.so,libcore_jni_flags_c.so,libguiflags.so,libperfetto_framework_jni.so,libprocessgroup_platform.so,libprotolog.so,pw_allocator.so; -android.media.audio.common.types-V4-cpp.so,libPlatformProperties.so,libandroid_net.so
- Dependencies changed `system/system/lib/libandroid_servers.so`: +aconfig_libgui_flags_c_lib.so,adb_jni_pairing_server_flags_cc_lib.so,android.hardware.gnss-V7-cpp.so,android.hardware.graphics.common-V7-ndk.so,android.hardware.power-V7-ndk.so,android.hardware.vibrator-V4-ndk.so,android.media.audio.common.types-V5-ndk.so,attentionmanager_native_aidl-cpp.so,libattention_native.so,libaudiobase.so,libbindernetlink.so,libstatslog_inputflinger.so,libstatslog_surfaceflinger.so,libvibrationflinger.so; -android.frameworks.schedulerservice@1.0.so,android.frameworks.stats@1.0.so,android.hardware.gnss-V6-cpp.so,android.hardware.graphics.common-V6-ndk.so,android.hardware.ir@1.0.so,android.hardware.light@2.0.so,android.hardware.power-V6-ndk.so,android.hardware.power@1.0.so,android.hardware.power@1.1.so,android.hardware.power@1.2.so,android.hardware.power@1.3.so,android.hardware.vibrator-V3-ndk.so,android.hardware.vr@1.0.so,android.media.audio.common.types-V1-ndk.so,android_location_flags_c_lib.so,libPlatformProperties.so,libinputflinger_base.so,libschedulerservicehidl.so,libstatslog.so
- Dependencies changed `system/system/lib/libaudio_aidl_conversion_common_cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V4-cpp.so
- Dependencies changed `system/system/lib/libaudio_aidl_conversion_common_ndk.so`: +android.hardware.audio.common-V5-ndk.so,android.media.audio.common.types-V5-ndk.so; -android.hardware.audio.common-V4-ndk.so,android.media.audio.common.types-V4-ndk.so
- Dependencies changed `system/system/lib/libaudio_aidl_conversion_common_ndk_cpp.so`: +android.media.audio.common.types-V5-cpp.so,android.media.audio.common.types-V5-ndk.so; -android.media.audio.common.types-V4-cpp.so,android.media.audio.common.types-V4-ndk.so
- Dependencies changed `system/system/lib/libaudio_aidl_conversion_core_ndk.so`: +android.hardware.audio.common-V5-ndk.so,android.hardware.audio.core-V4-ndk.so,android.media.audio.common.types-V5-ndk.so; -android.hardware.audio.common-V4-ndk.so,android.hardware.audio.core-V3-ndk.so,android.media.audio.common.types-V4-ndk.so
- Dependencies changed `system/system/lib/libaudio_aidl_conversion_effect_ndk.so`: +android.hardware.audio.common-V5-ndk.so,android.hardware.audio.effect-V4-ndk.so,android.media.audio.common.types-V5-ndk.so; -android.hardware.audio.common-V4-ndk.so,android.hardware.audio.effect-V3-ndk.so,android.media.audio.common.types-V4-ndk.so
- Dependencies changed `system/system/lib/libaudioclient.so`: +android.media.audio.common.types-V5-cpp.so,libaaudio_internal_core.so,libaaudio_internal_fifo.so,libaaudio_internal_mmap.so,libaaudio_internal_utils.so,libaudiobase.so,libaudiocloudctrl.so,libxqos.so; -android.media.audio.common.types-V4-cpp.so,android.media.audiopolicy-aconfig-cc.so,audiopolicy-aidl-cpp.so,audiopolicy-types-aidl-cpp.so,capture_state_listener-aidl-cpp.so,libaudiopolicy.so,libnblog.so,libskuparser_cpp.so,packagemanager_aidl-cpp.so,spatializer-aidl-cpp.so,volumegroupcallback-aidl-cpp.so
- ... and 511 more dependency changes in diff JSON

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 43 | 12 | 49 | 319 | 0 |
| `mi_product` | 22 | 0 | 0 | 0 | 0 |
| `odm` | 4 | 0 | 113 | 1068 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 242 | 169 | 591 | 1091 | 186 |
| `system` | 638 | 194 | 2551 | 1480 | 1011 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 328 | 188 | 1631 | 1077 | 759 |
| `vendor` | 26 | 879 | 99 | 5078 | 0 |
| `vendor_dlkm` | 6 | 0 | 245 | 8 | 0 |

> Note: 41 diff hunk/table section(s) were truncated in Markdown/JSON (`boot_ramdisk:vendor_boot/vendor_ramdisk00_type1:vendor_file_contexts, boot_ramdisk:vendor_boot/vendor_ramdisk01_recovery:vendor_file_contexts, kernel_modules:changed_md_list, vintf:hals_md_list, init_and_fstab:system/system/etc/init/atrace.rc, init_and_fstab:system/system/etc/init/hw/init.rc, init_and_fstab:system/system/etc/init/netbpfload.rc, init_and_fstab:system/system/etc/init/perfetto.rc`, ...).
