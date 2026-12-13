# Firmware Diff: `OS2.0.207.0.VNERUXM` -> `OS3.0.2.0.WNERUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Russia (`ru`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| Build Date | 2025-12-18 | 2026-02-01 |
| HyperOS | 2.2 | 3.0 |
| Android | 15.0 | 16.0 |
| Security Patch | 2025-12-01 | 2026-02-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` | `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 39 total (39 modified, 0 added, 0 removed; 21 unchanged) |
| Dynamic `super` partitions resized / added / removed | 8 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=True, dtb=True, dtbo=False, modem=True |
| Functional property changes (metadata churn) | 128 functional (44 build-metadata props, 452 regional cust/opcust *.prop profiles folded) |
| VINTF HAL changes | 183 |
| APKs added / removed / updated | +15 / -10 / ~339 |
| APEX modules added / removed / updated | +3 / -6 / ~32 |
| Partition filesystem entries | +1687 / -1014 / ~4979 (9762 unchanged, 1825 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version changed:** `Linux version 6.1.115-android14-11-ga2521ca27699-ab13294383` -> `Linux version 6.1.138-android14-11-g44bda9e8f6e9-ab13792638`

- **`init_boot.img`**: `ramdisk`: +0 / -1 / ~1 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +0 / -0 / ~224 entries; `vendor_ramdisk01_recovery`: +0 / -0 / ~5 entries
- **Kernel modules (`.ko`)**: 514 -> 516 (+2 / -0 / ~514 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Added: `vendor_dlkm/lib/modules/scene_swappiness.ko`
- Added: `vendor_dlkm/lib/modules/unfairmem.ko`
- Vermagic group (454 modules in `vendor_boot`, `vendor_dlkm`): `6.1.115-android14-11-gc7f364129757 SMP preempt mod_unload modversions aarch64` -> `6.1.138-android14-11-gdd83a2647cf4 SMP preempt mod_unload modversions aarch64`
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
  - ... and 434 more in this group in diff JSON
- Vermagic group (60 modules in `system_dlkm`): `6.1.115-android14-11-ga2521ca27699-ab13294383 SMP preempt mod_unload modversions aarch64` -> `6.1.138-android14-11-g44bda9e8f6e9-ab13792638 SMP preempt mod_unload modversions aarch64`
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
@@ -4,20 +4,19 @@
 ####################################
 ro.product.bootimage.brand=Xiaomi
-ro.product.bootimage.device=degas
-ro.product.bootimage.manufacturer=Xiaomi
-ro.product.bootimage.model=2406APNFAG
-ro.product.bootimage.name=degas_ru
-ro.product.bootimage.marketname=Xiaomi 14T
-ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Thu Dec 18 08:46:14 UTC 2025
-ro.bootimage.build.date.utc=1766047574
-ro.bootimage.build.fingerprint=Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys
-ro.bootimage.build.id=UP1A.231005.007
+ro.product.bootimage.device=missi
+ro.product.bootimage.manufacturer=unknown
+ro.product.bootimage.model=missi
+ro.product.bootimage.name=missi
+ro.bootimage.build.date=Sun Feb  1 21:10:09 CST 2026
+ro.bootimage.build.date.utc=1769951409
+ro.bootimage.build.fingerprint=Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys
+ro.bootimage.build.id=BP2A.250605.031.A3
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=OS2.0.207.0.VNERUXM
-ro.bootimage.build.version.release=14
-ro.bootimage.build.version.release_or_codename=14
-ro.bootimage.build.version.sdk=34
+ro.bootimage.build.version.incremental=OS3.0.2.0.WNERUXM
+ro.bootimage.build.version.release=16
+ro.bootimage.build.version.release_or_codename=16
+ro.bootimage.build.version.sdk=36
+ro.bootimage.build.version.sdk_full=36.0
 # end of file
 
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_file_contexts
+++ b/vendor_ramdisk00_type1:vendor_file_contexts
@@ -14,5 +14,4 @@
 /(vendor|system/vendor)/bin/bip_ap u:object_r:bip_ap_exec:s0
 /(vendor|system/vendor)/bin/md_rfs u:object_r:md_rfs_exec:s0
-/(vendor|system/vendor)/bin/hwinfo                        u:object_r:hwinfo_exec:s0
 /(vendor|system/vendor)/bin/miwild u:object_r:miwild_exec:s0
 /(vendor|system/vendor)/bin/minetd u:object_r:minetd_exec:s0
@@ -47,5 +46,4 @@
 /(vendor|system/vendor)/bin/wo_stroke                                                   u:object_r:wo_stroke_exec:s0
 /(vendor|system/vendor)/bin/netdagent u:object_r:netdagent_exec:s0
-/(vendor|system/vendor)/bin/mtkdump64                  u:object_r:mtkdump64_exec:s0
 /(vendor|system/vendor)/bin/hw/hostapd                                        u:object_r:hal_wifi_hostapd_default_exec:s0
 /(vendor|system/vendor)/bin/fuelgauged                                             u:object_r:fuelgauged_exec:s0
@@ -58,5 +56,4 @@
 /(vendor|system/vendor)/bin/pwrctl_cmd      u:object_r:pwrctl_cmd_exec:s0
 /(vendor|system/vendor)/bin/aee_aedv64       u:object_r:aee_aedv_exec:s0
-/(vendor|system/vendor)/bin/minidump64                  u:object_r:minidump64_exec:s0
 /(vendor|system/vendor)/bin/gsm0710muxd                                            u:object_r:gsm0710muxd_exec:s0
 /(vendor|system/vendor)/bin/agnss_proxy                                            u:object_r:agnss_proxy_exec:s0
@@ -85,4 +82,5 @@
 /(vendor|system/vendor)/bin/aee_aedv64_v2    u:object_r:aee_aedv_exec:s0
 /(vendor|system/vendor)/bin/batterysecret            u:object_r:batterysecret_exec:s0
+/(vendor|system/vendor)/bin/hypsys_vendor    u:object_r:hal_misys_vendor_default_exec:s0
 /(odm|vendor|system/vendor)/bin/mtd_mitee     u:object_r:hal_mtdservice_default_exec:s0
 /(vendor|system/vendor)/bin/charge_logger       u:object_r:charge_logger_exec:s0
@@ -114,5 +112,4 @@
 /(vendor|system/vendor)/app/mcRegistry(/.*)?                       u:object_r:mobicore_vendor_file:s0
 /(odm|vendor/odm|system/vendor)/bin/payjoyca     u:object_r:hal_mpayjoyca_default_exec:s0
-/(vendor|system/vendor)/bin/monitor_ee_crash           u:object_r:monitor_ee_crash_exec:s0
 /(vendor|system/vendor)/bin/hw/wpa_supplicant                                 u:object_r:hal_wifi_supplicant_default_exec:s0
 /(vendor|system/vendor)/bin/vndservicemanager                                 u:object_r:vndservicemanager_exec:s0
@@ -125,5 +122,4 @@
 /(vendor|odm|system/vendor)/etc/charger(/.*)?       u:object_r:batteryantiaging_cfg_file:s0
 /(vendor|system/vendor|odm)/bin/hw/mfp-daemon   u:object_r:hal_fingerprint_default_exec:s0
-/(vendor|system/vendor)/bin/general_service64           u:object_r:minidump64_exec:s0
 /(vendor|system/vendor)/bin/nvram_agent_binder                                     u:object_r:mtk_hal_nvramagent_exec:s0
 /(vendor|system/vendor)/bin/hw/camerahalserver                                              u:object_r:mtk_hal_camera_exec:s0
@@ -170,4 +166,5 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.boot-service.mtk u:object_r:hal_bootctl_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.dolby\.media\.c2@1\.0-service           u:object_r:mediacodec_exec:s0
+/(odm|vendor/odm)/bin/hw/vendor\.xiaomi\.hardware\.seaaudio-service           u:object_r:hal_seaaudio_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.light@2\.0-service          u:object_r:hal_light_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.power@1\.0-service          u:object_r:hal_power_default_exec:s0
@@ -187,6 +184,6 @@
 /(vendor|system/vendor)/bin/hw/vendor\.nxp\.hardware\.nfc@1\.1-service     u:object_r:hal_nfc_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.nxp\.hardware\.nfc@1\.2-service     u:object_r:hal_nfc_default_exec:s0
+/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver-service\.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|odm)/bin/hw/vendor\.novatek\.hardware\.visdisplaysrv-service u:object_r:hal_visdisplaysrv_default_exec:s0
-/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver-service\.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.evs(.*)?          u:object_r:hal_evs_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.cas@1\.[0-2]-service            u:object_r:hal_cas_default_exec:s0
@@ -230,9 +227,8 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.audio\.service\.mediatek                  u:object_r:mtk_hal_audio_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.pq@2\.2-service u:object_r:mtk_hal_pq_exec:s0
+/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver@1\.0-service.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.micharge-service     u:object_r:hal_micharge_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.xiaomi\.hardware\.mimd@1\.0-service      u:object_r:hal_mimd_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.blackbox.service     u:object_r:hal_blackboximpl_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.swap@1.0-service     u:object_r:hal_swap_default_exec:s0
-/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver@1\.0-service.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.input\.processor-service     u:object_r:hal_input_processor_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.power\.stats@1\.0-service   u:object_r:hal_power_stats_default_exec:s0
@@ -248,8 +244,4 @@
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.mmagent-service u:object_r:mtk_hal_mmagent_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.thp@1\.0-service u:object_r:mtk_hal_thp_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@1.0-service     u:object_r:hal_misys_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@2.0-service     u:object_r:hal_misys_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@3.0-service     u:object_r:hal_misys_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@4.0-service     u:object_r:hal_misys_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.cas@1\.[0-2]-service-lazy       u:object_r:hal_cas_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.cas-service\.example-lazy       u:object_r:hal_cas_default_exec:s0
@@ -288,5 +280,4 @@
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.thh@2\.0-service u:object_r:teei_hal_thh_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.tui@2\.0-service u:object_r:teei_hal_tui_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.mtkblackbox.service    u:object_r:hal_mtkblackboximpl_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.audio\.service-aidl\.example     u:object_r:hal_audio_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.can@1\.0-service  u:object_r:hal_can_socketcan_exec:s0
@@ -307,8 +298,7 @@
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.capi@2\.0-service            u:object_r:teei_hal_capi_exec:s0
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_property_contexts
+++ b/vendor_ramdisk00_type1:vendor_property_contexts
@@ -909,4 +909,8 @@
 # mm video
 persist.vendor.video.vpp.json.broken          u:object_r:vendor_video_mi_prop:s0
+
+# MIUI ADD: Kernel_32bitTranslate
+ro.vendor.mi_fake_32bit_support                   u:object_r:vendor_mi_32bit_prop:s0
+
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -925,4 +929,14 @@
 vendor.wallpaper.color.start          u:object_r:vendor_color_prop:s0
 vendor.wallpaper.color.flag                u:object_r:vendor_color_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "vendor/xiaomi/proprietary/misys/hypsys/hypsys_vendor/common/default/sepolicy/common/modules_policy/property_contexts"
+# BSPLogProcessor
+vendor.minidump.is.valid     u:object_r:vendor_minidump64_prop:s0
+vendor.minidump.crash_reason u:object_r:vendor_minidump64_prop:s0
+vendor.blackbox.boot_index   u:object_r:vendor_minidump64_prop:s0
+vendor.ramdump.devpath       u:object_r:vendor_minidump64_prop:s0
+persist.vendor.hypsys_vendor.s3start_count  u:object_r:vendor_minidump64_prop:s0
+persist.vendor.stability.enable_dfd  u:object_r:vendor_persist_stability_enable_dfd:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -969,7 +983,11 @@
 #line 1 "vendor/xiaomi/proprietary/miface/impl/res/sepolicy/common/property_contexts"
 
-vendor.miface.*         u:object_r:vendor_miface_prop:s0
-ro.vendor.miface.*      u:object_r:vendor_miface_prop:s0
-persist.vendor.miface.* u:object_r:vendor_miface_prop:s0
+vendor.miface.                  u:object_r:vendor_miface_prop:s0
+ro.vendor.miface.               u:object_r:vendor_miface_prop:s0
+persist.vendor.miface.          u:object_r:vendor_miface_prop:s0
+
+vendor.debug.miface.            u:object_r:vendor_miface_debug_prop:s0
+ro.vendor.debug.miface.         u:object_r:vendor_miface_debug_prop:s0
+persist.vendor.debug.miface.    u:object_r:vendor_miface_debug_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -983,4 +1001,10 @@
 #line 1 "vendor/xiaomi/proprietary/mpayjoyca/aidl/default/sepolicy/property_contexts"
 persist.vendor.sys.pay.payjoy              u:object_r:vendor_payment_security_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "vendor/nxp/opensource/keymaster/SNxxx/sepolicy/property_contexts"
+# NFC properties
+vendor.nfc.min_firmware     u:object_r:vendor_nfc_prop:s0
+vendor.strongbox.triggerhmac   u:object_r:vendor_strongbox_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1231,4 +1255,6 @@
 vendor.display.enable_fb_scaling         u:object_r:vendor_displayfeature_prop:s0
 
+ro.vendor.display.enable_unlock_insert_black_frame     u:object_r:vendor_displayfeature_prop:s0
+
 ro.vendor.display.nature_mode.enable   u:object_r:vendor_displayfeature_prop:s0
 
@@ -1409,4 +1435,12 @@
 # property for frc support
 ro.vendor.gpp.frc.support        u:object_r:vendor_displayfeature_prop:s0
+
+# property for game sr
+ro.vendor.xiaomi.sr.support        u:object_r:vendor_displayfeature_prop:s0
+
+# property for adaptivehdr2
+ro.vendor.display.adaptive_hdr2.enable    u:object_r:vendor_displayfeature_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
 #line 1 "vendor/xiaomi/proprietary/mpbe/sepolicy/common/property_contexts"
 # mtk mpbe property
@@ -1436,14 +1470,4 @@
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
-#line 1 "vendor/xiaomi/proprietary/minidump/sepolicy/property_contexts"
-vendor.minidump.is.valid     u:object_r:vendor_minidump64_prop:s0
-vendor.minidump.crash_reason u:object_r:vendor_minidump64_prop:s0
-vendor.blackbox.boot_index   u:object_r:vendor_minidump64_prop:s0
-#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_service_contexts
+++ b/vendor_ramdisk00_type1:vendor_service_contexts
@@ -122,5 +122,5 @@
 vendor.mediatek.hardware.apmonitor.IApmService/default u:object_r:mtk_hal_apm_service:s0
 vendor.mediatek.hardware.dplanner2.IDPlanner/default               u:object_r:mtk_hal_dplanner_service:s0
-payjoy_access_service                                   u:object_r:payjoy_access_service:s0
+payjoy_access_service  u:object_r:payjoy_access_service:s0
 vendor.mediatek.hardware.aee.IAee/AEE u:object_r:mtk_hal_aee_service:s0
 vendor.mediatek.hardware.log.ILog/default                 u:object_r:mtk_hal_log_service:s0
@@ -136,5 +136,8 @@
 vendor.tms.tmsese_aidl.ITmsEse/default      u:object_r:tmsese_aidl_service:s0
 vendor.xiaomi.hardware.aidlbgservice.IBGService/default           u:object_r:hal_aidlbgservice_service:s0
-vendor.xiaomi.hardware.misys.common.IMiSysImpl/default       u:object_r:hal_misysimpl_service:s0
+vendor.xiaomi.hardware.misys.common.IMiSysImpl/default       u:object_r:hal_misys_vendor_service:s0
+vendor.xiaomi.hardware.blackbox.IBlackboxImpl/default            u:object_r:hal_misys_vendor_service:s0
+vendor.xiaomi.hardware.misys.common.IHypSysIntl/default      u:object_r:hal_misys_vendor_service:s0
+vendor.xiaomi.hardware.mtkblackbox.IMtkblackboxImpl/default            u:object_r:hal_misys_vendor_service:s0
 vendor.xiaomi.hardware.misys.core.IMiSysCore/default       u:object_r:hal_misyscore_service:s0
 vendor.xiaomi.hardware.aidl.mtdservice.IMTService/default        u:object_r:hal_mtdservice_service:s0
@@ -150,6 +153,10 @@
 vendor.xiaomi.hardware.mrm.IMiCertificate/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mrm.IMrmRemoteAuth/default  u:object_r:hal_mrm_service:s0
+vendor.xiaomi.hardware.misauth.IMiSharedAuth/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mikeybag.IMiKeyBagService/default       u:object_r:hal_mikeybag_service:s0
 vendor.xiaomi.hardware.mpayjoyca.IPayjoyService/default        u:object_r:hal_mpayjoyca_service:s0
+android.hardware.security.keymint.IKeyMintDevice/strongbox      u:object_r:hal_keymint_service:s0
+android.hardware.security.sharedsecret.ISharedSecret/strongbox  u:object_r:hal_sharedsecret_service:s0
+android.hardware.security.keymint.IRemotelyProvisionedComponent/strongbox u:object_r:hal_keymint_service:s0
 vendor.xiaomi.hardware.micharge.IMiCharge/default   u:object_r:hal_micharge_service:s0
 vendor.xiaomi.hardware.batteryantiaging.IBatteryAntiAging/default   u:object_r:hal_batteryantiaging_service:s0
@@ -164,12 +171,9 @@
 vendor.xiaomi.hardware.displayfeature_aidl.IDisplayFeature/default       u:object_r:vendor_hal_displayfeature_xiaomi_service:s0
 vendor.xiaomi.hardware.display.mihwcextension.IMiHwcExtension/default       u:object_r:vendor_hal_hwcextension_xiaomi_service:s0
+vendor.xiaomi.hardware.framecapturemanager.IFrameCaptureManager/default     u:object_r:vendor_hal_framecapturemanager_xiaomi_service:s0
 android.hardware.vibrator.IVibrator/vibratorfeature                          u:object_r:hal_vibrator_service:s0
-vendor.xiaomi.hardware.blackbox.IBlackboxImpl/default       u:object_r:hal_blackboximpl_service:s0
 sla_management                                       u:object_r:sla_service:s0
 vendor.xiaomi.cit.wifi.IWifiService/default  u:object_r:hal_cit_wifi_service:s0
-vendor.xiaomi.hardware.mtkblackbox.IMtkblackboxImpl/default       u:object_r:hal_mtkblackboximpl_service:s0
 vendor.novatek.hardware.visdisplaysrv.IVisdisplaysrv/default         u:object_r:hal_visdisplaysrv_service:s0
 vendor.xiaomi.hardware.videoservice.IVideoService/default   u:object_r:hal_videoservice_service:s0
-android.hardware.security.keymint.IKeyMintDevice/strongbox      u:object_r:hal_keymint_service:s0
-android.hardware.security.sharedsecret.ISharedSecret/strongbox  u:object_r:hal_sharedsecret_service:s0
-android.hardware.security.keymint.IRemotelyProvisionedComponent/strongbox u:object_r:hal_keymint_service:s0
+vendor.xiaomi.hardware.seaaudio.ISeaAudio/default                       u:object_r:hal_seaaudio_service:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_file_contexts
+++ b/vendor_ramdisk01_recovery:vendor_file_contexts
@@ -14,5 +14,4 @@
 /(vendor|system/vendor)/bin/bip_ap u:object_r:bip_ap_exec:s0
 /(vendor|system/vendor)/bin/md_rfs u:object_r:md_rfs_exec:s0
-/(vendor|system/vendor)/bin/hwinfo                        u:object_r:hwinfo_exec:s0
 /(vendor|system/vendor)/bin/miwild u:object_r:miwild_exec:s0
 /(vendor|system/vendor)/bin/minetd u:object_r:minetd_exec:s0
@@ -47,5 +46,4 @@
 /(vendor|system/vendor)/bin/wo_stroke                                                   u:object_r:wo_stroke_exec:s0
 /(vendor|system/vendor)/bin/netdagent u:object_r:netdagent_exec:s0
-/(vendor|system/vendor)/bin/mtkdump64                  u:object_r:mtkdump64_exec:s0
 /(vendor|system/vendor)/bin/hw/hostapd                                        u:object_r:hal_wifi_hostapd_default_exec:s0
 /(vendor|system/vendor)/bin/fuelgauged                                             u:object_r:fuelgauged_exec:s0
@@ -58,5 +56,4 @@
 /(vendor|system/vendor)/bin/pwrctl_cmd      u:object_r:pwrctl_cmd_exec:s0
 /(vendor|system/vendor)/bin/aee_aedv64       u:object_r:aee_aedv_exec:s0
-/(vendor|system/vendor)/bin/minidump64                  u:object_r:minidump64_exec:s0
 /(vendor|system/vendor)/bin/gsm0710muxd                                            u:object_r:gsm0710muxd_exec:s0
 /(vendor|system/vendor)/bin/agnss_proxy                                            u:object_r:agnss_proxy_exec:s0
@@ -84,4 +81,5 @@
 /(vendor|system/vendor)/bin/mtk_remotefsd      u:object_r:mtk_remotefsd_exec:s0
 /(vendor|system/vendor)/bin/aee_aedv64_v2    u:object_r:aee_aedv_exec:s0
+/(vendor|system/vendor)/bin/hypsys_vendor    u:object_r:hal_misys_vendor_default_exec:s0
 /(odm|vendor|system/vendor)/bin/mtd_mitee     u:object_r:hal_mtdservice_default_exec:s0
 /(vendor|system/vendor)/bin/charge_logger       u:object_r:charge_logger_exec:s0
@@ -114,5 +112,4 @@
 /(vendor|system/vendor)/app/mcRegistry(/.*)?                       u:object_r:mobicore_vendor_file:s0
 /(odm|vendor/odm|system/vendor)/bin/payjoyca     u:object_r:hal_mpayjoyca_default_exec:s0
-/(vendor|system/vendor)/bin/monitor_ee_crash           u:object_r:monitor_ee_crash_exec:s0
 /(vendor|system/vendor)/bin/hw/wpa_supplicant                                 u:object_r:hal_wifi_supplicant_default_exec:s0
 /(vendor|system/vendor)/bin/vndservicemanager                                 u:object_r:vndservicemanager_exec:s0
@@ -125,5 +122,4 @@
 /(vendor|odm|system/vendor)/etc/charger(/.*)?       u:object_r:batteryantiaging_cfg_file:s0
 /(vendor|system/vendor|odm)/bin/hw/mfp-daemon   u:object_r:hal_fingerprint_default_exec:s0
-/(vendor|system/vendor)/bin/general_service64           u:object_r:minidump64_exec:s0
 /(vendor|system/vendor)/bin/nvram_agent_binder                                     u:object_r:mtk_hal_nvramagent_exec:s0
 /(vendor|system/vendor)/bin/hw/camerahalserver                                              u:object_r:mtk_hal_camera_exec:s0
@@ -167,4 +163,5 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.boot-service.mtk u:object_r:hal_bootctl_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.dolby\.media\.c2@1\.0-service           u:object_r:mediacodec_exec:s0
+/(odm|vendor/odm)/bin/hw/vendor\.xiaomi\.hardware\.seaaudio-service           u:object_r:hal_seaaudio_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.light@2\.0-service          u:object_r:hal_light_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.power@1\.0-service          u:object_r:hal_power_default_exec:s0
@@ -183,6 +180,6 @@
 /(vendor|system/vendor)/bin/hw/vendor\.nxp\.hardware\.nfc@1\.1-service     u:object_r:hal_nfc_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.nxp\.hardware\.nfc@1\.2-service     u:object_r:hal_nfc_default_exec:s0
+/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver-service\.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|odm)/bin/hw/vendor\.novatek\.hardware\.visdisplaysrv-service u:object_r:hal_visdisplaysrv_default_exec:s0
-/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver-service\.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.evs(.*)?          u:object_r:hal_evs_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.cas@1\.[0-2]-service            u:object_r:hal_cas_default_exec:s0
@@ -226,9 +223,8 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.audio\.service\.mediatek                  u:object_r:mtk_hal_audio_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.pq@2\.2-service u:object_r:mtk_hal_pq_exec:s0
+/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver@1\.0-service.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.micharge-service     u:object_r:hal_micharge_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.xiaomi\.hardware\.mimd@1\.0-service      u:object_r:hal_mimd_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.blackbox.service     u:object_r:hal_blackboximpl_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.swap@1.0-service     u:object_r:hal_swap_default_exec:s0
-/(vendor|system/vendor)/bin/hw/android\.hardware\.weaver@1\.0-service.nxp          u:object_r:hal_weaver_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.input\.processor-service     u:object_r:hal_input_processor_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.power\.stats@1\.0-service   u:object_r:hal_power_stats_default_exec:s0
@@ -244,8 +240,4 @@
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.mmagent-service u:object_r:mtk_hal_mmagent_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.thp@1\.0-service u:object_r:mtk_hal_thp_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@1.0-service     u:object_r:hal_misys_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@2.0-service     u:object_r:hal_misys_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@3.0-service     u:object_r:hal_misys_default_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys@4.0-service     u:object_r:hal_misys_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.cas@1\.[0-2]-service-lazy       u:object_r:hal_cas_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.cas-service\.example-lazy       u:object_r:hal_cas_default_exec:s0
@@ -284,5 +276,4 @@
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.thh@2\.0-service u:object_r:teei_hal_thh_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.tui@2\.0-service u:object_r:teei_hal_tui_exec:s0
-/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.mtkblackbox.service    u:object_r:hal_mtkblackboximpl_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.audio\.service-aidl\.example     u:object_r:hal_audio_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.automotive\.can@1\.0-service  u:object_r:hal_can_socketcan_exec:s0
@@ -303,8 +294,7 @@
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.capi@2\.0-service            u:object_r:teei_hal_capi_exec:s0
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_property_contexts
+++ b/vendor_ramdisk01_recovery:vendor_property_contexts
@@ -909,4 +909,8 @@
 # mm video
 persist.vendor.video.vpp.json.broken          u:object_r:vendor_video_mi_prop:s0
+
+# MIUI ADD: Kernel_32bitTranslate
+ro.vendor.mi_fake_32bit_support                   u:object_r:vendor_mi_32bit_prop:s0
+
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -925,4 +929,14 @@
 vendor.wallpaper.color.start          u:object_r:vendor_color_prop:s0
 vendor.wallpaper.color.flag                u:object_r:vendor_color_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/misys/hypsys/hypsys_vendor/common/default/sepolicy/common/modules_policy/property_contexts"
+# BSPLogProcessor
+vendor.minidump.is.valid     u:object_r:vendor_minidump64_prop:s0
+vendor.minidump.crash_reason u:object_r:vendor_minidump64_prop:s0
+vendor.blackbox.boot_index   u:object_r:vendor_minidump64_prop:s0
+vendor.ramdump.devpath       u:object_r:vendor_minidump64_prop:s0
+persist.vendor.hypsys_vendor.s3start_count  u:object_r:vendor_minidump64_prop:s0
+persist.vendor.stability.enable_dfd  u:object_r:vendor_persist_stability_enable_dfd:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -963,7 +977,11 @@
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/miface/impl/res/sepolicy/common/property_contexts"
 
-vendor.miface.*         u:object_r:vendor_miface_prop:s0
-ro.vendor.miface.*      u:object_r:vendor_miface_prop:s0
-persist.vendor.miface.* u:object_r:vendor_miface_prop:s0
+vendor.miface.                  u:object_r:vendor_miface_prop:s0
+ro.vendor.miface.               u:object_r:vendor_miface_prop:s0
+persist.vendor.miface.          u:object_r:vendor_miface_prop:s0
+
+vendor.debug.miface.            u:object_r:vendor_miface_debug_prop:s0
+ro.vendor.debug.miface.         u:object_r:vendor_miface_debug_prop:s0
+persist.vendor.debug.miface.    u:object_r:vendor_miface_debug_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -977,4 +995,10 @@
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/mpayjoyca/aidl/default/sepolicy/property_contexts"
 persist.vendor.sys.pay.payjoy              u:object_r:vendor_payment_security_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/nxp/opensource/keymaster/SNxxx/sepolicy/property_contexts"
+# NFC properties
+vendor.nfc.min_firmware     u:object_r:vendor_nfc_prop:s0
+vendor.strongbox.triggerhmac   u:object_r:vendor_strongbox_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1225,4 +1249,6 @@
 vendor.display.enable_fb_scaling         u:object_r:vendor_displayfeature_prop:s0
 
+ro.vendor.display.enable_unlock_insert_black_frame     u:object_r:vendor_displayfeature_prop:s0
+
 ro.vendor.display.nature_mode.enable   u:object_r:vendor_displayfeature_prop:s0
 
@@ -1403,4 +1429,12 @@
 # property for frc support
 ro.vendor.gpp.frc.support        u:object_r:vendor_displayfeature_prop:s0
+
+# property for game sr
+ro.vendor.xiaomi.sr.support        u:object_r:vendor_displayfeature_prop:s0
+
+# property for adaptivehdr2
+ro.vendor.display.adaptive_hdr2.enable    u:object_r:vendor_displayfeature_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/mpbe/sepolicy/common/property_contexts"
 # mtk mpbe property
@@ -1430,14 +1464,4 @@
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
-#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/minidump/sepolicy/property_contexts"
-vendor.minidump.is.valid     u:object_r:vendor_minidump64_prop:s0
-vendor.minidump.crash_reason u:object_r:vendor_minidump64_prop:s0
-vendor.blackbox.boot_index   u:object_r:vendor_minidump64_prop:s0
-#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_service_contexts
+++ b/vendor_ramdisk01_recovery:vendor_service_contexts
@@ -122,5 +122,5 @@
 vendor.mediatek.hardware.apmonitor.IApmService/default u:object_r:mtk_hal_apm_service:s0
 vendor.mediatek.hardware.dplanner2.IDPlanner/default               u:object_r:mtk_hal_dplanner_service:s0
-payjoy_access_service                                   u:object_r:payjoy_access_service:s0
+payjoy_access_service  u:object_r:payjoy_access_service:s0
 vendor.mediatek.hardware.aee.IAee/AEE u:object_r:mtk_hal_aee_service:s0
 vendor.mediatek.hardware.log.ILog/default                 u:object_r:mtk_hal_log_service:s0
@@ -136,5 +136,8 @@
 vendor.tms.tmsese_aidl.ITmsEse/default      u:object_r:tmsese_aidl_service:s0
 vendor.xiaomi.hardware.aidlbgservice.IBGService/default           u:object_r:hal_aidlbgservice_service:s0
-vendor.xiaomi.hardware.misys.common.IMiSysImpl/default       u:object_r:hal_misysimpl_service:s0
+vendor.xiaomi.hardware.misys.common.IMiSysImpl/default       u:object_r:hal_misys_vendor_service:s0
+vendor.xiaomi.hardware.blackbox.IBlackboxImpl/default            u:object_r:hal_misys_vendor_service:s0
+vendor.xiaomi.hardware.misys.common.IHypSysIntl/default      u:object_r:hal_misys_vendor_service:s0
+vendor.xiaomi.hardware.mtkblackbox.IMtkblackboxImpl/default            u:object_r:hal_misys_vendor_service:s0
 vendor.xiaomi.hardware.misys.core.IMiSysCore/default       u:object_r:hal_misyscore_service:s0
 vendor.xiaomi.hardware.aidl.mtdservice.IMTService/default        u:object_r:hal_mtdservice_service:s0
@@ -146,6 +149,10 @@
 vendor.xiaomi.hardware.mrm.IMiCertificate/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mrm.IMrmRemoteAuth/default  u:object_r:hal_mrm_service:s0
+vendor.xiaomi.hardware.misauth.IMiSharedAuth/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mikeybag.IMiKeyBagService/default       u:object_r:hal_mikeybag_service:s0
 vendor.xiaomi.hardware.mpayjoyca.IPayjoyService/default        u:object_r:hal_mpayjoyca_service:s0
+android.hardware.security.keymint.IKeyMintDevice/strongbox      u:object_r:hal_keymint_service:s0
+android.hardware.security.sharedsecret.ISharedSecret/strongbox  u:object_r:hal_sharedsecret_service:s0
+android.hardware.security.keymint.IRemotelyProvisionedComponent/strongbox u:object_r:hal_keymint_service:s0
 vendor.xiaomi.hardware.micharge.IMiCharge/default   u:object_r:hal_micharge_service:s0
 vendor.xiaomi.hardware.batteryantiaging.IBatteryAntiAging/default   u:object_r:hal_batteryantiaging_service:s0
@@ -160,12 +167,9 @@
 vendor.xiaomi.hardware.displayfeature_aidl.IDisplayFeature/default       u:object_r:vendor_hal_displayfeature_xiaomi_service:s0
 vendor.xiaomi.hardware.display.mihwcextension.IMiHwcExtension/default       u:object_r:vendor_hal_hwcextension_xiaomi_service:s0
+vendor.xiaomi.hardware.framecapturemanager.IFrameCaptureManager/default     u:object_r:vendor_hal_framecapturemanager_xiaomi_service:s0
 android.hardware.vibrator.IVibrator/vibratorfeature                          u:object_r:hal_vibrator_service:s0
-vendor.xiaomi.hardware.blackbox.IBlackboxImpl/default       u:object_r:hal_blackboximpl_service:s0
 sla_management                                       u:object_r:sla_service:s0
 vendor.xiaomi.cit.wifi.IWifiService/default  u:object_r:hal_cit_wifi_service:s0
-vendor.xiaomi.hardware.mtkblackbox.IMtkblackboxImpl/default       u:object_r:hal_mtkblackboximpl_service:s0
 vendor.novatek.hardware.visdisplaysrv.IVisdisplaysrv/default         u:object_r:hal_visdisplaysrv_service:s0
 vendor.xiaomi.hardware.videoservice.IVideoService/default   u:object_r:hal_videoservice_service:s0
-android.hardware.security.keymint.IKeyMintDevice/strongbox      u:object_r:hal_keymint_service:s0
-android.hardware.security.sharedsecret.ISharedSecret/strongbox  u:object_r:hal_sharedsecret_service:s0
-android.hardware.security.keymint.IRemotelyProvisionedComponent/strongbox u:object_r:hal_keymint_service:s0
+vendor.xiaomi.hardware.seaaudio.ISeaAudio/default                       u:object_r:hal_seaaudio_service:s0
```

</details>

- **`dtbo_0`**: unchanged
- **`vendor_boot_dtb_0`**: changed (390.8 KiB -> 390.8 KiB; +0 / -0 nodes, 3 property deltas; subsystems: battery, cpu_pmu)

<details>
<summary>DTS unified diff for vendor_boot_dtb_0</summary>

```diff
--- a/vendor_boot_dtb_0.dts
+++ b/vendor_boot_dtb_0.dts
@@ -2823,5 +2823,5 @@
 				boot-mode = <0x22>;
 				chg-name = "primary_chg";
-				chg-tmr = <0x0a>;
+				chg-tmr = <0x0f>;
 				chg-tmr-en;
 				compatible = "mediatek,mt6375-chg";
@@ -4632,5 +4632,5 @@
 
 	pmu-a715 {
-		compatible = "arm,armv8-pmuv3";
+		compatible = "arm,cortex-a710-pmu";
 		interrupt-parent = <0x01>;
 		interrupts = <0x01 0x07 0x04 0x31>;
@@ -13304,5 +13304,5 @@
 			throughput-normal-max = "%1|";
 			throughput-op-rate-thresh = <0x78>;
-			throughput-table = <0x34363248 0x03 0x572 0x572 0xee6b280 0x34 0x34363248 0x04 0x3e4 0x3e4 0xee6b280 0x4d 0x34363248 0x05 0x37b 0x37b 0xee6b280 0x56 0x34363248 0x0c 0x1dd 0x1dd 0xee6b280 0xa1 0x34363248 0x10 0x19e 0x19e 0x1b4c8680 0x99 0x34363248 0x11 0x1d8 0x1d8 0x25317c00 0x12c 0x34363248 0x12 0x118f 0x118f 0xee6b280 0x34 0x34363248 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x34363248 0x14 0x749 0x749 0xee6b280 0x56 0x43564548 0x01 0x572 0x118f 0xee6b280 0x64 0x43564548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x43564548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x43564548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x43564548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x43564548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x43564548 0x0c 0x118f 0x118f 0xee6b280 0x34 0x43564548 0x0d 0x7ce 0x7ce 0xee6b280 0x4d 0x43564548 0x0e 0x749 0x749 0xee6b280 0x56 0x35363248 0x01 0x572 0x118f 0xee6b280 0x64 0x35363248 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x35363248 0x04 0x37b 0x3e4 0xee6b280 0x89 0x35363248 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x35363248 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x35363248 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x35363248 0x0c 0x118f 0x118f 0xee6b280 0x34 0x35363248 0x0d 0x7ce 0x7ce 0xee6b280 0x4d 0x35363248 0x0e 0x749 0x749 0xee6b280 0x56 0x46494548 0x01 0x572 0x118f 0xee6b280 0x64 0x46494548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x46494548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x46494548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x46494548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x46494548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x46494548 0x0c 0x118f 0x118f 0xee6b280 0x34 0x46494548 0x0d 0x7ce 0x7ce 0xee6b280 0x4d 0x46494548 0x0e 0x749 0x749 0xee6b280 0x56>;
+			throughput-table = <0x34363248 0x03 0x572 0x572 0xee6b280 0x34 0x34363248 0x04 0x3e4 0x3e4 0xee6b280 0x4d 0x34363248 0x05 0x37b 0x37b 0xee6b280 0x56 0x34363248 0x0c 0x1dd 0x1dd 0xee6b280 0xa1 0x34363248 0x10 0x19e 0x19e 0x1b4c8680 0x99 0x34363248 0x11 0x1d8 0x1d8 0x25317c00 0x12c 0x34363248 0x12 0x118f 0x118f 0xee6b280 0x34 0x34363248 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x34363248 0x14 0x749 0x749 0xee6b280 0x56 0x43564548 0x01 0x572 0x118f 0xee6b280 0x64 0x43564548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x43564548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x43564548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x43564548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x43564548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x43564548 0x12 0x118f 0x118f 0xee6b280 0x34 0x43564548 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x43564548 0x14 0x749 0x749 0xee6b280 0x56 0x35363248 0x01 0x572 0x118f 0xee6b280 0x64 0x35363248 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x35363248 0x04 0x37b 0x3e4 0xee6b280 0x89 0x35363248 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x35363248 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x35363248 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x35363248 0x12 0x118f 0x118f 0xee6b280 0x34 0x35363248 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x35363248 0x14 0x749 0x749 0xee6b280 0x56 0x46494548 0x01 0x572 0x118f 0xee6b280 0x64 0x46494548 0x02 0x3e4 0x7ce 0xee6b280 0x64 0x46494548 0x04 0x37b 0x3e4 0xee6b280 0x89 0x46494548 0x09 0x1dd 0x37b 0xee6b280 0xd3 0x46494548 0x0a 0x19e 0x20d 0x1b4c8680 0xbc 0x46494548 0x0b 0x1d8 0x184 0x1b4c8680 0x13a 0x46494548 0x12 0x118f 0x118f 0xee6b280 0x34 0x46494548 0x13 0x7ce 0x7ce 0xee6b280 0x4d 0x46494548 0x14 0x749 0x749 0xee6b280 0x56>;
 			venc-mmdvfs-in-adaptive = <0x01>;
 			venc-mmdvfs-in-vcp = <0x00>;
```

</details>

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (39 total: 39 modified, 0 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `660f092f1c0e` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `38779b013637` | - |
| `images/audio_dsp.img` | changed | 7.38 MiB | 7.37 MiB | -5.0 KiB | `d6ae7119eea4` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `86e2952a1848` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `01a62f775c23` | - |
| `images/connsys_bt.img` | changed | 736.5 KiB | 736.5 KiB | 0 B | `910e9db6d46a` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `d6a94b8c025c` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `d71284e53a6b` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `761ec0eea8fd` | - |
| `images/crclist.txt` | changed | 580 B | 580 B | 0 B | `e97328a13197` | - |
| `images/download_agent/flash.xml` | changed | 491 B | 491 B | 0 B | `6a933afdf09d` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `d2fa09cba675` | - |
| `images/dtbo.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `0c92124bdbb7` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `4ebdcc7cb516` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | 0 B | `cc97303db6d0` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `d3295190ec3c` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `ad42a95f3dc2` | - |
| `images/lk.img` | changed | 3.51 MiB | 3.51 MiB | 0 B | `bcd1f4219e0b` | `54beb40f6_202512180851` -> `84c6ff760_202602011311` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `27bb7e98b000` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 31.98 MiB | -16.0 KiB | `55248f037569` | - |
| `images/mcupm.img` | changed | 724.6 KiB | 724.6 KiB | 0 B | `7828fbfa3f5d` | - |
| `images/modem.img` | changed | 87.29 MiB | 87.30 MiB | +7.1 KiB | `4af6c391f93e` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P72_2025` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P35_2026` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `b79bb9c88967` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `23fce1665167` | - |
| `images/preloader_degas.bin` | changed | 732.1 KiB | 732.9 KiB | +840 B | `fcd8fe36cd74` | `20251218-085128` -> `20260201-131146` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | +2 B | `0c0d6ab56d73` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.19 MiB | +48.0 KiB | `00a130fe5ead` | - |
| `images/sparsecrclist.txt` | changed | 856 B | 891 B | +35 B | `9a1ccf2e81fa` | - |
| `images/spmfw.img` | changed | 21.0 KiB | 21.0 KiB | 0 B | `b95a71c59ecf` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `4b066149604d` | - |
| `images/super.img` | changed | 7.57 GiB | 7.99 GiB | +435.77 MiB | `04c94f79bde1` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | +4.0 KiB | `a6dd30201bba` | - |
| `images/userdata.img` | changed | 1.72 GiB | 1.72 GiB | 0 B | `bea94adff2b7` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 12.0 KiB | +4.0 KiB | `3343a759d424` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `153c17af40a1` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `ba5310c39c66` | - |
| `images/vcp.img` | changed | 1.84 MiB | 1.84 MiB | 0 B | `701594dfad28` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `b59ef95c713f` | - |
| `misc.txt` | changed | 158 B | 154 B | -4 B | `29393b492166` | - |

</details>

<details>
<summary>Flashing script & scatter changes (2 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0xd050868
-init_boot_a 0x408e079c
-mcupm_a 0x230c1197
-mcf_ota_a 0x43b776cc
-gz_a 0x971fd8e4
-spmfw_a 0x8d78a8a4
-mvpu_algo_a 0xde19f096
-pi_img_a 0xdcdecd5d
-connsys_bt_a 0x60113917
-connsys_gnss_a 0xf7e56c89
-vbmeta_vendor_a 0x75380d63
-connsys_wifi_a 0x59d35924
-preloader2 0x14eb81e2
-dtbo_a 0x366acc51
-gpueb_a 0x534d5d2e
-vbmeta_a 0x3f750f9c
-scp_a 0xcd44656a
-boot_a 0x6cd12044
-preloader1 0x14eb81e2
-lk_a 0x2de8f1c1
-ccu_a 0x60e3b6e3
-vcp_a 0x44018305
-apusys_a 0x59bf89ec
-dpm_a 0x91304802
-sspm_a 0x62b5c1fe
-tee_a 0xdb93f75b
-vbmeta_system_a 0x20ee8a7b
-logo_a 0xce31b389
+vendor_boot_a 0x7d7de184
+init_boot_a 0x9c726293
+mcupm_a 0x47b2890a
+mcf_ota_a 0x827ab8f7
+gz_a 0x3e95fb52
+spmfw_a 0x8eda9f2a
+mvpu_algo_a 0xc3ed8750
+pi_img_a 0x6ee6b6d2
+connsys_bt_a 0x8a90d874
+connsys_gnss_a 0xf7e53a51
+vbmeta_vendor_a 0x60f0013d
+connsys_wifi_a 0xcc2c87df
+preloader2 0x2e4c1390
+dtbo_a 0x711da5d2
+gpueb_a 0x3ca467a3
+vbmeta_a 0x3ee1fc41
+scp_a 0xd10b6354
+boot_a 0x7a5444bb
+preloader1 0x2e4c1390
+lk_a 0xc9e1eb6c
+ccu_a 0xccedb73e
+vcp_a 0xfeb43853
+apusys_a 0x7b34da63
+dpm_a 0xeaf08d51
+sspm_a 0x4a1fcfbd
+tee_a 0x4505595e
+vbmeta_system_a 0xe32e691
+logo_a 0x8b99fc00
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 61 0x30f583f6 0xac3cd4cf 0xde8617e9 0x70634122 0x75694c40 0x666daf9a 0x356114a5 0xb423f413 0x2dc86c15 0x410e9265 0x5ef38467 0x3299599d 0xc2e020ae 0x5c60417f 0x5af08c50 0x99c8dad4 0xfdca9a14 0x8fd210e2 0xd1ccaaf6 0xb3857ea6 0xb2657a4d 0xea1c57d0 0xd07ca643 0xd10701de 0xb56fd363 0x66e52d8b 0xc504bcf1 0xad8f6934 0x91f985c1 0x50656bcc 0x4da2f9aa 0x1b8e3a32 0xd0270f38 0x4152ef09 0x432ad41c 0x9f58fbc3 0xeb74f488 0x29b37e06 0xc32d9891 0x3004cca6 0xdcf0a5f2 0xc51361 0xa4beb9aa 0xda43aac5 0x165d25c4 0x86317e3d 0x8a626157 0xa017c67a 0x46a8324f 0xd5693194 0x67ba80f7 0x79e66377 0x9dfbf74 0x450ba4f 0x67dcc0f1 0x2887503 0xd0894536 0x62387afa 0x72f94db3 0x9f274c61 0xd696e24d
-userdata 14 0xc1759291 0x5a2749f5 0x72e639af 0x364cea67 0x8baa5e4d 0x6bb25564 0x87185845 0xec4f7e8c 0xab53173f 0xa13628c0 0x125ad558 0x8cd11de7 0x8c22d988 0xe4da8a33
+super 64 0xfc6d6a79 0x929b20d8 0x3b24c70a 0x30eac839 0xefa94e06 0xa981c9e6 0xe6be72c 0xec08556a 0x7601c1ba 0xa4d485e5 0xe7b1f0e9 0xa9a78539 0x6a001bfd 0xfee93a1b 0xf82aadb8 0x6dd26028 0x4f106c66 0xd9a5a577 0x4ca3f75a 0x8fffa716 0xad27480b 0xf6aa6e62 0xa4baa723 0xf8240e8f 0x18002139 0x15908179 0x8dc041fb 0x3ab55210 0x99b2ed79 0x33dadcc9 0xcdf83a6d 0x7c2b2ac5 0x8ece4871 0xa9ee1a54 0x3e52f395 0x48c20bfb 0xeef2a073 0xc0161b6d 0x614090c7 0x7de7d59f 0xef06ac77 0x9c482401 0x6b8983f0 0x6ffb47f7 0xab3f079c 0x6768a8bd 0x4bd4a339 0x8cf99820 0x6fe47d9a 0x49c8d2aa 0x714d9d01 0xe6aeb1c3 0x81fb6a37 0x45d5c427 0x75350c86 0x4f6298d7 0xa89af4f8 0xd62c5bb4 0x58e588c 0x5dcd4f03 0xb5063e5f 0x97b4d40d 0x9adb8a89 0x17327868
+userdata 14 0x924cddfe 0x5a2749f5 0x24af20dc 0x364cea67 0x373dffba 0xf73963b6 0x4b2d9d4 0xec4f7e8c 0xe9be6424 0x84ea3f1d 0x2729734c 0x9c1abe05 0x215056ee 0x1e5552e6
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 687.61 MiB | 683.57 MiB | -4.04 MiB | 122 -> 190 |
| `odm` | `main_a` | resized | 887.49 MiB | 895.46 MiB | +7.97 MiB | 1175 -> 1181 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 2.99 GiB | 3.17 GiB | +190.59 MiB | 1671 -> 1838 |
| `system` | `main_a` | resized | 783.14 MiB | 832.29 MiB | +49.15 MiB | 4012 -> 4137 |
| `system_dlkm` | `main_a` | resized | 7.11 MiB | 7.12 MiB | +12.0 KiB | 71 -> 71 |
| `system_ext` | `main_a` | resized | 697.09 MiB | 880.84 MiB | +183.74 MiB | 2408 -> 2698 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.60 GiB | +9.70 MiB | 6041 -> 6055 |
| `vendor_dlkm` | `main_a` | resized | 17.16 MiB | 17.20 MiB | +44.0 KiB | 250 -> 253 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.build.version.smr_baseversion` | removed | `OS2.0.206.0.VNERUXM` | - |
| `mi_ext` | `ro.mi.os.custfeatureresolve` | added | - | `true` |
| `mi_ext` | `ro.mi.os.flavor` | removed | `phone` | - |
| `mi_ext` | `ro.mi.os.version.code` | changed | `2` | `3` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `mi_ext` | `ro.mi.os.version.name` | changed | `OS2.0` | `OS3.0` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `13` | `14` |
| `odm` | `debug.sf.default_idle_timer_ms` | added | - | `1100` |
| `odm` | `persist.sys.dng.addjpeg.enable` | added | - | `0` |
| `odm` | `persist.sys.smartpower.display_camera_for_mid_to_low_end_devices_enable` | added | - | `true` |
| `odm` | `persist.vendor.sensor.onetrack` | added | - | `true` |
| `odm` | `ro.miui.minet.ftun` | added | - | `100` |
| `odm` | `ro.product.camera.livephoto.support` | added | - | `3` |
| `odm` | `ro.vendor.audio.seaaudio.model` | added | - | `true` |
| `odm` | `ro.vendor.seaaudio.model` | added | - | `/odm/etc/TcnRecordmodel_6897_w8a16pcq_np7_0_4_nhwc.minn` |
| `product` | `bluetooth.profile.map.server.enabled` | added | - | `true` |
| `product` | `persist.miui.launcher.wmark` | added | - | `10` |
| `product` | `persist.miui.miperf.enable` | changed | `true` | `false` |
| `product` | `persist.miui.slide.wmark` | added | - | `60` |
| `product` | `persist.sys.computility.cpulevel` | added | - | `4` |
| `product` | `persist.sys.computility.gpulevel` | added | - | `4` |
| `product` | `persist.sys.computility.version` | added | - | `2025` |
| `product` | `persist.sys.dynamicbuffer.max_adjust_num` | added | - | `1` |
| `product` | `persist.sys.first.frame.accelerates` | added | - | `true` |
| `product` | `persist.sys.keyguard_state_ready` | removed | `true` | - |
| `product` | `persist.sys.launch_response_optimization.enable` | added | - | `true` |
| `product` | `persist.sys.mdlog_dumpback` | removed | `2` | - |
| `product` | `persist.sys.mi.prerender` | added | - | `true` |
| `product` | `persist.sys.miui.unfairMemory.enable` | added | - | `true` |
| `product` | `persist.sys.mmms.throttled.thread` | changed | `8448` | `6400` |
| `product` | `persist.sys.offlinelog.bootlog` | added | - | `true` |
| `product` | `persist.sys.perf_turbo_type` | added | - | `19` |
| `product` | `persist.sys.spc.process.tracker.enable` | added | - | `true` |
| `product` | `persist.sys.stability.PrereadEnable` | added | - | `false` |
| `product` | `persist.sys.turbosched.home_boost` | added | - | `true` |
| `product` | `persist.vendor.adapt.sampler` | removed | `true` | - |
| `product` | `persist.vendor.bt.a2dp.samplerate` | removed | `true` | - |
| `product` | `persist.vendor.mdlog.max_dump_file_count` | removed | `10,*.muxz,*.bin` | - |
| `product` | `persist.vendor.mdlog.need_dump` | removed | `1` | - |
| `product` | `ro.appsearch.feature.enable_isolated_storage` | added | - | `""` |
| `product` | `ro.com.google.gmsversion` | changed | `15_202503` | `16_202510_FRC` |
| `product` | `ro.config.notification_sound` | added | - | `unknown` |
| `product` | `ro.config.ringtone` | added | - | `unknown` |
| `product` | `ro.crypto.metadata_init_delete_all_keys.enabled` | added | - | `false` |
| `product` | `ro.product.ab_ota_partitions` | changed | `boot,product,system,system_ext,vendor` | `init_boot,product,system,system_ext,vendor` |
| `product` | `ro.product.build.version.release` | changed | `15` | `16` |
| `product` | `ro.product.build.version.release_or_codename` | changed | `15` | `16` |
| `product` | `ro.product.build.version.sdk` | changed | `35` | `36` |
| `product` | `ro.product.build.version.sdk_full` | added | - | `36.0` |
| `product` | `ro.product.page_size` | added | - | `4096` |
| `product` | `ro.product.product.cert` | removed | `""` | - |
| `product` | `ro.product.product.manufacturer` | changed | `Xiaomi` | `unknown` |
| `product` | `ro.product.product.marketname` | removed | `""` | - |
| `product` | `ro.product.product.name` | changed | `degas` | `miproduct_degas` |
| `product` | `ro.vendor.audio.active.detection` | added | - | `2` |
| `product` | `vendor.boostfwk.frameprefetcher` | added | - | `0` |
| `system` | `bluetooth.device_id.vendor_id` | added | - | `0x038F` |
| `system` | `dalvik.vm.madvise.artfile.size` | removed | `4294967295` | - |
| `system` | `dalvik.vm.ps-min-first-save-ms` | changed | `8000` | `150000` |
| `system` | `debug.sf.enable_transaction_tracing` | removed | `false` | - |
| `system` | `persist.mtk_telecom_max_ringingcall_number` | added | - | `1` |
| `system` | `persist.sys.mdlog_dumpback` | added | - | `2` |
| `system` | `persist.vendor.mdlog.max_dump_file_count` | added | - | `10,*.muxz,*.bin` |
| `system` | `persist.vendor.mdlog.need_dump` | added | - | `1` |
| `system` | `persist.vendor.pms_removable` | added | - | `1` |
| `system` | `ro.audio.flinger_standbytime_ms` | changed | `1000` | `2000` |
| `system` | `ro.build.backported_fixes.alias_bitset.long_list` | changed | `2` | `18` |
| `system` | `ro.build.version.known_codenames` | changed | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake,VanillaIceCream` | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake,VanillaIceCream,Baklava` |
| `system` | `ro.build.version.release` | changed | `15` | `16` |
| `system` | `ro.build.version.release_or_codename` | changed | `15` | `16` |
| `system` | `ro.build.version.release_or_preview_display` | changed | `15` | `16` |
| `system` | `ro.build.version.sdk` | changed | `35` | `36` |
| `system` | `ro.build.version.sdk_full` | added | - | `36.0` |
| `system` | `ro.build.version.security_patch` | changed | `2025-12-01` | `2026-02-01` |
| `system` | `ro.build.version.trunk` | changed | `15` | `16` |
| `system` | `ro.cp_system_other_odex` | added | - | `1` |
| `system` | `ro.llndk.api_level` | added | - | `202504` |
| `system` | `ro.logd.auditd.events` | removed | `false` | - |
| `system` | `ro.logd.auditd.main` | removed | `false` | - |
| `system` | `ro.mediatek.version.branch` | changed | `alps-mp-v0.mssi1.tc8sp2` | `alps-mp-b0.mssi1.tc8sp2` |
| `system` | `ro.mediatek.version.release` | changed | `alps-mp-v0.mp1.tc8sp2-V1` | `alps-mp-b0.mp1.tc8sp2-V1` |
| `system` | `ro.miui.allow_app_playbackcapture` | added | - | `true` |
| `system` | `ro.miui.support_audiorecord_compress` | added | - | `true` |
| `system` | `ro.miui.support_submix_multichannel` | added | - | `true` |
| `system` | `ro.system.build.version.release` | changed | `15` | `16` |
| `system` | `ro.system.build.version.release_or_codename` | changed | `15` | `16` |
| `system` | `ro.system.build.version.sdk` | changed | `35` | `36` |
| `system` | `ro.system.build.version.sdk_full` | added | - | `36.0` |
| `system` | `ro.system.product.cpu.abilist` | changed | `arm64-v8a,armeabi-v7a,armeabi` | `arm64-v8a` |
| `system` | `ro.system.product.cpu.abilist32` | changed | `armeabi-v7a,armeabi` | `""` |
| `system_ext` | `persist.settings.on_animation_consume.enabled` | added | - | `true` |
| `system_ext` | `persist.sys.oom_crash_on_watchdog` | removed | `true` | - |
| `system_ext` | `persist.sys.stability.dmabuf_highest_line` | added | - | `3145728` |
| `system_ext` | `persist.sys.stability.enable_fd_leak_abort` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_pss_leak_abort` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_res_leak_abort` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_thread_leak_abort` | added | - | `true` |
| `system_ext` | `persist.sys.stability.get_tpa_hprof` | added | - | `false` |
| `system_ext` | `persist.sys.stability.nativehangII.resume` | added | - | `true` |
| `system_ext` | `persist.sys.stability.pss_highest_line` | added | - | `6291456` |
| `system_ext` | `persist.sys.support_view_mishadow` | added | - | `true` |
| `system_ext` | `persist.sys.support_window_mishadow` | added | - | `true` |
| `system_ext` | `persist.sys.whole_machine_d_status_enable` | changed | `true` | `false` |
| `system_ext` | `ro.mi.os.soc.vendor` | added | - | `mtk` |
| `system_ext` | `ro.multiwin.fulldecor_support` | added | - | `true` |
| `system_ext` | `ro.product.system_ext.cert` | removed | `""` | - |
| `system_ext` | `ro.product.system_ext.manufacturer` | changed | `Xiaomi` | `unknown` |
| `system_ext` | `ro.product.system_ext.marketname` | removed | `""` | - |
| `system_ext` | `ro.system_ext.build.version.release` | changed | `15` | `16` |
| `system_ext` | `ro.system_ext.build.version.release_or_codename` | changed | `15` | `16` |
| `system_ext` | `ro.system_ext.build.version.sdk` | changed | `35` | `36` |
| `system_ext` | `ro.system_ext.build.version.sdk_full` | added | - | `36.0` |
| `vendor` | `AUDIO_CAMERA_GAIN` | removed | `true` | - |
| `vendor` | `AUDIO_FEATURE_REVERSE_MIC_DIRECTION_SUPPORT` | removed | `true` | - |
| `vendor` | `AUDIO_FEATURE_SEPARATE_RCV_SPK_CALL_TX` | removed | `true` | - |
| `vendor` | `ro.camera.disableHeicUltraHDR` | added | - | `1` |
| `vendor` | `ro.config.media_vol_steps` | removed | `30` | - |
| `vendor` | `ro.vendor.audio.camera.ble.record.disable` | added | - | `true` |
| `vendor` | `ro.vendor.audio.camera_gain` | added | - | `true` |
| `vendor` | `ro.vendor.audio.dolby.dax.version` | added | - | `DAX3_3.8.5.20_r1` |
| `vendor` | `ro.vendor.audio.media_vol_stepless` | added | - | `30` |
| `vendor` | `ro.vendor.audio.reverse_mic` | added | - | `true` |
| `vendor` | `ro.vendor.audio.separate_rcv_spk_call_tx` | added | - | `true` |
| `vendor` | `ro.vendor.build.dont_use_vabc` | added | - | `true` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2025-12-01` | `2026-02-01` |
| `vendor` | `ro.vendor.mtk_external_sim_support` | added | - | `1` |
| `vendor` | `vendor.audio.spatializer_enable_stereo` | added | - | `true` |
| `system_ext` (`etc/mtklog-config.prop`) | `com.mediatek.log.modem.maxsize` | changed | `2000` | `8000` |

- Regional `cust`/`opcust` `*.prop` profiles folded: `system_ext` (226 added, 226 removed, 4972 keys)

<details>
<summary>Build-metadata property updates (44 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Thu Dec 18 08:46:14 UTC 2025` | `Sun Feb  1 13:06:52 UTC 2026` |
| `odm` | `ro.odm.build.date.utc` | `1766047574` | `1769951212` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Thu Dec 18 08:46:14 UTC 2025` | `Sun Feb  1 13:06:52 UTC 2026` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1766047574` | `1769951212` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `product` | `ro.product.build.date` | `Thu Dec 18 16:48:32 CST 2025` | `Sun Feb  1 21:10:34 CST 2026` |
| `product` | `ro.product.build.date.utc` | `1766047712` | `1769951434` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/degas/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys` |
| `product` | `ro.product.build.id` | `AP3A.240905.015.A2` | `BP2A.250605.031.A3` |
| `product` | `ro.product.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `system` | `ro.build.date` | `Thu Dec 18 16:48:14 CST 2025` | `Sun Feb  1 21:10:09 CST 2026` |
| `system` | `ro.build.date.utc` | `1766047694` | `1769951409` |
| `system` | `ro.build.description` | `missi-user 15 AP3A.240905.015.A2 OS2.0.207.0.VNERUXM release-keys` | `missi-user 16 BP2A.250605.031.A3 OS3.0.2.0.WNERUXM release-keys` |
| `system` | `ro.build.display.id` | `AP3A.240905.015.A2` | `BP2A.250605.031.A3` |
| `system` | `ro.build.host` | `pangu-build-component-system-394696-bjjjf-vxl0j-vmkj3` | `pangu-build-component-system-960560-qdp6j-s6zcc-10m38` |
| `system` | `ro.build.id` | `AP3A.240905.015.A2` | `BP2A.250605.031.A3` |
| `system` | `ro.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `system` | `ro.system.build.date` | `Thu Dec 18 16:48:14 CST 2025` | `Sun Feb  1 21:10:09 CST 2026` |
| `system` | `ro.system.build.date.utc` | `1766047694` | `1769951409` |
| `system` | `ro.system.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys` |
| `system` | `ro.system.build.id` | `AP3A.240905.015.A2` | `BP2A.250605.031.A3` |
| `system` | `ro.system.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Thu Dec 18 08:46:14 UTC 2025` | `Sun Feb  1 13:06:52 UTC 2026` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1766047574` | `1769951212` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Thu Dec 18 16:48:14 CST 2025` | `Sun Feb  1 21:10:09 CST 2026` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1766047694` | `1769951409` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/missi/missi:16/BP2A.250605.031.A3/OS3.0.2.0.WNERUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.id` | `AP3A.240905.015.A2` | `BP2A.250605.031.A3` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `vendor` | `ro.vendor.build.date` | `Thu Dec 18 08:46:14 UTC 2025` | `Sun Feb  1 13:06:52 UTC 2026` |
| `vendor` | `ro.vendor.build.date.utc` | `1766047574` | `1769951212` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Thu Dec 18 08:46:14 UTC 2025` | `Sun Feb  1 13:06:52 UTC 2026` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1766047574` | `1769951212` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/degas_ru/degas:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `OS2.0.207.0.VNERUXM` | `OS3.0.2.0.WNERUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.207.0.VNERUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS3.0.2.0.WNERUXM:user/release-keys` |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `odm/etc/vintf/manifest/mrm.xml:vendor.xiaomi.hardware.misauth` (format=aidl;transport=;versions=1;fqnames=)
- HAL added: `odm/etc/vintf/manifest/vendor.xiaomi.hardware.seaaudio.xml:vendor.xiaomi.hardware.seaaudio` (format=aidl;transport=;versions=1;fqnames=)
- HAL added: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mtdservice` (format=hidl;transport=;versions=1.0-3;fqnames=)
- HAL added: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.otrpagent` (format=hidl;transport=;versions=2.0;fqnames=)
- HAL added: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.tidaservice` (format=hidl;transport=;versions=1.0-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.audio.core` (format=aidl;transport=;versions=1-3;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.audio.effect` (format=aidl;transport=;versions=1-3;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.authsecret` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.audiocontrol` (format=aidl;transport=;versions=2-5;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.can` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.evs` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.ivn` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.occupant_awareness` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.remoteaccess` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.automotive.vehicle` (format=aidl;transport=;versions=1-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.biometrics.face` (format=aidl;transport=;versions=3-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.biometrics.fingerprint` (format=aidl;transport=;versions=3-5;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.bluetooth` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.bluetooth.audio` (format=aidl;transport=;versions=3-5;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.bluetooth.finder` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.bluetooth.lmp_event` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.bluetooth.ranging` (format=aidl;transport=;versions=1-2;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.bluetooth.socket` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.boot` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.broadcastradio` (format=aidl;transport=;versions=1-3;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.camera.provider` (format=aidl;transport=;versions=1-3;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.cas` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.confirmationui` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.contexthub` (format=aidl;transport=;versions=3-4;fqnames=)
- HAL added: `system/system/etc/vintf/compatibility_matrix.202504.xml:android.hardware.drm` (format=aidl;transport=;versions=;fqnames=)
- ... and 82 more added HALs in diff JSON
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mikeybag`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mpayjoyca`
- HAL removed: `product/etc/vintf/compatibility_matrix.xml:vendor.xiaomi.hardware.mrm`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.202404.xml:vendor.dolby.hardware.dms`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.media.c2`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.nfc`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.vibrator`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:arm.mali.platform`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:com.fingerprints.extension`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:com.fingerprints.extension3`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.dolby.dvs`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.dolby.hardware.dms`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.goodix.hardware.biometrics.fingerprint`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.wifi.hostapd_ext`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.nxp.hardware.nfc`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.qti.sla.service`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.aidl.minet`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.aidl.miwill`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.cit.wifi`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.aidlbgservice`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.aon`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.batteryantiaging`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.bgservice`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.cld`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.displayfeature`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.dtool`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.dtool1`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.fbo`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.fingerprintextension`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.fx.tunnel`
- ... and 14 more removed HALs in diff JSON
- HAL changed: `system/system/etc/vintf/compatibility_matrix.202404.xml:android.hardware.audio.sounddose` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.biometrics.fingerprint` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.config` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.data` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.ims` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.messaging` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.modem` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.network` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.sim` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.voice` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.soundtrigger3` (`format=aidl;transport=;versions=2;fqnames=` -> `format=aidl;transport=;versions=3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.camera.aovservice` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.engineermode` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.gnss` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mmlpq` (`format=aidl;transport=;versions=2-3;fqnames=` -> `format=aidl;transport=;versions=2-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkpower` (`format=aidl;transport=;versions=2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkpower_applist` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkradioex.ims` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkradioex.modem` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.blackbox` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.misys` (`format=hidl;transport=;versions=4.0;fqnames=` -> `format=hidl;transport=;versions=1.0,2.0,3.0,4.0;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.xiaomi.hardware.mtkblackbox` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/manifest/android.system.keystore2-service.xml:android.system.keystore2` (`format=aidl;transport=;versions=4;fqnames=IKeystoreService/default` -> `format=aidl;transport=;versions=5;fqnames=IKeystoreService/default`)
- HAL changed: `system/system/etc/vintf/manifest/manifest_android.frameworks.cameraservice.service.xml:android.frameworks.cameraservice.service` (`format=aidl;transport=;versions=2;fqnames=ICameraService/default` -> `format=aidl;transport=;versions=3;fqnames=ICameraService/default`)
- HAL changed: `system/system/etc/vintf/manifest/mtksf_ext-mtk-default.xml:vendor.mediatek.framework.mtksf_ext` (`format=aidl;transport=;versions=4;fqnames=IMtkSF_ext/default` -> `format=aidl;transport=;versions=9;fqnames=IMtkSF_ext/default`)
- HAL changed: `vendor/etc/vintf/manifest/AHBF-V3-service.xml:android.hardware.biometrics.fingerprint` (`format=aidl;transport=;versions=3;fqnames=IFingerprint/virtual` -> `format=aidl;transport=;versions=3;fqnames=IFingerprint/default`)
- HAL changed: `vendor/etc/vintf/manifest/vendor.xiaomi.hardware.misys.common.xml:vendor.xiaomi.hardware.misys.common` (`format=aidl;transport=;versions=3;fqnames=IMiSysImpl/default` -> `format=aidl;transport=;versions=3;fqnames=IHypSysIntl/default,IMiSysImpl/default`)
- System features: +3 / -0 (+`android.software.freeform_window_management`, +`com.google.android.mainline.patchlevel.2`, +`com.mediatek.hardware.vow.gva.tflite`)
- Init `.rc` & `fstab`: +11 / -14 / ~57 files
- SELinux policy: types +90/-36, attributes +1733/-1643, allow rules 24006 -> 24445 (+439), contexts +392/-125

<details>
<summary>Init `.rc` & `fstab` details (+11 / -14 / ~57)</summary>

- Added: `odm/etc/init/vendor.xiaomi.hardware.seaaudio.rc`
- Added: `system/system/etc/init/hw/mediaserver.zygote64MTK.rc`
- Added: `system/system/etc/init/hw/mediaserver.zygote64_32MTK.rc`
- Added: `system/system/etc/init/init-mmd-prop.rc`
- Added: `system/system/etc/init/prefetch.rc`
- Added: `system/system/etc/init/tradeinmode.rc`
- Added: `system_ext/etc/init/init.launch_boost.rc`
- Added: `system_ext/etc/init/init.restore_aconfig_perm.rc`
- Added: `system_ext/etc/init/mediaserver_dynamicMTK.rc`
- Added: `system_ext/etc/init/mtk_usermodehelper.rc`
- Added: `vendor/etc/init/hypsys_vendor.rc`
- Removed: `system/system/etc/init/UprobeStats.rc`
- Removed: `system/system/etc/init/hw/mediaserver.zygote64.rc`
- Removed: `system/system/etc/init/hw/mediaserver.zygote64_32.rc`
- Removed: `system_ext/etc/init/batterywarning.rc`
- Removed: `system_ext/etc/init/hw/init.usb.rc`
- Removed: `system_ext/etc/init/init.miuitcptracker.rc`
- Removed: `system_ext/etc/init/mediaserver_dynamic.rc`
- Removed: `system_ext/etc/init/monitor_crash_ssi.rc`
- Removed: `system_ext/etc/init/mtkdump_ssi.rc`
- Removed: `vendor/etc/init/init.hwinfo.rc`
- Removed: `vendor/etc/init/monitor_ee_crash.rc`
- Removed: `vendor/etc/init/mtkdump.rc`
- Removed: `vendor/etc/init/vendor.xiaomi.hardware.misys.common-service.rc`
- Removed: `vendor/etc/init/vendor.xiaomi.hardware.mtkblackbox.rc`

**`odm/etc/init/vendor.xiaomi.hardware.mpayjoyca-service.rc`**

```diff
--- a/odm/etc/init/vendor.xiaomi.hardware.mpayjoyca-service.rc
+++ b/odm/etc/init/vendor.xiaomi.hardware.mpayjoyca-service.rc
@@ -3,5 +3,9 @@
     user system
     group system
+    oneshot
+    disabled
+    interface aidl vendor.xiaomi.hardware.mpayjoyca.IPayjoyService/default
 
-on property:vold.decrypt=trigger_restart_framework
+on property:sys.boot_completed=1
+    setprop ro.vendor.oem.boot_completed ${sys.boot_completed}
     start vendor.mpayjoyca
```

**`odm/etc/init/vendor.xiaomi.hw.touchfeature-service.rc`**

```diff
--- a/odm/etc/init/vendor.xiaomi.hw.touchfeature-service.rc
+++ b/odm/etc/init/vendor.xiaomi.hw.touchfeature-service.rc
@@ -147,7 +147,7 @@
     seclabel u:r:vendor_touch_init_shell:s0
 
-service touch-kmsg-init-sh /system/vendor/bin/sh /odm/etc/tp_kmsg_init.sh
-    class main
-    group root system
-    oneshot
-    seclabel u:r:vendor_touch_init_shell:s0
+#service touch-kmsg-init-sh /system/vendor/bin/sh /odm/etc/tp_kmsg_init.sh
+#    class main
+#    group root system
+#    oneshot
+#    seclabel u:r:vendor_touch_init_shell:s0
```

**`system/init.environ.rc`**

```diff
--- a/system/init.environ.rc
+++ b/system/init.environ.rc
@@ -11,4 +11,6 @@
     export EXTERNAL_STORAGE /sdcard
     export ASEC_MOUNTPOINT /mnt/asec
+    # Additional environment variables will be appended here during build (see Android.bp).
+    # DO NOT ADD additional sections like 'on <event>' here.
     
     
```

**`system/system/etc/init/aconfigd.rc`**

```diff
--- a/system/system/etc/init/aconfigd.rc
+++ b/system/system/etc/init/aconfigd.rc
@@ -1,3 +1,3 @@
-service aconfigd-platform-init /system/bin/aconfigd --platform_init
+service system_aconfigd_mainline_init /system/bin/aconfigd-system mainline-init
     class core
     user system
@@ -6,8 +6,6 @@
     disabled # does not start with the core class
     file /dev/kmsg w
-    #turn it on when b/312444587 completes
-    #reboot_on_failure reboot
 
-service aconfigd-mainline-init /system/bin/aconfigd --mainline_init
+service system_aconfigd_platform_init /system/bin/aconfigd-system platform-init
     class core
     user system
@@ -16,8 +14,6 @@
     disabled # does not start with the core class
     file /dev/kmsg w
-    #turn it on when b/312444587 completes
-    #reboot_on_failure reboot
 
-service aconfigd /system/bin/aconfigd
+service system_aconfigd_socket_service /system/bin/aconfigd-system start-socket
     class core
     user system
@@ -26,5 +22,10 @@
     disabled # does not start with the core class
     file /dev/kmsg w
-    #turn it on when b/312444587 completes
-    #reboot_on_failure reboot
-    socket aconfigd stream 666 system system
+    socket aconfigd_system stream 666 system system
+
+on post-fs
+    mkdir /metadata/aconfig 0775 root system
+    mkdir /metadata/aconfig/flags 0770 root system
+    mkdir /metadata/aconfig/maps 0775 root system
+    mkdir /metadata/aconfig/boot 0775 root system
+    exec_start system_aconfigd_platform_init
```

**`system/system/etc/init/atrace.rc`**

```diff
--- a/system/system/etc/init/atrace.rc
+++ b/system/system/etc/init/atrace.rc
@@ -64,8 +64,12 @@
     chmod 0666 /sys/kernel/debug/tracing/events/cpuhp/cpuhp_pause/enable
     chmod 0666 /sys/kernel/tracing/events/cpuhp/cpuhp_pause/enable
-    chmod 0666 /sys/kernel/debug/tracing/events/power/gpu_frequency/enable
-    chmod 0666 /sys/kernel/tracing/events/power/gpu_frequency/enable
-    chmod 0666 /sys/kernel/debug/tracing/events/power/gpu_work_period/enable
-    chmod 0666 /sys/kernel/tracing/events/power/gpu_work_period/enable
+
+    # MIUI DEL: Display_Displayfeature
+    # chmod 0666 /sys/kernel/debug/tracing/events/power/gpu_frequency/enable
+    # chmod 0666 /sys/kernel/tracing/events/power/gpu_frequency/enable
+    # chmod 0666 /sys/kernel/debug/tracing/events/power/gpu_work_period/enable
+    # chmod 0666 /sys/kernel/tracing/events/power/gpu_work_period/enable
+    # END Display_Displayfeature
+
     chmod 0666 /sys/kernel/debug/tracing/events/power/suspend_resume/enable
     chmod 0666 /sys/kernel/tracing/events/power/suspend_resume/enable
@@ -190,4 +194,9 @@
     chmod 0666 /sys/kernel/debug/tracing/events/printk/console/enable
     chmod 0666 /sys/kernel/tracing/events/printk/console/enable
+    # MIUI ADD: Performance_MemoryEnhance
+    chmod 0666 /sys/kernel/tracing/events/bpf_trace/bpf_trace_printk/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/bpf_trace/bpf_trace_printk/enable
+    # END Performance_MemoryEnhance
+
 
     # disk
@@ -222,4 +231,16 @@
     chmod 0666 /sys/kernel/tracing/events/block/block_rq_complete/enable
     chmod 0666 /sys/kernel/debug/tracing/events/block/block_rq_complete/enable
+    # MIUI ADD: Storage_LogEnhance
+    chmod 0666 /sys/kernel/debug/tracing/events/block/block_rq_insert/enable
+    chmod 0666 /sys/kernel/tracing/events/block/block_rq_insert/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/block/block_bio_remap/enable
+    chmod 0666 /sys/kernel/tracing/events/block/block_bio_remap/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/block/block_bio_queue/enable
+    chmod 0666 /sys/kernel/tracing/events/block/block_bio_queue/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/block/block_bio_complete/enable
+    chmod 0666 /sys/kernel/tracing/events/block/block_bio_complete/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/ufs/ufshcd_command/enable
+    chmod 0666 /sys/kernel/tracing/events/ufs/ufshcd_command/enable
+    # END Storage_LogEnhance
 
     # filemap events for iorapd
@@ -317,95 +338,4 @@
     write /sys/kernel/tracing/tracing_on 0
 
-# Only create the tracing instance if persist.mm_events.enabled
-# Attempting to remove the tracing instance after it has been created
-# will likely fail with EBUSY as it would be in use by traced_probes.
-on mm_events_property_available && property:persist.mm_events.enabled=true
-# Create MM Events Tracing Instance for Kmem Activity Trigger
-    mkdir /sys/kernel/debug/tracing/instances/mm_events 0755 system system
-    mkdir /sys/kernel/tracing/instances/mm_events 0755 system system
-
-# Read and set per CPU buffer size
-    chmod 0666 /sys/kernel/debug/tracing/instances/mm_events/buffer_size_kb
-    chmod 0666 /sys/kernel/tracing/instances/mm_events/buffer_size_kb
-
-# Set the default buffer size to the minimum
-    write /sys/kernel/debug/tracing/instances/mm_events/buffer_size_kb 1
-    write /sys/kernel/tracing/instances/mm_events/buffer_size_kb 1
-
-# Read and enable tracing
-    chmod 0666 /sys/kernel/debug/tracing/instances/mm_events/tracing_on
-    chmod 0666 /sys/kernel/tracing/instances/mm_events/tracing_on
-
-# Tracing disabled by default
-    write /sys/kernel/debug/tracing/instances/mm_events/tracing_on 0
-    write /sys/kernel/tracing/instances/mm_events/tracing_on 0
-
-# Read and truncate kernel trace
-    chmod 0666 /sys/kernel/debug/tracing/instances/mm_events/trace
-    chmod 0666 /sys/kernel/tracing/instances/mm_events/trace
-
-# Enable trace events
-    chmod 0666 /sys/kernel/debug/tracing/instances/mm_events/events/vmscan/mm_vmscan_direct_reclaim_begin/enable
-    chmod 0666 /sys/kernel/tracing/instances/mm_events/events/vmscan/mm_vmscan_direct_reclaim_begin/enable
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/audioserver.rc`**

```diff
--- a/system/system/etc/init/audioserver.rc
+++ b/system/system/etc/init/audioserver.rc
@@ -3,6 +3,11 @@
     user audioserver
     # media gid needed for /dev/fm (radio) and for /data/misc/media (tee)
+# MIUI ADD: Audio_DecoupledMtk
+#   group audio camera drmrpc media mediadrm net_bt net_bt_admin net_bw_acct wakelock
     group audio camera drmrpc media mediadrm net_bt net_bt_admin net_bw_acct wakelock log system
-    capabilities BLOCK_SUSPEND
+# END Audio_DecoupledMtk
+# MIUI ADD: Audio_TurboPerf
+    capabilities BLOCK_SUSPEND SYS_NICE
+# END Audio_TurboPerf
     # match rtprio cur / max with sensor service as we handle AR/VR HID sensor data.
     rlimit rtprio 10 10
@@ -14,4 +19,7 @@
     onrestart restart vendor.audio-hal-4-0-msd
     onrestart restart audio_proxy_service
+# MIUI ADD: Audio_DecoupledMtk
+    onrestart restart audio_parameter_parser_service
+# END Audio_DecoupledMtk
 
 on property:vts.native_server.on=1
@@ -19,7 +27,9 @@
 on property:vts.native_server.on=0
     start audioserver
+# MIUI ADD: Audio_DecoupledMtk
 #[ALPS04217601] restart AudioServer to sync with AudioService
 on property:vold.decrypt=trigger_reset_main
     restart audioserver
+# END Audio_DecoupledMtk
 
 on property:init.svc.audioserver=stopped
@@ -29,4 +39,7 @@
     stop vendor.audio-hal-4-0-msd
     stop audio_proxy_service
+# MIUI ADD: Audio_DecoupledMtk
+    stop audio_parameter_parser_service
+# END Audio_DecoupledMtk
     # See b/155364397. Need to have HAL service running for VTS.
     # Can't use 'restart' because then HAL service would restart
@@ -37,4 +50,13 @@
     start vendor.audio-hal-4-0-msd
     start audio_proxy_service
+# MIUI ADD: Audio_DecoupledMtk
+    start audio_parameter_parser_service
+# END Audio_DecoupledMtk
+
+on property:init.svc.audioserver=running && property:vts.native_server.on=1
+    # See b/378773354. To ensure the audioserver disable when
+    # running test suite, this would cover the double start
+    # request from init that caused test flaky.
+    stop audioserver
 
 on property:init.svc.audioserver=running
@@ -44,4 +66,7 @@
     start vendor.audio-hal-4-0-msd
     start audio_proxy_service
+    #MIUI ADD: Audio_MIUIAudioFrame
+    start audioshell_system
+    #END Audio_MIUIAudioFrame
 
 on property:sys.audio.restart.hal=1
@@ -53,4 +78,7 @@
     stop vendor.audio-hal-4-0-msd
     stop audio_proxy_service
+# MIUI ADD: Audio_DecoupledMtk
+    stop audio_parameter_parser_service
+# END Audio_DecoupledMtk
     start vendor.audio-hal
     start vendor.audio-hal-aidl
@@ -58,4 +86,7 @@
     start vendor.audio-hal-4-0-msd
     start audio_proxy_service
+# MIUI ADD: Audio_DecoupledMtk
+    start audio_parameter_parser_service
+# END Audio_DecoupledMtk
     # reset the property
     setprop sys.audio.restart.hal 0
@@ -64,5 +95,7 @@
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/bootanim.rc`**

```diff
--- a/system/system/etc/init/bootanim.rc
+++ b/system/system/etc/init/bootanim.rc
@@ -3,7 +3,10 @@
     # MIUI MOD: DMS_BootAnimationPolicy
     # user graphics
-    user audioserver
+    user system
     # END DMS_BootAnimationPolicy
     group graphics audio
+    # MIUI ADD: Performance_DisplayFluencyEnhance
+    capabilities SYS_NICE
+    # END Performance_DisplayFluencyEnhance
     disabled
     oneshot
```

**`system/system/etc/init/cameraserver.rc`**

```diff
--- a/system/system/etc/init/cameraserver.rc
+++ b/system/system/etc/init/cameraserver.rc
@@ -1,7 +1,2 @@
-# MIUI ADD: Camera_PerformanceEnhance
-on property:persist.sys.camera.cameraservice.uid_idle=1
-    exec_background /system/bin/micompactmemory ${persist.vendor.camera.provider.pid} anon
-# END Camera_PerformanceEnhance
-
 service cameraserver /system/bin/cameraserver
     class main
```

**`system/system/etc/init/hw/init.rc`**

```diff
--- a/system/system/etc/init/hw/init.rc
+++ b/system/system/etc/init/hw/init.rc
@@ -14,4 +14,8 @@
 # Cgroups are mounted right before early-init using list from /etc/cgroups.json
 on early-init
+    # MIUI ADD: Stability_DebugEnhance
+    write /proc/bootprof "INIT:early-init"
+    # END Stability_DebugEnhance
+
     # Disable sysrq from keyboard
     write /proc/sys/kernel/sysrq 0
@@ -28,23 +32,29 @@
     restorecon /postinstall
 
-    mkdir /acct/uid
-
     # memory.pressure_level used by lmkd
     chown root system /dev/memcg/memory.pressure_level
     chmod 0040 /dev/memcg/memory.pressure_level
-    # app mem cgroups, used by activity manager, lmkd and zygote
-    mkdir /dev/memcg/apps/ 0755 system system
-    # cgroup for system_server and surfaceflinger
-    mkdir /dev/memcg/system 0550 system system
 
     # MIUI ADD: Performance_MemoryEnhance
+    write /proc/sys/vm/swappiness 100
+    write /dev/memcg/memory.swappiness 100
+
     # cgroup for MemoryFreezeProcess
     mkdir /dev/memcg/freeze-app 0755 system system
     write /dev/memcg/freeze-app/memory.swappiness 60
-    # END Performance_MemoryEnhance
-
-    # MIUI ADD: Performance_MemoryEnhance
     mkdir /dev/memcg/protected-app 0755 system system
     # END Performance_MemoryEnhance
+
+    # app mem cgroups, used by activity manager, lmkd and zygote
+    mkdir /dev/memcg/apps/ 0755 system system
+    # MIUI ADD: Stability_DecoupledQcom
+    write /dev/memcg/apps/memory.swappiness 100
+    # END Stability_DecoupledQcom
+
+    # cgroup for system_server and surfaceflinger
+    mkdir /dev/memcg/system 0550 system system
+    # MIUI ADD: Stability_DecoupledQcom
+    write /dev/memcg/system/memory.swappiness 100
+    # END Stability_DecoupledQcom
 
     # symlink the Android specific /dev/tun to Linux expected /dev/net/tun
@@ -64,4 +74,8 @@
     mkdir /linkerconfig/bootstrap 0755
     mkdir /linkerconfig/default 0755
+
+    # Greatly extend dm-verity's Merkle tree cache timeout.  The default timeout
+    # is much too short and is unnecessary, given that there is also a shrinker.
+    write /sys/module/dm_bufio/parameters/max_age_seconds 86400
 
     # Disable dm-verity hash prefetching, since it doesn't help performance
@@ -81,4 +95,7 @@
     start ueventd
 
+    # Mount tracefs (with GID=AID_READTRACEFS)
+    mount tracefs tracefs /sys/kernel/tracing gid=3012
+
     # Run apexd-bootstrap so that APEXes that provide critical libraries
     # become available. Note that this is executed as exec_start to ensure that
@@ -91,7 +108,4 @@
     mkdir /dev/boringssl/selftest 0755 root root
 
-    # Mount tracefs (with GID=AID_READTRACEFS)
-    mount tracefs tracefs /sys/kernel/tracing gid=3012
-
     # create sys dirctory
     mkdir /dev/sys 0755 system system
@@ -102,4 +116,9 @@
     # checker programs.
     mkdir /dev/fscklogs 0770 root system
+
+    # MIUI ADD: UWB_MIUIUWBFrame
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/hw/init.usb.configfs.rc`**

```diff
--- a/system/system/etc/init/hw/init.usb.configfs.rc
+++ b/system/system/etc/init/hw/init.usb.configfs.rc
@@ -1,3 +1,7 @@
-on property:sys.usb.config=none && property:sys.usb.configfs=1
+# MIUI ADD: Charger_Healthd
+on boot
+    setprop persist.adb.tls_server.enable 0
+
+on property:sys.usb.config=none && property:sys.usb.configfs=1 && property:persist.adb.tls_server.enable=0
     write /config/usb_gadget/g1/UDC "none"
     stop adbd
@@ -9,6 +13,22 @@
     rm /config/usb_gadget/g1/configs/b.1/f2
     rm /config/usb_gadget/g1/configs/b.1/f3
+    #MIUI DEL:Charger_MIUIChargerFrame
+    #rmdir /config/usb_gadget/g1/functions/rndis.gs4
+    #END Charger_MIUIChargerFrame
+    setprop sys.usb.state ${sys.usb.config}
+
+# Don't stop adbd if Wi-Fi ADB is on
+on property:sys.usb.config=none && property:sys.usb.configfs=1 && property:persist.adb.tls_server.enable=1
+    write /config/usb_gadget/g1/UDC "none"
+    setprop sys.usb.ffs.ready 0
+    write /config/usb_gadget/g1/bDeviceClass 0
+    write /config/usb_gadget/g1/bDeviceSubClass 0
+    write /config/usb_gadget/g1/bDeviceProtocol 0
+    rm /config/usb_gadget/g1/configs/b.1/f1
+    rm /config/usb_gadget/g1/configs/b.1/f2
+    rm /config/usb_gadget/g1/configs/b.1/f3
     rmdir /config/usb_gadget/g1/functions/rndis.gs4
     setprop sys.usb.state ${sys.usb.config}
+# END Charger_Healthd
 
 on property:init.svc.adbd=stopped
@@ -24,5 +44,10 @@
     setprop sys.usb.state ${sys.usb.config}
 
-on property:sys.usb.config=mtp && property:sys.usb.configfs=1
+
+# MIUI ADD: Charger_Healthd
+#MIUI MOD:Charger_MIUIChargerFrame
+#on property:sys.usb.config=mtp && property:sys.usb.configfs=1
+on property:sys.usb.config=mtp && property:sys.usb.configfs=1 && property:ro.boot.ramdump=disable
+#END Charger_MIUIChargerFrame
     write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "mtp"
     symlink /config/usb_gadget/g1/functions/mtp.gs0 /config/usb_gadget/g1/configs/b.1/f1
@@ -33,5 +58,8 @@
     start adbd
 
-on property:sys.usb.ffs.ready=1 && property:sys.usb.config=mtp,adb && property:sys.usb.configfs=1
+#MIUI MOD:Charger_MIUIChargerFrame
+#on property:sys.usb.ffs.ready=1 && property:sys.usb.config=mtp,adb && property:sys.usb.configfs=1
+on property:sys.usb.ffs.ready=1 && property:sys.usb.config=mtp,adb && property:sys.usb.configfs=1 && property:ro.boot.ramdump=disable
+#END Charger_MIUIChargerFrame
     write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "mtp_adb"
     symlink /config/usb_gadget/g1/functions/mtp.gs0 /config/usb_gadget/g1/configs/b.1/f1
@@ -39,4 +67,68 @@
     write /config/usb_gadget/g1/UDC ${sys.usb.controller}
     setprop sys.usb.state ${sys.usb.config}
+
+#MIUI ADD:Charger_MIUIChargerFrame
+on property:sys.usb.config=mtp && property:sys.usb.configfs=1 && property:ro.boot.ramdump=enable && property:vendor.usb.use_ffs_mtp=0
+    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "mtp_msc"
+    rm /config/usb_gadget/g1/configs/b.1/f1
+    rm /config/usb_gadget/g1/configs/b.1/f2
+    rm /config/usb_gadget/g1/configs/b.1/f3
+    rm /config/usb_gadget/g1/configs/b.1/f4
+    rm /config/usb_gadget/g1/configs/b.1/f5
+    write /config/usb_gadget/g1/idVendor 0x2717
+    write /config/usb_gadget/g1/idProduct 0xff60
+    write /config/usb_gadget/g1/functions/mass_storage.0/lun.0/file /dev/block/bootdevice/by-name/ramdump
+    symlink /config/usb_gadget/g1/functions/mtp.gs0 /config/usb_gadget/g1/configs/b.1/f1
+    symlink /config/usb_gadget/g1/functions/mass_storage.0 /config/usb_gadget/g1/configs/b.1/f2
+    write /config/usb_gadget/g1/UDC ${sys.usb.controller}
+    setprop sys.usb.state ${sys.usb.config}
+
+on property:sys.usb.ffs.ready=1 && property:sys.usb.config=mtp,adb && property:sys.usb.configfs=1 && property:ro.boot.ramdump=enable && property:vendor.usb.use_ffs_mtp=0
+    write /config/usb_gadget/g1/configs/b.1/strings/0x409/configuration "mtp_msc_adb"
+    rm /config/usb_gadget/g1/configs/b.1/f1
+    rm /config/usb_gadget/g1/configs/b.1/f2
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/hw/init.usb.rc`**

```diff
--- a/system/system/etc/init/hw/init.usb.rc
+++ b/system/system/etc/init/hw/init.usb.rc
@@ -140,6 +140,2 @@
     write /sys/class/dual_role_usb/otg_default/power_role ${sys.usb.typec.power_role}
     setprop sys.usb.typec.state ${sys.usb.typec.power_role}
-
-on userspace-reboot-requested
-  setprop sys.usb.config ""
-  setprop sys.usb.state ""
```

**`system/system/etc/init/hw/init.zygote32.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote32.rc
+++ b/system/system/etc/init/hw/init.zygote32.rc
@@ -17,4 +17,7 @@
     onrestart restart netd
     onrestart restart wificond
+    # MIUI ADD: WIFI_BugFixUpstream
+    onrestart restart vendor.ipacm
+    # END WIFI_BugFixUpstream
     task_profiles ProcessCapacityHigh MaxPerformance
     critical window=${zygote.critical_window.minute:-off} target=zygote-fatal
```

**`system/system/etc/init/hw/init.zygote64.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote64.rc
+++ b/system/system/etc/init/hw/init.zygote64.rc
@@ -17,4 +17,7 @@
     onrestart restart netd
     onrestart restart wificond
+    # MIUI ADD: WIFI_BugFixUpstream
+    onrestart restart vendor.ipacm
+    # END WIFI_BugFixUpstream
     task_profiles ProcessCapacityHigh MaxPerformance
     critical window=${zygote.critical_window.minute:-off} target=zygote-fatal
```

**`system/system/etc/init/keystore2.rc`**

```diff
--- a/system/system/etc/init/keystore2.rc
+++ b/system/system/etc/init/keystore2.rc
@@ -14,2 +14,4 @@
     # The default memlock limit of 65536 bytes is too low for keystore.
     rlimit memlock unlimited unlimited
+    # Reboot to bootloader if Keystore crashes more than 4 times before `sys.boot_completed`.
+    critical window=0
```

**`system/system/etc/init/lmkd.rc`**

```diff
--- a/system/system/etc/init/lmkd.rc
+++ b/system/system/etc/init/lmkd.rc
@@ -3,5 +3,5 @@
     user lmkd
     group lmkd system readproc
-    capabilities DAC_OVERRIDE KILL IPC_LOCK SYS_NICE SYS_RESOURCE
+    capabilities DAC_OVERRIDE KILL IPC_LOCK SYS_NICE SYS_RESOURCE NET_ADMIN NET_BIND_SERVICE NET_BROADCAST NET_RAW
     critical
     socket lmkd seqpacket+passcred 0660 system system
@@ -45,8 +45,10 @@
     setprop lmkd.reinit ${sys.boot_completed:-0}
 
-# N19A-V code for BUGN19AUPV-868 by p-shaoweijie at 2024/09/24 start
+# MIUI ADD: Performance_ProcessKillPolicy
+# N19A-W code for changelist by p-tanhongying at 2025/06/19 start
 #on property:persist.device_config.lmkd_native.thrashing_limit_critical=*
 #    setprop lmkd.reinit ${sys.boot_completed:-0}
-# N19A-V code for BUGN19AUPV-868 by p-shaoweijie at 2024/09/24 end
+# N19A-W code for changelist by p-tanhongying at 2025/06/19 end
+# END Performance_ProcessKillPolicy
 
 on property:persist.device_config.lmkd_native.swap_util_max=*
```

**`system/system/etc/init/netbpfload.rc`**

```diff
--- a/system/system/etc/init/netbpfload.rc
+++ b/system/system/etc/init/netbpfload.rc
@@ -1,20 +1,3 @@
-# zygote-start is what officially starts netd (see //system/core/rootdir/init.rc)
-# However, on some hardware it's started from post-fs-data as well, which is just
-# a tad earlier.  There's no benefit to that though, since on 4.9+ P+ devices netd
-# will just block until bpfloader finishes and sets the bpf.progs_loaded property.
-#
-# It is important that we start bpfloader after:
-#   - /sys/fs/bpf is already mounted,
-#   - apex (incl. rollback) is initialized (so that in the future we can load bpf
-#     programs shipped as part of apex mainline modules)
-#   - logd is ready for us to log stuff
-#
-# At the same time we want to be as early as possible to reduce races and thus
-# failures (before memory is fragmented, and cpu is busy running tons of other
-# stuff) and we absolutely want to be before netd and the system boot slot is
-# considered to have booted successfully.
-#
-on load_bpf_programs
-    exec_start bpfloader
+# 2025 2 36 0 0 # 25q2 sdk/api level 36.0 - Android 16 Baklava QPR0
 
 # Note: This will actually execute /apex/com.android.tethering/bin/netbpfload
```

**`system/system/etc/init/netd.rc`**

```diff
--- a/system/system/etc/init/netd.rc
+++ b/system/system/etc/init/netd.rc
@@ -4,4 +4,6 @@
     user root
     group root net_admin
+    # apparently some older kernels do not honour CAP_IPC_LOCK for eBPF map allocation
+    rlimit memlock 1073741824 1073741824
     socket dnsproxyd stream 0660 root inet
     socket mdns stream 0660 root system
```

**`system/system/etc/init/perfetto.rc`**

```diff
--- a/system/system/etc/init/perfetto.rc
+++ b/system/system/etc/init/perfetto.rc
@@ -20,5 +20,20 @@
     user nobody
     group nobody
-    task_profiles ProcessCapacityHigh HighEnergySaving
+    task_profiles ProcessCapacityHigh
+
+# traced_relay relays its local producer's data to a central traced service
+# running in a different VM or in the host. traced and traced_relay are mutually
+# exclusive, therefore make sure they aren't running at the same time.
+#
+# Note:
+# * The relay socket name is specified by the |traced_relay.relay_port|
+#   system property.
+service traced_relay /system/bin/traced_relay
+    class late_start
+    disabled
+    socket traced_producer stream 0666 root root
+    user nobody
+    group nobody
+    task_profiles ProcessCapacityHigh
 
 service traced_probes /system/bin/traced_probes
@@ -29,5 +44,5 @@
     # only on userdebug/eng via selinux (see traced_probes.te).
     group nobody readproc log readtracefs
-    task_profiles ProcessCapacityHigh HighEnergySaving
+    task_profiles ProcessCapacityHigh
     # Clean up procfs configuration even if traced_probes crashes
     # unexpectedly.
@@ -35,4 +50,5 @@
     file /dev/kmsg w
     capabilities DAC_READ_SEARCH
+    shared_kallsyms
 
 on property:persist.device_config.global_settings.sys_traced=1
@@ -47,4 +63,13 @@
 on property:persist.traced.enable=1 && property:debug.atrace.user_initiated=""
     start traced_probes
+
+# Possible values of persist.traced.enable:
+# - 0=disabled
+# - 1=enabled
+# - 2=relay_mode
+on property:persist.traced.enable=0
+    stop traced
+    stop traced_relay
+    stop traced_probes
 
 on property:persist.traced.enable=1
@@ -66,32 +91,16 @@
     mkdir /data/misc/perfetto-configs 0775 root shell
 
+    stop traced_relay
     start traced
     start traced_probes
 
-on property:persist.traced.enable=0
+on property:persist.traced.enable=2
     stop traced
-    stop traced_probes
+    start traced_relay
+    start traced_probes
 
 # Reset the Perfetto guard rail state on boot:
 on post-fs-data
     rm /data/misc/perfetto-traces/.guardraildata
-
-#############################################################################
-#  mm_events - Arms a perfetto trace config that is triggered
-#              on memory pressure (kmem_activity trigger)
-#############################################################################
-
-service mm_events /system/bin/mm_events
-    class late_start
-    disabled
-    oneshot
-    user nobody
-    group nobody
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/servicemanager.rc`**

```diff
--- a/system/system/etc/init/servicemanager.rc
+++ b/system/system/etc/init/servicemanager.rc
@@ -4,4 +4,7 @@
     group system readproc
     critical
+    # MIUI ADD: Performance_SpeedUI
+    capabilities SYS_NICE
+    # END Performance_SpeedUI
     file /dev/kmsg w
     onrestart setprop servicemanager.ready false
```

**`system/system/etc/init/storaged.rc`**

```diff
--- a/system/system/etc/init/storaged.rc
+++ b/system/system/etc/init/storaged.rc
@@ -3,5 +3,4 @@
     capabilities DAC_READ_SEARCH
     priority 10
-    file /d/mmc0/mmc0:0001/ext_csd r
     task_profiles ServiceCapacityLow
     user root
```

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -2,15 +2,21 @@
     class core animation
     user system
-    group graphics drmrpc readproc
+    # MIUI ADD: Display_Framerate
+    group system graphics drmrpc readproc input
+    # END Display_Framerate
     capabilities SYS_NICE
     onrestart restart --only-if-running zygote
     task_profiles HighPerformance
-    socket pdx/system/vr/display/client     stream 0666 system graphics u:object_r:pdx_display_client_endpoint_socket:s0
-    socket pdx/system/vr/display/manager    stream 0666 system graphics u:object_r:pdx_display_manager_endpoint_socket:s0
-    socket pdx/system/vr/display/vsync      stream 0666 system graphics u:object_r:pdx_display_vsync_endpoint_socket:s0
     # MIUI ADD: Performance_UnfairMem
     writepid /proc/mi_mem_engine/sf_pid
     # END Performance_UnfairMem
+    # MIUI ADD: Performance_TurboSched
+    writepid /sys/module/metis/parameters/common_persist_vip_task
+    # END Performance_TurboSched
 
+# FIXME:Need to confirm
+# #ifdef XIAOMI_PLATFORM_MTK
+# MTK ADD
 on property:vendor.debug.sf.restart=1
      restart surfaceflinger
+# #endif
```

**`system/system/etc/init/traced_perf.rc`**

```diff
--- a/system/system/etc/init/traced_perf.rc
+++ b/system/system/etc/init/traced_perf.rc
@@ -29,4 +29,5 @@
     capabilities KILL DAC_READ_SEARCH
     task_profiles ProcessCapacityHigh
+    shared_kallsyms
 
 # Daemon run state:
```

**`system/system/etc/init/uncrypt.rc`**

```diff
--- a/system/system/etc/init/uncrypt.rc
+++ b/system/system/etc/init/uncrypt.rc
@@ -1,7 +1,8 @@
 service uncrypt /system/bin/uncrypt
     class main
-    socket uncrypt stream 660 system system
+    socket uncrypt stream 600 system system
     disabled
     oneshot
+    user root
 
 # MIUI ADD: Recovery_StabilityEnhance
@@ -14,11 +15,13 @@
 service setup-bcb /system/bin/uncrypt --setup-bcb
     class main
-    socket uncrypt stream 660 system system
+    socket uncrypt stream 600 system system
     disabled
     oneshot
+    user root
 
 service clear-bcb /system/bin/uncrypt --clear-bcb
     class main
-    socket uncrypt stream 660 system system
+    socket uncrypt stream 600 system system
     disabled
     oneshot
+    user root
```

**`system/system/etc/init/update_verifier.rc`**

```diff
--- a/system/system/etc/init/update_verifier.rc
+++ b/system/system/etc/init/update_verifier.rc
@@ -1,11 +1,5 @@
-service update_verifier_nonencrypted /system/bin/update_verifier nonencrypted
+service update_verifier /system/bin/update_verifier
     user root
     group cache system
     priority -20
     ioprio rt 0
-
-service update_verifier /system/bin/update_verifier ${vold.decrypt}
-    user root
-    group cache system
-    priority -20
-    ioprio rt 0
```

**`system/system/etc/ueventd.rc`**

```diff
--- a/system/system/etc/ueventd.rc
+++ b/system/system/etc/ueventd.rc
@@ -2,5 +2,8 @@
 import /odm/etc/ueventd.rc
 
-firmware_directories /etc/firmware/ /odm/firmware/ /vendor/firmware/ /firmware/image/
+# MIUI MOD: WIFI_VendorApex
+# firmware_directories /etc/firmware/ /odm/firmware/ /vendor/firmware/ /firmware/image/
+firmware_directories /apex/com.xiaomi.wifi/etc/ /etc/firmware/ /odm/firmware/ /vendor/firmware/ /firmware/image/
+# END WIFI_VendorApex
 uevent_socket_rcvbuf_size 16M
 
@@ -65,4 +68,12 @@
 /dev/dri/*                0666   root       graphics
 
+#MIUI ADD: Audio_MIUIAudioFrame
+# mius iio devices
+/dev/iio:device*                                        0660   system     system
+/sys/bus/iio/devices/iio:device* buffer/enable                  0600 system system
+/sys/bus/iio/devices/iio:device* scan_elements/in_proximity_en  0600 system system
+/sys/bus/iio/devices/iio:device* scan_elements/in_timestamp_en  0600 system system
+#END Audio_MIUIAudioFrame
+
 # MIUI ADD: Adapt_MIUIAdaptFrame
 # mi display feature
```
- ... and 32 more modified init/fstab files in diff JSON

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+18 / -16 / ~371)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.bt` | added | `360499999` | +43.41 MiB |
| apex | `com.google.android.rkpd` | added | `360832280` | +728.6 KiB |
| apex | `com.google.android.uwb` | added | `360911260` | +2.83 MiB |
| apk | `com.android.dreams.phototable` | added | `16` | +506.4 KiB |
| apk | `com.android.messaging` | added | `1.0.001` | +10.04 MiB |
| apk | `com.google.android.gms.policy_sidecar_aps` | added | `251330800025.748366938.748366938` | +28.17 MiB |
| apk | `com.mediatek.wifi.system.mainline.resources.overlay` | added | `1.0` | +8.3 KiB |
| apk | `com.mediatek.wifi.system.resources.overlay` | added | `1.0` | +8.3 KiB |
| apk | `com.miui.thirdappassistant` | added (moved from `mi_ext`) | `5.6-global` | +6.55 MiB |
| apk | `com.xiaomi.continuity.sdkapp` | added | `5.0.136.10.0625201` | +4.01 MiB |
| apk | `com.android.avatarpicker` | added (moved from `system`) | `16` | +6.47 MiB |
| apk | `com.android.statementservice` | added (moved from `system`) | `1.0` | +1.88 MiB |
| apk | `com.mediatek.location.mtkgeofence` | added | `16` | +20.4 KiB |
| apk | `com.miui.autoui.ext` | added | `16` | +12.4 KiB |
| apk | `com.miui.misightservice` | added | `0.9.5` | +9.72 MiB |
| apk | `com.miui.vsimcore` | added | `1.1.0` | +1.44 MiB |
| apk | `com.novatek.novavis` | added | `16` | +1.96 MiB |
| apk | `com.xiaomi.hypercomm` | added | `15.0.0` | +225.6 KiB |
| apex | `com.android.btservices` | removed | `352090000` | -39.80 MiB |
| apex | `com.android.nfcservices` | removed | `352090000` | -6.62 MiB |
| apex | `com.android.profiling` | removed | `352090000` | -764.0 KiB |
| apex | `com.android.rkpd` | removed | `352090000` | -1.40 MiB |
| apex | `com.android.uwb` | removed | `352090000` | -4.57 MiB |
| apex | `com.google.mainline.primary.libs` | removed | `351165000` | -2.50 MiB |
| apk | `com.miui.thirdappassistant` | removed (moved to `product`) | `5.5-global` | -6.78 MiB |
| apk | `com.android.camera.overlay` | removed | `5.3.000001.2` | -3.37 MiB |
| apk | `com.android.wifi.system.mainline.resources.overlay` | removed | `1.0` | -8.3 KiB |
| apk | `com.android.wifi.system.resources.overlay` | removed | `1.0` | -8.3 KiB |
| apk | `com.android.avatarpicker` | removed (moved to `system_ext`) | `15` | -6.22 MiB |
| apk | `com.android.statementservice` | removed (moved to `system_ext`) | `1.0` | -1.81 MiB |
| apk | `com.android.stk` | removed | `15` | -6.44 MiB |
| apk | `com.mediatek.batterywarning` | removed | `15` | -129.0 KiB |
| apk | `com.mediatek.magtapp` | removed | `15` | -106.0 KiB |
| apk | `com.trustonic.teeservice` | removed | `15` | -96.9 KiB |
| apex | `com.android.i18n` | updated | `1` -> `1` | +1.40 MiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | +604.0 KiB |
| apex | `com.android.virt` | updated | `2` -> `3` | +10.69 MiB |
| apex | `com.google.android.adbd` | updated | `351010000` -> `360528200` | +644.0 KiB |
| apex | `com.google.android.adservices` | updated | `351524100` -> `360918020` | +520.0 KiB |
| apex | `com.google.android.appsearch` | updated | `351412000` -> `360845360` | +12.0 KiB |
| apex | `com.google.android.art` | updated | `351410020` -> `360910040` | -52.0 KiB |
| apex | `com.google.android.cellbroadcast` | updated | `351511000` -> `360913060` | +116.0 KiB |
| apex | `com.google.android.configinfrastructure` | updated | `351010000` -> `360528200` | +3.77 MiB |
| apex | `com.google.android.conscrypt` | updated | `351412000` -> `360913040` | +316.0 KiB |
| apex | `com.google.android.devicelock` | updated | `342410000` -> `343201000` | +108.0 KiB |
| apex | `com.google.android.extservices` | updated | `351524043` -> `360906083` | +36.0 KiB |
| apex | `com.google.android.healthfitness` | updated | `351511060` -> `360915160` | +288.0 KiB |
| apex | `com.google.android.ipsec` | updated | `351410000` -> `360840100` | -44.0 KiB |
| apex | `com.google.android.media` | updated | `351504000` -> `360913040` | +168.0 KiB |
| apex | `com.google.android.media.swcodec` | updated | `351504000` -> `360913040` | +524.0 KiB |
| apex | `com.google.android.mediaprovider` | updated | `351512220` -> `360911460` | +780.0 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `351010040` -> `360528200` | -12.0 KiB |
| apex | `com.google.android.ondevicepersonalization` | updated | `351525000` -> `360918020` | +156.0 KiB |
| apex | `com.google.android.os.statsd` | updated | `351416020` -> `360915040` | +52.0 KiB |
| apex | `com.google.android.permission` | updated | `351512100` -> `360906160` | +376.0 KiB |
| apex | `com.google.android.resolv` | updated | `351510000` -> `360911240` | +156.0 KiB |
| apex | `com.google.android.scheduling` | updated | `351010000` -> `360528200` | 0 B |
| apex | `com.google.android.sdkext` | updated | `351415000` -> `360840080` | -16.0 KiB |
| apex | `com.google.android.tethering` | updated | `351510080` -> `360911680` | +2.30 MiB |
| apex | `com.google.android.tzdata6` | updated | `351400020` -> `360527580` | +4.0 KiB |
| apex | `com.google.android.wifi` | updated | `351510080` -> `360911300` | +144.0 KiB |
| apex | `com.android.compos` | updated | `2` -> `3` | +340.0 KiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | +260.0 KiB |
| apex | `com.android.vndk.v33` | updated | `1` -> `1` | +32.0 KiB |
| apex | `com.android.vndk.v34` | updated | `1` -> `1` | +28.0 KiB |
| apex | `com.google.android.widevine.nonupdatable` | updated | `341910000` -> `343213000` | +32.0 KiB |
| apk | `com.android.contacts` | updated | `16.8.05.25` -> `17.20.10.29` | +753.4 KiB |
| apk | `com.android.incallui` | updated | `4.0.1.147` -> `5.0.1.164` | -1.34 MiB |
| apk | `com.android.mms` | updated | `15.0.0.52` -> `17.0.1.16-gl` | -4.44 MiB |
| apk | `com.android.soundrecorder` | updated | `6.1.2.6` -> `6.1.2.8` | +15.8 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `7.1.2R` -> `7.1.5R` | 0 B |
| apk | `com.google.android.as` | updated | `V.5.playstore.oemminimal.651703547` -> `B.9.playstore.oemminimal.791909054` | +1.12 MiB |
| apk | `com.google.android.as.oss` | updated | `1.0.release.763775935` -> `1.0.release.811839831` | +7.50 MiB |
| apk | `com.mi.appfinder` | updated | `1.1.1` -> `1.5.8` | +4.95 MiB |
| apk | `com.mi.globalminusscreen` | updated | `13.33.42` -> `13.33.45` | +32.0 KiB |
| apk | `com.miui.compass` | updated | `16.1.8.0` -> `16.2.4.0` | +131.4 KiB |
| apk | `com.miui.euicc` | updated | `3.2.2.1` -> `4.0.5.1` | +337.8 KiB |
| apk | `com.miui.huanji` | updated | `4.5.2.4` -> `4.5.4.6` | +1.51 MiB |
| apk | `com.miui.videoplayer` | updated | `2025060103(MiVideo-GROM)` -> `2025060105(MiVideo-GROM)` | -4.35 MiB |
| apk | `com.miui.yellowpage` | updated | `16.202507020` -> `23.0.251030` | +137.3 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.240826` -> `2.0.250708` | +8.0 KiB |
| apk | `com.xiaomi.calendar` | updated | `16.14.2` -> `G-17.0.10` | +585.6 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.18` -> `3.6.7.22` | +116.0 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.4.60` -> `2.4.77` | +12.0 KiB |
| apk | `com.xiaomi.midrop` | updated | `3.46.08` -> `3.47.03` | -5.26 MiB |
| apk | `com.xiaomi.mipicks` | updated | `39.6.6.1` -> `39.8.5.0` | +454.3 KiB |
| apk | `com.xiaomi.mircs` | updated | `15.0.0.2` -> `17.0.0.2` | -871.8 KiB |
| apk | `com.xiaomi.payment` | updated | `1.14.0-global` -> `1.15.0-global` | +4.0 KiB |
| apk | `com.xiaomi.scanner` | updated | `13.2204.15` -> `13.2204.21` | +466.1 KiB |
| apk | `com.xiaomi.smarthome` | updated | `9.10.830` -> `9.10.838` | -124.0 KiB |
| apk | `org.ifaa.aidl.manager` | updated | `1.0.250217` -> `1.0.250812` | 0 B |
| apk | `android.aosp.overlay` | updated | `15` -> `16` | +4.0 KiB |
| apk | `android.aosp.overlay.telephony` | updated | `15` -> `16` | 0 B |
| apk | `android.auto_generated_characteristics_rro` | updated | `15` -> `16` | 0 B |
| apk | `android.autoinstalls.config.Xiaomi.model` | updated | `1` -> `1` | +195 B |
| apk | `android.miui.home.launcher.res` | updated | `15` -> `16` | 0 B |
| apk | `android.miui.overlay` | updated | `15` -> `16` | 0 B |
| apk | `android.miui.overlay.telephony` | updated | `15` -> `16` | 0 B |
| apk | `android.miui.poco.launcher.res` | updated | `15` -> `16` | 0 B |
| apk | `com.android.angle` | updated | `100` -> `100` | +396.0 KiB |
| apk | `com.android.bluetooth.overlay` | updated | `15` -> `16` | 0 B |
| apk | `com.android.camera` | updated | `6.1.000590.1` -> `6.2.000800.1` | -1.60 MiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `15` -> `16` | +77.6 KiB |
| apk | `com.android.chrome` | updated | `131.0.6778.260` -> `140.0.7339.207` | +6.39 MiB |
| apk | `com.android.companiondevicemanager.auto_generated_characteristics_rro` | updated | `15` -> `16` | 0 B |
| apk | `com.android.deskclock` | updated | `16.53.0` -> `17.30.0` | +158.3 KiB |
| apk | `com.android.hotwordenrollment.okgoogle` | updated | `15` -> `16` | +137.1 KiB |
| apk | `com.android.hotwordenrollment.xgoogle` | updated | `15` -> `16` | +101.1 KiB |
| apk | `com.android.imsserviceentitlement` | updated | `15` -> `16` | +521.3 KiB |
| apk | `com.android.inputsettings.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.hole` | updated | `1.0` -> `1.0` | -4.0 KiB |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.waterfall` | updated | `1.0` -> `1.0` | -4.0 KiB |
| apk | `com.android.internal.systemui.navbar.gestural` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.threebutton` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.transparent` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.managedprovisioning.overlay` | updated | `15` -> `16` | 0 B |
| apk | `com.android.networkstack.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.android.nfc` | updated | `15` -> `16` | +5.06 MiB |
| apk | `com.android.overlay.circletosearch` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmscontactprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmssettingprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmssettings` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.systemui` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.phone.auto_generated_characteristics_rro` | updated | `15` -> `16` | +162 B |
| apk | `com.android.phone.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `25.01.20.110` -> `25.10.21.101` | -281.9 KiB |
| apk | `com.android.providers.settings.overlay` | updated | `15` -> `16` | 0 B |
| apk | `com.android.providers.telephony.auto_generated_characteristics_rro` | updated | `15` -> `16` | +8.0 KiB |
| apk | `com.android.providers.telephony.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.android.role.notes.enabled` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.server.telecom.overlay.miui` | updated | `15` -> `16` | +12.0 KiB |
| apk | `com.android.settings.intelligence` | updated | `15` -> `16` | +57.2 KiB |
| apk | `com.android.settings.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.systemui.navigation.bar.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.systemui.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.android.theme.font.notoserifsource` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `2.7.9.15-global` -> `3.0.2.25-global` | -6.26 MiB |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.android.updater` | updated | `8.9.5` -> `9.1.7` | -2.61 MiB |
| apk | `com.android.vending` | updated | `45.0.21-31 [0] [PR] 728331212` -> `48.1.28-31 [0] [PR] 811267161` | +7.67 MiB |
| apk | `com.android.wifi.resources.xiaomi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.bsp.catchlog` | updated | `1.3.0` -> `1.3.7` | +238.0 KiB |
| apk | `com.google.android.accessibility.switchaccess` | updated | `1.15.0.647194712` -> `1.16.1.798952610` | +703.2 KiB |
| apk | `com.google.android.aicore` | updated | `0.stub.618919160` -> `0.stub.oem.aicore_stub_for_android_B_RC02.728786427` | 0 B |
| apk | `com.google.android.apps.docs` | updated | `2.25.007.3.all.alldpi` -> `2.25.380.0.all.alldpi` | +4.24 MiB |
| apk | `com.google.android.apps.maps` | updated | `11.131.0102` -> `25.27.04.777251107` | +10.36 MiB |
| apk | `com.google.android.apps.photos` | updated | `7.13.0.716414472` -> `7.47.0.810631069` | +16.43 MiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.695429499` -> `1.0.802985534` | +2.61 MiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2024.11.28.700966009.0-release_gms` -> `2025.08.06.791860033.0-release_gms` | +1.99 MiB |
| apk | `com.google.android.apps.tachyon` | updated | `283.0.713749631.duo.android_20241208.16_p6` -> `326.0.810633361.duo.android_20250922.02_p1` | +12.51 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.20.694338799 (674697)` -> `1.32.800272665 (762847)` | +2.23 MiB |
| apk | `com.google.android.apps.youtube.music` | updated | `7.16.52` -> `8.38.52` | +14.48 MiB |
| apk | `com.google.android.cellbroadcastreceiver.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.google.android.cellbroadcastservice.overlay.miui` | updated | `15` -> `16` | 0 B |
| apk | `com.google.android.configupdater` | updated | `15-12154782` -> `16-13928101` | -178.8 KiB |
| apk | `com.google.android.gm` | updated | `2025.01.05.715468168.Release` -> `2025.09.22.811856720.Release` | +11.00 MiB |
| apk | `com.google.android.gms` | updated | `25.10.36 (260400-739992411)` -> `25.38.30 (260400-807569344)` | +17.80 MiB |
| apk | `com.google.android.gms.supervision` | updated | `0.1.stub` -> `1.0.800961816.phone` | +27.96 MiB |
| apk | `com.google.android.googlequicksearchbox` | updated | `16.13.42.ve.arm64` -> `16.41.36.ve.arm64` | -26.40 MiB |
| apk | `com.google.android.inputmethod.latin` | updated | `14.8.05.686567880-release-arm64-v8a` -> `16.0.5.804347959-release-arm64-v8a` | +5.05 MiB |
| apk | `com.google.android.marvin.talkback` | updated | `15.1.0.693631415` -> `16.1.0.808839780` | +4.34 MiB |
| apk | `com.google.android.modulemetadata` | updated | `2025-03-01S+` -> `2025-09-01S+` | 0 B |
| apk | `com.google.android.onetimeinitializer` | updated | `15-12154782` -> `16-13928101` | +828.7 KiB |
| apk | `com.google.android.overlay.devicelockcontroller` | updated | `1.0` -> `1.0` | -4.0 KiB |
| apk | `com.google.android.overlay.gmsconfig.common` | updated | `1.0` -> `1.0` | -4.0 KiB |
| apk | `com.google.android.overlay.gmsconfig.geotz` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.gsa` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.personalsafety` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.photos` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.captiveportallogin.forframework` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.documentsui` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.ext.services` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.healthfitness.forframework` | updated | `1.0` -> `1.0` | -4.0 KiB |
| apk | `com.google.android.overlay.modules.modulemetadata.forframework` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.permissioncontroller` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.permissioncontroller.forframework` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.partnersetup` | updated | `100.642292252` -> `100.773392826` | +148.0 KiB |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.543610-stub` -> `1.2.551000-stub` | -7.9 KiB |
| apk | `com.google.android.syncadapters.calendar` | updated | `2024.14.0-622676295-release` -> `2025.10.0-735189449-release` | +114.9 KiB |
| apk | `com.google.android.trichromelibrary` | updated | `131.0.6778.260` -> `140.0.7339.207` | +12.01 MiB |
| ... | `... and 221 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+333 / -196 / 415 DT_NEEDED changed, 1632 symbol ABI changed, 486 rebuilt)</summary>

- Added `odm/bin/hw/vendor.xiaomi.hardware.seaaudio-service` (aarch64)
- Added `odm/lib/vendor.xiaomi.hardware.misauth-V1-ndk.so` (arm)
- Added `odm/lib64/camera/plugins/com.xiaomi.plugin.heifedit.so` (aarch64)
- Added `odm/lib64/libcameraheif.so` (aarch64)
- Added `odm/lib64/vendor.xiaomi.hardware.misauth-V1-ndk.so` (aarch64)
- Added `odm/lib64/vendor.xiaomi.hardware.seaaudio-V1-ndk.so` (aarch64)
- Added `product/lib/libc++.so` (arm)
- Added `product/lib/libframesequence.so` (arm)
- Added `product/lib/libgiftranscode.so` (arm)
- Added `product/lib64/libc++.so` (aarch64)
- Added `product/lib64/libframesequence.so` (aarch64)
- Added `product/lib64/libgiftranscode.so` (aarch64)
- Added `system/system/bin/aconfigd-system` (aarch64)
- Added `system/system/bin/alloctop` (aarch64)
- Added `system/system/bin/cpu-target-features` (aarch64)
- Added `system/system/bin/pbtombstone` (aarch64)
- Added `system/system/bin/prefetch` (aarch64)
- Added `system/system/bin/spkcal` (aarch64)
- Added `system/system/bin/tinycap` (aarch64)
- Added `system/system/bin/tinyhostless` (aarch64)
- Added `system/system/bin/tinymix` (aarch64)
- Added `system/system/bin/tinypcminfo` (aarch64)
- Added `system/system/bin/tinyplay` (aarch64)
- Added `system/system/lib/aconfig_view_accessibility_flags_c_lib.so` (arm)
- Added `system/system/lib/android.adpf.sessionmanager_aidl-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.common-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.core-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.core.sounddose-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.sounddose-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.common-V2-cpp.so` (arm)
- Added `system/system/lib/android.hardware.common.fmq-V1-cpp.so` (arm)
- Added `system/system/lib/android.hardware.drm.common-V1-ndk.so` (arm)
- Added `system/system/lib/android.hardware.gnss-V6-cpp.so` (arm)
- Added `system/system/lib/android.hardware.graphics.common-V6-ndk.so` (arm)
- Added `system/system/lib/android.hardware.graphics.composer3-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.power-V6-ndk.so` (arm)
- Added `system/system/lib/android.hardware.radio-V4-ndk.so` (arm)
- Added `system/system/lib/android.hardware.secure_element-V1-ndk.so` (arm)
- Added `system/system/lib/android.hardware.sensors-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.thermal-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.tv.input-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.tv.tuner-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.vibrator-V3-ndk.so` (arm)
- Added `system/system/lib/android.media.audio.common.types-V4-cpp.so` (arm)
- Added `system/system/lib/android.media.audio.common.types-V4-ndk.so` (arm)
- Added `system/system/lib/android.media.audio.eraser.types-V1-ndk.so` (arm)
- Added `system/system/lib/android.os.statsbootstrap_aidl-cpp.so` (arm)
- Added `system/system/lib/android.os.vibrator.flags-aconfig-cc.so` (arm)
- Added `system/system/lib/av-audio-types-aidl-ndk.so` (arm)
- ... and 283 more added binaries in diff JSON
- Removed `odm/lib64/temp/libMiPhotoFilter.so` (aarch64)
- Removed `odm/lib64/temp/libminikin.xiaomi.so` (aarch64)
- Removed `odm/lib64/temp/librendercore.so` (aarch64)
- Removed `system/system/bin/aconfigd` (aarch64)
- Removed `system/system/bin/fsverity_init` (aarch64)
- Removed `system/system/bin/printflags` (aarch64)
- Removed `system/system/bin/trace_redactor` (aarch64)
- Removed `system/system/bin/uprobestats` (aarch64)
- Removed `system/system/lib/android.hardware.audio.common-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.common@5.0-util.so` (arm)
- Removed `system/system/lib/android.hardware.audio.common@5.0.so` (arm)
- Removed `system/system/lib/android.hardware.audio.core-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.core.sounddose-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.effect-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio.effect@5.0-util.so` (arm)
- Removed `system/system/lib/android.hardware.audio.effect@5.0.so` (arm)
- Removed `system/system/lib/android.hardware.audio.sounddose-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.audio@5.0-util.so` (arm)
- Removed `system/system/lib/android.hardware.audio@5.0.so` (arm)
- Removed `system/system/lib/android.hardware.gnss-V3-cpp.so` (arm)
- Removed `system/system/lib/android.hardware.graphics.common-V5-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.graphics.composer3-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.power-V5-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.radio-V3-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.sensors-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.thermal-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.tv.input-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.tv.tuner-V2-ndk.so` (arm)
- Removed `system/system/lib/android.hardware.vibrator-V2-cpp.so` (arm)
- Removed `system/system/lib/android.hardware.vibrator@1.0.so` (arm)
- Removed `system/system/lib/android.hardware.vibrator@1.1.so` (arm)
- Removed `system/system/lib/android.hardware.vibrator@1.2.so` (arm)
- Removed `system/system/lib/android.hardware.vibrator@1.3.so` (arm)
- Removed `system/system/lib/android.media.audio.common.types-V5-cpp.so` (arm)
- Removed `system/system/lib/android.media.audio.common.types-V5-ndk.so` (arm)
- Removed `system/system/lib/av-audio-types-aidl-V1-ndk.so` (arm)
- Removed `system/system/lib/libaudiohal@5.0.so` (arm)
- Removed `system/system/lib/libcups.so` (arm)
- Removed `system/system/lib/libhidcommand_jni.so` (arm)
- Removed `system/system/lib/libjni_deviceAsWebcam.so` (arm)
- Removed `system/system/lib/liblayers_proto.so` (arm)
- Removed `system/system/lib/libmicontinuity_sdk.so` (arm)
- Removed `system/system/lib/libprintspooler_jni.so` (arm)
- Removed `system/system/lib/libuinputcommand_jni.so` (arm)
- Removed `system/system/lib/libvideorecoverystub.so` (arm)
- Removed `system/system/lib/libwfds.so` (arm)
- Removed `system/system/lib/libyuv.so` (arm)
- Removed `system/system/lib/vendor.xiaomi.hardware.bgservice@1.0.so` (arm)
- Removed `system/system/lib64/android.hardware.audio.common-V3-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.common@5.0-util.so` (aarch64)
- ... and 146 more removed binaries in diff JSON
- Dependencies changed `odm/bin/mrmd_mitee`: +vendor.xiaomi.hardware.misauth-V1-ndk.so
- Dependencies changed `odm/bin/mtd_mitee`: -libbase.so
- Dependencies changed `odm/bin/payjoyca`: +libbinder.so
- Dependencies changed `odm/bin/payjoyca_test`: +libbinder.so
- Dependencies changed `odm/lib/libmiriskmanager_mitee.so`: +vendor.xiaomi.hardware.misauth-V1-ndk.so
- Dependencies changed `odm/lib/libmpayjoy.so`: +libbinder.so
- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.videofilter.so`: +libMiPhotoFilter.so; -libMiVideoFilter.so
- Dependencies changed `odm/lib64/camera/plugins/com.xiaomi.plugin.watermark.so`: +libMiPhotoFilter.so
- Dependencies changed `odm/lib64/libmiriskmanager_mitee.so`: +vendor.xiaomi.hardware.misauth-V1-ndk.so
- Dependencies changed `odm/lib64/libmpayjoy.so`: +libbinder.so
- Dependencies changed `system/system/bin/abb`: +libprocessgroup.so
- Dependencies changed `system/system/bin/aflags`: -libaconfig_device_paths.dylib.so,libaconfig_rust_proto.dylib.so,libaconfig_storage_file.dylib.so,libaconfig_storage_protos.dylib.so,libclap.dylib.so,libclap_lex.dylib.so,libnix.dylib.so,libprotobuf.dylib.so,libregex.dylib.so
- Dependencies changed `system/system/bin/apexd`: +apexd_flags_c_lib.so,libfs_mgr.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/atrace`: -libpdx_default_transport.so
- Dependencies changed `system/system/bin/audioserver`: +android.hardware.audio.core.sounddose-V3-ndk.so,android.media.audio-aconfig-cc.so,android.media.audio.common.types-V4-cpp.so,audio-permission-aidl-cpp.so,com.android.media.audioserver-aconfig-cc.so,libaudiopermission.so,libdynamicaudiolog.so,libeffectsconfig.so,libmisight.so,soc_flags_lib_cc.so; -android.hardware.audio.core.sounddose-V2-ndk.so,android.media.audio.common.types-V5-cpp.so,libmedia.so,libvoicechange.so,vendor.dolby_3_8_5.hardware.dms@2.0.so
- Dependencies changed `system/system/bin/bpfloader`: +libandroid_logger.dylib.so,libanyhow.dylib.so,libbpf.so,libbpf_android.so,liblibbpf_rs.dylib.so,liblog_rust.dylib.so,libstd.dylib.so; -libbase.so,libc++.so,libdl.so,liblog.so,libm.so
- Dependencies changed `system/system/bin/cameraserver`: +android.hardware.common-V2-cpp.so,android.hardware.common.fmq-V1-cpp.so,android.hardware.graphics.common-V6-ndk.so,libguiflags.so,libtinyxml2.so; -android.companion.virtualdevice.flags-aconfig-cc.so,android.hardware.graphics.common-V5-ndk.so
- Dependencies changed `system/system/bin/credstore`: +android.hardware.security.keymint-V4-ndk.so; -android.hardware.security.keymint-V3-ndk.so
- Dependencies changed `system/system/bin/debuggerd`: +libprocessgroup.so
- Dependencies changed `system/system/bin/dump.erofs`: -libc++.so
- Dependencies changed `system/system/bin/fsck.erofs`: -libc++.so
- Dependencies changed `system/system/bin/gatekeeperd`: +android.hardware.security.keymint-V4-ndk.so; -android.hardware.security.keymint-V3-ndk.so
- Dependencies changed `system/system/bin/gpuservice`: +gpuservice_multiuser_flags_c_lib.so,libaconfig_storage_read_api_cc.so,libprotobuf-cpp-lite.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/gsid`: -libprocessgroup.so
- Dependencies changed `system/system/bin/hw/android.system.suspend-service`: +libaconfig_storage_read_api_cc.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/init`: +libkeyutils.so,soc_flags_lib_cc.so; -libhidl-gen-utils.so
- Dependencies changed `system/system/bin/keystore_cli_v2`: +android.system.keystore2-V5-ndk.so; -android.system.keystore2-V4-ndk.so
- Dependencies changed `system/system/bin/lpdumpd`: -libsnapshot.so
- Dependencies changed `system/system/bin/mediaserver32`: +libaconfig_storage_read_api_cc.so,libbase.so,libbinder_ndk.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/mediaserver64`: +libaconfig_storage_read_api_cc.so,libbase.so,libbinder_ndk.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/mkfs.erofs`: -libc++.so
- Dependencies changed `system/system/bin/ndc`: +netd_aidl_interface-V17-cpp.so; -netd_aidl_interface-V15-cpp.so
- Dependencies changed `system/system/bin/netd`: +netd_aidl_interface-V17-cpp.so; -netd_aidl_interface-V15-cpp.so
- Dependencies changed `system/system/bin/otapreopt_chroot`: +libfs_mgr.so
- Dependencies changed `system/system/bin/prng_seeder`: +libanstyle.dylib.so,libclap_builder.dylib.so,librustutils.dylib.so; -libclap.dylib.so,libcutils.so
- Dependencies changed `system/system/bin/screencap`: +libhwui.so
- Dependencies changed `system/system/bin/servicemanager`: +libperfetto_c.so
- Dependencies changed `system/system/bin/sfdo`: +libclap_builder.dylib.so; -libclap.dylib.so,libonce_cell.dylib.so
- Dependencies changed `system/system/bin/sgdisk`: +liblog.so
- Dependencies changed `system/system/bin/storaged`: +android.hardware.health-V4-ndk.so; -android.hardware.health-V3-ndk.so
- Dependencies changed `system/system/bin/surfaceflinger`: +android.adpf.sessionmanager_aidl-ndk.so,android.hardware.drm.common-V1-ndk.so,android.hardware.graphics.allocator-V2-ndk.so,android.hardware.graphics.common-V6-ndk.so,android.hardware.graphics.composer3-V4-ndk.so,android.os.flags-aconfig-cc-host.so,libcrypto.so,libstatslog_surfaceflinger.so,libtracing_perfetto.so,libutilscallstack.so,libvndksupport.so,vendor.mediatek.framework.mtksf_ext-V9-ndk.so; -android.hardware.graphics.composer3-V3-ndk.so,android.hardware.power-V5-ndk.so,libmstylus.so,vendor.mediatek.framework.mtksf_ext-V4-ndk.so
- Dependencies changed `system/system/bin/toybox`: -libprocessgroup.so
- Dependencies changed `system/system/bin/update_engine`: +libupdate_engine_stable-V3-cpp.so; -libupdate_engine_stable-V2-cpp.so
- Dependencies changed `system/system/bin/update_engine_client`: +libbase.so
- Dependencies changed `system/system/bin/virtual_camera`: +android.companion.virtualdevice.flags-aconfig-cc.so
- Dependencies changed `system/system/bin/vold`: +android.system.keystore2-V5-ndk.so,libkeyutils.so,liblp.so; -android.system.keystore2-V4-ndk.so
- Dependencies changed `system/system/bin/vold_prepare_subdirs`: +libmisight.so
- Dependencies changed `system/system/bin/wificond`: +android.system.keystore2-V5-ndk.so; -android.system.keystore2-V4-ndk.so
- Dependencies changed `system/system/bin/ziptool`: +liblog.so
- Dependencies changed `system/system/lib/aaudio-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/aconfig_mediacodec_flags_c_lib.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/aconfig_text_flags_c_lib.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/android.companion.virtualdevice.flags-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/android.database.sqlite-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/android.frameworks.sensorservice-V1-ndk.so`: +android.hardware.sensors-V3-ndk.so; -android.hardware.sensors-V2-ndk.so
- Dependencies changed `system/system/lib/android.hardware.drm-V1-ndk.so`: +android.hardware.drm.common-V1-ndk.so
- Dependencies changed `system/system/lib/android.hardware.graphics.allocator-V2-ndk.so`: +android.hardware.graphics.common-V6-ndk.so; -android.hardware.graphics.common-V5-ndk.so
- Dependencies changed `system/system/lib/android.media.audiopolicy-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/android.os.flags-aconfig-cc-host.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/android.os.flags-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/android_location_flags_c_lib.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/audioclient-types-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/audioflinger-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/audiopolicy-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so,volumegroupcallback-aidl-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/audiopolicy-types-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/av-types-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/camera_platform_flags_c_lib.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/com.android.media.aaudio-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/com.android.media.audio-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/com.android.media.audioclient-aconfig-cc.so`: -server_configurable_flags.so
- Dependencies changed `system/system/lib/effect-aidl-cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/graphicbuffersource-aidl-ndk.so`: +android.hardware.graphics.common-V6-ndk.so; -android.hardware.graphics.common-V5-ndk.so
- Dependencies changed `system/system/lib/libEGL.so`: +libaconfig_storage_read_api_cc.so,libegl_flags.so,libz.so
- Dependencies changed `system/system/lib/libaaudio.so`: +libaudiofoundation.so
- Dependencies changed `system/system/lib/libaaudio_internal.so`: +android.media.audio.common.types-V4-cpp.so,libaudiofoundation.so,libbase.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/libadbd_fs.so`: +libprocessgroup.so
- Dependencies changed `system/system/lib/libandroid.so`: +android.hardware.power-V6-ndk.so,dynamic_instrumentation_manager_aidl-cpp.so; -android.hardware.power-V5-ndk.so
- Dependencies changed `system/system/lib/libandroid_runtime.so`: +android.hardware.common-V2-cpp.so,android.hardware.common-V2-ndk.so,android.hardware.common.fmq-V1-cpp.so,android.hardware.common.fmq-V1-ndk.so,android.media.audio.common.types-V4-cpp.so,camera_platform_flags_c_lib.so,libaconfig_storage_read_api_cc.so,libdebugstore_cxx.so,libfmq.so,libmediautils.so,libxqos.so,soc_flags_lib_cc.so,volumegroupcallback-aidl-cpp.so; -android.media.audio.common.types-V5-cpp.so
- Dependencies changed `system/system/lib/libandroid_servers.so`: +android.hardware.gnss-V6-cpp.so,android.hardware.graphics.common-V6-ndk.so,android.hardware.power-V6-ndk.so,android.hardware.thermal-V3-ndk.so,android.hardware.tv.input-V3-ndk.so,android.hardware.vibrator-V3-ndk.so,android.os.vibrator.flags-aconfig-cc.so,android_location_flags_c_lib.so; -android.hardware.gnss-V3-cpp.so,android.hardware.graphics.common-V5-ndk.so,android.hardware.power-V5-ndk.so,android.hardware.thermal-V2-ndk.so,android.hardware.tv.input-V2-ndk.so,android.hardware.vibrator-V2-cpp.so,android.hardware.vibrator@1.0.so,android.hardware.vibrator@1.1.so,android.hardware.vibrator@1.2.so,android.hardware.vibrator@1.3.so
- Dependencies changed `system/system/lib/libaudio_aidl_conversion_common_cpp.so`: +android.media.audio.common.types-V4-cpp.so; -android.media.audio.common.types-V5-cpp.so
- ... and 335 more dependency changes in diff JSON
- Symbols changed `system_ext/lib/libsurfaceflinger.so`: -exports (8116): `SkFibonacci47`, `_Z10SkSqrtBitsii`, `_Z10SkStrSplitPKcS0_14SkStrSplitModePN12skia_private6TArrayI8SkStringLb1EEE`, `_Z10sk_fmunmapPKvj`, `_Z10valid_namePKc`, `_Z11SkAstcBlock24SkTextureCompressionType`, `_Z11SkTabStringRK8SkStringi`, `_Z11sk_fgetsizeP7__sFILE` (+8108 more in diff JSON); +imports (186): `SHA256_Final`, `SHA256_Init`, `SHA256_Update`, `_Z25AIBinder_toPlatformBinderP8AIBinder`, `_ZN16tracing_perfetto10traceBeginEyPKc`, `_ZN16tracing_perfetto12isTagEnabledEy`, `_ZN16tracing_perfetto12traceCounterEyPKcx`, `_ZN16tracing_perfetto12traceInstantEyPKc` (+178 more in diff JSON); +exports (1504): `_Z13SkPMColorGetAj`, `_Z13SkPMColorGetBj`, `_Z13SkPMColorGetGj`, `_Z13SkPMColorGetRj`, `_Z16SkPMColorSetARGBhhhh`, `_Z29SkYUVColorSpaceIsLimitedRange15SkYUVColorSpace`, `_ZGVN4aidl6vendor8mediatek9framework9mtksf_ext16ICamCropCallback4hashE`, `_ZGVZN7android11FenceTracer23trackRetrigPresentFenceERKNS_2spINS_5FenceEEERKNSt3__110shared_ptrINS_9FenceTimeEEEE20trackWfdPresentFence` (+1496 more in diff JSON); -imports (34): `_ZN5folme12ManualEngineC1Ev`, `_ZN7android10VectorImpl11setCapacityEj`, `_ZN7android10VectorImpl4pushEPKv`, `_ZN7android10VectorImpl5clearEv`, `_ZN7android12ConsumerBaseC2ERKNS_2spINS_22IGraphicBufferConsumerEEEb`, `_ZN7android14SurfaceFlinger10StylusModeEv`, `_ZN7android14SurfaceFlinger12setupMstylusEPNS_5LayerE`, `_ZN7android14SurfaceFlinger21setIsMstylusSupportedEb` (+26 more in diff JSON)
- Symbols changed `system_ext/lib64/libsurfaceflinger.so`: -exports (8116): `SkFibonacci47`, `_Z10SkSqrtBitsii`, `_Z10SkStrSplitPKcS0_14SkStrSplitModePN12skia_private6TArrayI8SkStringLb1EEE`, `_Z10sk_fmunmapPKvm`, `_Z10valid_namePKc`, `_Z11SkAstcBlock24SkTextureCompressionType`, `_Z11SkTabStringRK8SkStringi`, `_Z11sk_fgetsizeP7__sFILE` (+8108 more in diff JSON); +imports (185): `SHA256_Final`, `SHA256_Init`, `SHA256_Update`, `_Z25AIBinder_toPlatformBinderP8AIBinder`, `_ZN16tracing_perfetto10traceBeginEmPKc`, `_ZN16tracing_perfetto12isTagEnabledEm`, `_ZN16tracing_perfetto12traceCounterEmPKcl`, `_ZN16tracing_perfetto12traceInstantEmPKc` (+177 more in diff JSON); +exports (1444): `_Z13SkPMColorGetAj`, `_Z13SkPMColorGetBj`, `_Z13SkPMColorGetGj`, `_Z13SkPMColorGetRj`, `_Z16SkPMColorSetARGBhhhh`, `_Z29SkYUVColorSpaceIsLimitedRange15SkYUVColorSpace`, `_ZGVN4aidl6vendor8mediatek9framework9mtksf_ext16ICamCropCallback4hashE`, `_ZGVZN7android11FenceTracer23trackRetrigPresentFenceERKNS_2spINS_5FenceEEERKNSt3__110shared_ptrINS_9FenceTimeEEEE20trackWfdPresentFence` (+1436 more in diff JSON); -imports (34): `_ZN5folme12ManualEngineC1Ev`, `_ZN7android10VectorImpl11setCapacityEm`, `_ZN7android10VectorImpl4pushEPKv`, `_ZN7android10VectorImpl5clearEv`, `_ZN7android12ConsumerBaseC2ERKNS_2spINS_22IGraphicBufferConsumerEEEb`, `_ZN7android14SurfaceFlinger10StylusModeEv`, `_ZN7android14SurfaceFlinger12setupMstylusEPNS_5LayerE`, `_ZN7android14SurfaceFlinger21setIsMstylusSupportedEb` (+26 more in diff JSON)
- Symbols changed `system_ext/lib/libtflite_mtk.mtk.so`: -exports (4732): `ANeuroPilotTFLiteCustomOp_getUserData`, `ANeuroPilotTFLite_bindToDeivce`, `ANeuroPilotTFLite_getTensor`, `ANeuroPilotTFLite_getTensorByIndex`, `ANeuroPilotTFLite_setAllowFp16PrecisionForFp32`, `ANeuroPilotTFLite_setExecParallel`, `AbslInternalMutexYield_lts_20230125`, `AbslInternalPerThreadSemPost_lts_20230125` (+4724 more in diff JSON); +imports (88): `__assert2`, `__ctype_get_mb_cur_max`, `__register_atfork`, `__sF`, `aligned_alloc`, `ceilf`, `closelog`, `dl_unwind_find_exidx` (+80 more in diff JSON); +exports (9): `ANeuroPilotTFLiteOptions_setBlackWhiteListsOptions`, `ANeuroPilotTFLiteOptions_setEnableExternalCpuDelegate`, `ANeuroPilotTFLiteOptions_setOperationCheckMode`, `ANeuroPilotTFLiteOptions_setSystemControlConfig`, `ANeuroPilotTFLite_getTensorAllocationType`, `ANeuroPilotTFLite_getTensorIndex`, `ANeuroPilotTFLite_getTensorQuantizeParams`, `ANeuroPilotTFLite_parseWithBuffer` (+1 more in diff JSON); -imports (190): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEj`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNKSt9exception4whatEv`, `_ZNSt11logic_errorC2EPKc` (+182 more in diff JSON)
- Symbols changed `system_ext/lib/libtflite_mtk.so`: -exports (4648): `ANeuroPilotTFLiteCustomOp_getUserData`, `ANeuroPilotTFLite_bindToDeivce`, `ANeuroPilotTFLite_getTensor`, `ANeuroPilotTFLite_getTensorByIndex`, `ANeuroPilotTFLite_setAllowFp16PrecisionForFp32`, `ANeuroPilotTFLite_setExecParallel`, `AbslInternalMutexYield_lts_20230125`, `AbslInternalPerThreadSemPost_lts_20230125` (+4640 more in diff JSON); +imports (88): `__assert2`, `__ctype_get_mb_cur_max`, `__register_atfork`, `__sF`, `aligned_alloc`, `ceilf`, `closelog`, `dl_unwind_find_exidx` (+80 more in diff JSON); +exports (9): `ANeuroPilotTFLiteOptions_setBlackWhiteListsOptions`, `ANeuroPilotTFLiteOptions_setEnableExternalCpuDelegate`, `ANeuroPilotTFLiteOptions_setOperationCheckMode`, `ANeuroPilotTFLiteOptions_setSystemControlConfig`, `ANeuroPilotTFLite_getTensorAllocationType`, `ANeuroPilotTFLite_getTensorIndex`, `ANeuroPilotTFLite_getTensorQuantizeParams`, `ANeuroPilotTFLite_parseWithBuffer` (+1 more in diff JSON); -imports (190): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEj`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNKSt9exception4whatEv`, `_ZNSt11logic_errorC2EPKc` (+182 more in diff JSON)
- Symbols changed `system_ext/lib64/libtflite_mtk.mtk.so`: -exports (3946): `ANeuroPilotTFLiteCustomOp_getUserData`, `ANeuroPilotTFLite_bindToDeivce`, `ANeuroPilotTFLite_getTensor`, `ANeuroPilotTFLite_getTensorByIndex`, `ANeuroPilotTFLite_setAllowFp16PrecisionForFp32`, `ANeuroPilotTFLite_setExecParallel`, `AbslInternalMutexYield_lts_20230125`, `AbslInternalPerThreadSemPost_lts_20230125` (+3938 more in diff JSON); +imports (81): `__assert2`, `__ctype_get_mb_cur_max`, `__register_atfork`, `__sF`, `aligned_alloc`, `closelog`, `dl_iterate_phdr`, `eglBindAPI` (+73 more in diff JSON); +exports (9): `ANeuroPilotTFLiteOptions_setBlackWhiteListsOptions`, `ANeuroPilotTFLiteOptions_setEnableExternalCpuDelegate`, `ANeuroPilotTFLiteOptions_setOperationCheckMode`, `ANeuroPilotTFLiteOptions_setSystemControlConfig`, `ANeuroPilotTFLite_getTensorAllocationType`, `ANeuroPilotTFLite_getTensorIndex`, `ANeuroPilotTFLite_getTensorQuantizeParams`, `ANeuroPilotTFLite_parseWithBuffer` (+1 more in diff JSON); -imports (187): `_Unwind_Resume`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNKSt9exception4whatEv` (+179 more in diff JSON)
- Symbols changed `system_ext/lib64/libtflite_mtk.so`: -exports (3862): `ANeuroPilotTFLiteCustomOp_getUserData`, `ANeuroPilotTFLite_bindToDeivce`, `ANeuroPilotTFLite_getTensor`, `ANeuroPilotTFLite_getTensorByIndex`, `ANeuroPilotTFLite_setAllowFp16PrecisionForFp32`, `ANeuroPilotTFLite_setExecParallel`, `AbslInternalMutexYield_lts_20230125`, `AbslInternalPerThreadSemPost_lts_20230125` (+3854 more in diff JSON); +imports (81): `__assert2`, `__ctype_get_mb_cur_max`, `__register_atfork`, `__sF`, `aligned_alloc`, `closelog`, `dl_iterate_phdr`, `eglBindAPI` (+73 more in diff JSON); +exports (9): `ANeuroPilotTFLiteOptions_setBlackWhiteListsOptions`, `ANeuroPilotTFLiteOptions_setEnableExternalCpuDelegate`, `ANeuroPilotTFLiteOptions_setOperationCheckMode`, `ANeuroPilotTFLiteOptions_setSystemControlConfig`, `ANeuroPilotTFLite_getTensorAllocationType`, `ANeuroPilotTFLite_getTensorIndex`, `ANeuroPilotTFLite_getTensorQuantizeParams`, `ANeuroPilotTFLite_parseWithBuffer` (+1 more in diff JSON); -imports (187): `_Unwind_Resume`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNKSt9exception4whatEv` (+179 more in diff JSON)
- Symbols changed `system/system/lib64/libprotobuf.dylib.so`: -exports (1203): `_RNvMNtCsl6PVfGnnOwv_8protobuf11cached_sizeNtB2_10CachedSize3get`, `_RNvMNtCsl6PVfGnnOwv_8protobuf11cached_sizeNtB2_10CachedSize3set`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_bytes`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_float`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int32`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int64`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10skip_field` (+1195 more in diff JSON); +imports (132): `_RNvCsaOOYTgMzZci_5bytes13panic_advance`, `_RNvMNtCsaOOYTgMzZci_5bytes5bytesNtB2_5Bytes15copy_from_slice`, `_RNvMNtCsaOOYTgMzZci_5bytes5bytesNtB2_5Bytes9split_off`, `_RNvMNtCsaOOYTgMzZci_5bytes9bytes_mutNtB2_8BytesMut13reserve_inner`, `_RNvMNtCskdRUI4vCKvA_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCskdRUI4vCKvA_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtNtCs3RlKcXTUwah_16protobuf_support5lexer9tokenizerNtB2_9Tokenizer10next_ident`, `_RNvMNtNtCs3RlKcXTUwah_16protobuf_support5lexer9tokenizerNtB2_9Tokenizer10syntax_eof` (+124 more in diff JSON); +exports (1138): `_RNvMNtCs8LavjPUTXsQ_8protobuf11cached_sizeNtB2_10CachedSize3get`, `_RNvMNtCs8LavjPUTXsQ_8protobuf11cached_sizeNtB2_10CachedSize3set`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_bytes`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_float`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int32`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int64`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10skip_field` (+1130 more in diff JSON); -imports (125): `_RNvMNtCsa9qxrgnFSTL_5bytes5bytesNtB2_5Bytes15copy_from_slice`, `_RNvMNtCsa9qxrgnFSTL_5bytes5bytesNtB2_5Bytes9split_off`, `_RNvMNtCsa9qxrgnFSTL_5bytes9bytes_mutNtB2_8BytesMut13reserve_inner`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtNtCs3hDuGUGHm84_16protobuf_support5lexer9tokenizerNtB2_9Tokenizer10next_ident`, `_RNvMNtNtCs3hDuGUGHm84_16protobuf_support5lexer9tokenizerNtB2_9Tokenizer10syntax_eof`, `_RNvMNtNtCs3hDuGUGHm84_16protobuf_support5lexer9tokenizerNtB2_9Tokenizer12next_int_lit` (+117 more in diff JSON)
- Symbols changed `system/system/lib64/libstd.dylib.so`: -exports (1289): `_RNvCs9TLMAgDqO47_14rustc_demangle12try_demangle`, `_RNvCs9TLMAgDqO47_14rustc_demangle8demangle`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String11try_reserve`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12from_utf16be`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12from_utf16le`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12insert_bytes`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String14into_raw_parts` (+1281 more in diff JSON); +imports (1): `posix_memalign`; +exports (1388): `_RNvCs43UQcZlgAqA_14rustc_demangle12try_demangle`, `_RNvCs43UQcZlgAqA_14rustc_demangle8demangle`, `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File15set_permissions`, `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File7set_len`, `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File8metadata`, `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File8sync_all`, `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File9set_times`, `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File9sync_data` (+1380 more in diff JSON); -imports (4): `bsd_signal`, `log`, `logf`, `memalign`
- Symbols changed `system_ext/lib/libvow_ap_train_nnnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib/libvow_ap_train_trip_nnnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib/libvow_ap_train_trip_znnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib/libvow_ap_train_znnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib64/libvow_ap_train_nnnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib64/libvow_ap_train_trip_nnnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib64/libvow_ap_train_trip_znnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system_ext/lib64/libvow_ap_train_znnn.so`: -exports (1130): `ANTI_CMD_LOWER_TH`, `ANTI_CMD_LOWER_TH_p2`, `ANTI_CMD_UPPER_TH`, `ANTI_CMD_UPPER_TH_p2`, `AdptHMM_model_parser2_p2`, `AndrewReadPCM_p2`, `ApplyDGgain_p2`, `ApplyFIR_p2` (+1122 more in diff JSON); +imports (1): `__cxa_guard_abort`; +exports (305): `_Z10DumpAugPcmP9TrainDataPKc`, `_Z10DumpPadPcmP9TrainDataiPKcb`, `_Z10DumpRawPcmP9TrainDataiPKcb`, `_Z10Model_EvalP5ModelP24FeatureExtractionResultsP7Featureb`, `_Z10mem_rewindP6MemBuf`, `_Z11Model_ResetP5Model`, `_Z11Printer_pidi`, `_Z11RegUtt_initP6RegUtt` (+297 more in diff JSON); -imports (30): `__strlen_chk`, `atof`, `atoi`, `closedir`, `dirname`, `exit`, `exp`, `fgets` (+22 more in diff JSON)
- Symbols changed `system/system/lib64/libandroid_gui.dylib.so`: -exports (866): `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui12IFpsListenerNtB4_13BpFpsListener26build_parcel_onFpsReported`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui12IFpsListenerNtB4_13BpFpsListener27read_response_onFpsReported`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer23build_parcel_onPullAtom`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer24read_response_onPullAtom`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer25build_parcel_bootFinished`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer25build_parcel_setPowerMode`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer26build_parcel_captureLayers`, `_RNvMs_NtNtNtNtCs8ZDgQYHydYl_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer26build_parcel_setDebugFlash` (+858 more in diff JSON); +imports (91): `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync5mutex5futexNtB2_5Mutex14lock_contended`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync5mutex5futexNtB2_5Mutex4wake`, `_RNvMs0_NtCsg8s7oPYrYxu_6binder5errorNtB5_6Status13new_exception`, `_RNvMs0_NtCsg8s7oPYrYxu_6binder5errorNtB5_6Status5is_ok`, `_RNvMs0_NtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync4once5futexNtB5_4Once4call`, `_RNvMs1_NtCsg8s7oPYrYxu_6binder5proxyNtB5_9SpIBinder8from_raw`, `_RNvMs1_NtCsg8s7oPYrYxu_6binder5proxyNtB5_9SpIBinder9get_class`, `_RNvMs2_NtCsg8s7oPYrYxu_6binder6binderNtB5_14InterfaceClass14get_descriptor` (+83 more in diff JSON); +exports (1053): `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui12IFpsListenerNtB4_13BpFpsListener26build_parcel_onFpsReported`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui12IFpsListenerNtB4_13BpFpsListener27read_response_onFpsReported`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui13IJankListenerNtB4_14BpJankListener23build_parcel_onJankData`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui13IJankListenerNtB4_14BpJankListener24read_response_onJankData`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer23build_parcel_onPullAtom`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer24read_response_onPullAtom`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer25build_parcel_bootFinished`, `_RNvMs_NtNtNtNtCs5KfdIqWMHei_11android_gui4aidl7android3gui16ISurfaceComposerNtB4_17BpSurfaceComposer25build_parcel_setPowerMode` (+1045 more in diff JSON); -imports (98): `AIBinder_Class_setHandleShellCommand`, `_RNvMNtNtNtNtCsgTLuu8FROG9_3std3sys4sync5mutex5futexNtB2_5Mutex14lock_contended`, `_RNvMNtNtNtNtCsgTLuu8FROG9_3std3sys4sync5mutex5futexNtB2_5Mutex4wake`, `_RNvMs0_NtCskMcVcAY5Idp_6binder5errorNtB5_6Status13new_exception`, `_RNvMs0_NtCskMcVcAY5Idp_6binder5errorNtB5_6Status5is_ok`, `_RNvMs0_NtCskMcVcAY5Idp_6binder6binderNtB5_14InterfaceClass14get_descriptor`, `_RNvMs1_NtCskMcVcAY5Idp_6binder5proxyNtB5_9SpIBinder8from_raw`, `_RNvMs1_NtCskMcVcAY5Idp_6binder5proxyNtB5_9SpIBinder9get_class` (+90 more in diff JSON)
- Symbols changed `system_ext/lib64/libaudioflingerimpl.so`: -exports (13): `_ZGVN4aidl7android8hardware5audio4core9sounddose10ISoundDose21IHalSoundDoseCallback4hashE`, `_ZGVN4aidl7android8hardware5audio4core9sounddose10ISoundDose4hashE`, `_ZN3Csd10processCsdEPsmiii`, `_ZN4aidl7android8hardware5audio4core9sounddose10ISoundDose21IHalSoundDoseCallback4hashE`, `_ZN4aidl7android8hardware5audio4core9sounddose10ISoundDose4hashE`, `_ZN7android16AudioFlingerImpl10processCsdEPsmjjj`, `_ZN7android16AudioFlingerImpl14getPackageNameEj`, `_ZN7android16AudioFlingerImpl14longTimeSilentERKNS_2spINS_14PlaybackThreadEEEPhi` (+5 more in diff JSON); +imports (897): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_delete`, `AIBinder_DeathRecipient_new`, `AIBinder_DeathRecipient_setOnUnlinked` (+889 more in diff JSON); +exports (567): `_Z10get_handlev`, `_Z15get_device_typeNSt3__13setI15audio_devices_tNS_4lessIS1_EENS_9allocatorIS1_EEEEPc`, `_Z17audio_devices_cmpNSt3__13setI15audio_devices_tNS_4lessIS1_EENS_9allocatorIS1_EEEES1_`, `_Z18screen_record_initv`, `_Z20YouMeMagicVoice_initv`, `_Z21compare_playback_timeRKNSt3__14pairIilEES3_`, `_Z21get_meeting_mute_timeRNSt3__16vectorIlNS_9allocatorIlEEEEi`, `_Z22YouMeMagicVoice_deinitv` (+559 more in diff JSON); -imports (2): `_ZN7android21IPermissionController11asInterfaceERKNS_2spINS_7IBinderEEE`, `_ZdlPv`
- Symbols changed `system/system/lib64/libtokio.dylib.so`: -exports (598): `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs4fileNtB2_4File12try_into_std`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs4fileNtB2_4File8from_std`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs8read_dirNtB2_7ReadDir10next_chunk`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs8read_dirNtB2_7ReadDir15poll_next_entry`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready11is_priority`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready11is_readable`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready11is_writable`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready14is_read_closed` (+590 more in diff JSON); +imports (271): `_RNvCsaOOYTgMzZci_5bytes13panic_advance`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket10local_addr`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket11peek_sender`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket3new`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket4bind`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket4type`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket6listen`, `_RNvMNtCs8VcAdbcWrzj_7socket28sockaddrNtB2_8SockAddr9as_socket` (+263 more in diff JSON); +exports (627): `_RNvMNtNtCs4vFX9CKMywW_5tokio2fs4fileNtB2_4File12try_into_std`, `_RNvMNtNtCs4vFX9CKMywW_5tokio2fs4fileNtB2_4File8from_std`, `_RNvMNtNtCs4vFX9CKMywW_5tokio2fs8read_dirNtB2_7ReadDir10next_chunk`, `_RNvMNtNtCs4vFX9CKMywW_5tokio2fs8read_dirNtB2_7ReadDir15poll_next_entry`, `_RNvMNtNtCs4vFX9CKMywW_5tokio3net3udpNtB2_9UdpSocket10local_addr`, `_RNvMNtNtCs4vFX9CKMywW_5tokio3net3udpNtB2_9UdpSocket10take_error`, `_RNvMNtNtCs4vFX9CKMywW_5tokio3net3udpNtB2_9UdpSocket11bind_device`, `_RNvMNtNtCs4vFX9CKMywW_5tokio3net3udpNtB2_9UdpSocket11try_send_to` (+619 more in diff JSON); -imports (251): `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCsklRlR6sUZDQ_8num_cpus12get_num_cpus`, `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll3new`, `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll4poll`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker3new`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker4wake`, `_RNvMNtCs45aivLgbOjg_3mio8interestNtB2_8Interest3add` (+243 more in diff JSON)
- Symbols changed `system/system/lib64/libnix.dylib.so`: -exports (687): `_RNvMNtCsk4rqgn18eM5_3nix12poll_timeoutNtB2_11PollTimeout8duration`, `_RNvMNtCsk4rqgn18eM5_3nix12poll_timeoutNtB2_11PollTimeout9as_millis`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd3all`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd3any`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd6events`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd7revents`, `_RNvMNtCsk4rqgn18eM5_3nix4timeNtB2_7ClockId16pid_cpu_clock_id`, `_RNvMNtCsk4rqgn18eM5_3nix4timeNtB2_7ClockId3now` (+679 more in diff JSON); +imports (84): `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs4_NtNtCsfFOaid8y7no_4core3ffi5c_strNtB5_4CStr20from_bytes_until_nul`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList5entry`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList6finish`, `_RNvMs5_NtNtNtCs9ayzTb0J3Pg_3std3sys6os_str5bytesNtB5_3Buf11into_string`, `_RNvMs6_NtNtNtCs9ayzTb0J3Pg_3std3sys6os_str5bytesNtB5_5Slice8to_owned`, `_RNvMs7_NtCsfFOaid8y7no_4core3fmtNtB5_9Formatter10debug_list` (+76 more in diff JSON); +exports (702): `_RNvMNtCs8PK7pnizLbm_3nix12poll_timeoutNtB2_11PollTimeout8duration`, `_RNvMNtCs8PK7pnizLbm_3nix12poll_timeoutNtB2_11PollTimeout9as_millis`, `_RNvMNtCs8PK7pnizLbm_3nix4pollNtB2_6PollFd3all`, `_RNvMNtCs8PK7pnizLbm_3nix4pollNtB2_6PollFd3any`, `_RNvMNtCs8PK7pnizLbm_3nix4pollNtB2_6PollFd6events`, `_RNvMNtCs8PK7pnizLbm_3nix4pollNtB2_6PollFd7revents`, `_RNvMNtCs8PK7pnizLbm_3nix4timeNtB2_7ClockId16pid_cpu_clock_id`, `_RNvMNtCs8PK7pnizLbm_3nix4timeNtB2_7ClockId3now` (+694 more in diff JSON); -imports (76): `_RNvMNtCsbEj9qdI97k2_4core4charNtB2_13EscapeUnicode3new`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs3_NtCsbEj9qdI97k2_4core4charNtB5_13EscapeDefault9backslash`, `_RNvMs3_NtCsbEj9qdI97k2_4core4charNtB5_13EscapeDefault9printable`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish` (+68 more in diff JSON)
- Symbols changed `system/system/lib64/libclang_rt.asan-aarch64-android.so`: -exports (581): `___interceptor__Unwind_RaiseException`, `___interceptor___cxa_atexit`, `___interceptor___cxa_rethrow_primary_exception`, `___interceptor___cxa_throw`, `___interceptor___libc_memalign`, `___interceptor___strxfrm_l`, `___interceptor___wait4`, `___interceptor___wcsxfrm_l` (+573 more in diff JSON); +imports (1): `__libc_current_sigrtmax`; +exports (2): `__ubsan_handle_function_type_mismatch_v1`, `__ubsan_handle_function_type_mismatch_v1_abort`; -imports (1): `__sanitizer_symbolize_frame`
- Symbols changed `system/system/lib/libbinder.so`: -exports (446): `_ZN7android10AllocationC1ERKNS_2spINS_12MemoryDealerEEERKNS1_INS_11IMemoryHeapEEEij`, `_ZN7android10AllocationC2ERKNS_2spINS_12MemoryDealerEEERKNS1_INS_11IMemoryHeapEEEij`, `_ZN7android10AllocationD0Ev`, `_ZN7android10AllocationD1Ev`, `_ZN7android10AllocationD2Ev`, `_ZN7android10RpcSession11setupClientERKNSt3__18functionIFiRKNS1_6vectorIhNS1_9allocatorIhEEEEbEEE`, `_ZN7android10RpcSession12preJoinSetupENSt3__110unique_ptrINS_12RpcTransportENS1_14default_deleteIS3_EEEE`, `_ZN7android10RpcSession12setForServerERKNS_2wpINS_9RpcServerEEERKNS1_INS0_13EventListenerEEERKNSt3__16vectorIhNSA_9allocatorIhEEEERKNS_2spINS_7IBinderEEE` (+438 more in diff JSON); +imports (12): `_ZN7android7RefBase11renameRefIdEPNS0_12weakref_typeEPKvS4_`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEjjPKcj`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEjc`, `_ZNSt3__119__shared_weak_count4lockEv`, `_ZNSt3__1plIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_12basic_stringIT_T0_T1_EEPKS6_RKS9_`, `_ZdlPvj`, `__aeabi_memcpy4`, `__aeabi_memcpy8` (+4 more in diff JSON); +exports (74): `_ZN7android10RpcSession22setSessionSpecificRootERKNS_2spINS_7IBinderEEE`, `_ZN7android14createAccessorERKNS_8String16EONSt3__18functionIFiS2_P8sockaddriEEE`, `_ZN7android16delegateAccessorERKNS_8String16ERKNS_2spINS_7IBinderEEEPS5_`, `_ZN7android16validateAccessorERKNS_8String16ERKNS_2spINS_7IBinderEEE`, `_ZN7android19addAccessorProviderEONSt3__13setINS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEENS0_4lessIS7_EENS5_IS7_EEEEONS0_8functionIFNS_2spINS_7IBinderEEERKNS_8String16EEEE`, `_ZN7android22removeAccessorProviderENSt3__18weak_ptrINS_16AccessorProviderEEE`, `_ZN7android2os10BnAccessor10onTransactEjRKNS_6ParcelEPS2_j`, `_ZN7android2os10BnAccessorC2Ev` (+66 more in diff JSON); -imports (3): `_ZdlPv`, `pthread_cond_broadcast`, `pthread_cond_wait`
- Symbols changed `system/system/lib64/libbinder.so`: -exports (446): `_ZN7android10AllocationC1ERKNS_2spINS_12MemoryDealerEEERKNS1_INS_11IMemoryHeapEEElm`, `_ZN7android10AllocationC2ERKNS_2spINS_12MemoryDealerEEERKNS1_INS_11IMemoryHeapEEElm`, `_ZN7android10AllocationD0Ev`, `_ZN7android10AllocationD1Ev`, `_ZN7android10AllocationD2Ev`, `_ZN7android10RpcSession11setupClientERKNSt3__18functionIFiRKNS1_6vectorIhNS1_9allocatorIhEEEEbEEE`, `_ZN7android10RpcSession12preJoinSetupENSt3__110unique_ptrINS_12RpcTransportENS1_14default_deleteIS3_EEEE`, `_ZN7android10RpcSession12setForServerERKNS_2wpINS_9RpcServerEEERKNS1_INS0_13EventListenerEEERKNSt3__16vectorIhNSA_9allocatorIhEEEERKNS_2spINS_7IBinderEEE` (+438 more in diff JSON); +imports (9): `_ZN7android7RefBase11renameRefIdEPNS0_12weakref_typeEPKvS4_`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNSt3__119__shared_weak_count4lockEv`, `_ZNSt3__1plIcNS_11char_traitsIcEENS_9allocatorIcEEEENS_12basic_stringIT_T0_T1_EEPKS6_RKS9_`, `_ZdlPvm`, `__assert2`, `atrace_enabled_tags`, `inet_ntoa` (+1 more in diff JSON); +exports (74): `_ZN7android10RpcSession22setSessionSpecificRootERKNS_2spINS_7IBinderEEE`, `_ZN7android14createAccessorERKNS_8String16EONSt3__18functionIFiS2_P8sockaddrjEEE`, `_ZN7android16delegateAccessorERKNS_8String16ERKNS_2spINS_7IBinderEEEPS5_`, `_ZN7android16validateAccessorERKNS_8String16ERKNS_2spINS_7IBinderEEE`, `_ZN7android19addAccessorProviderEONSt3__13setINS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEENS0_4lessIS7_EENS5_IS7_EEEEONS0_8functionIFNS_2spINS_7IBinderEEERKNS_8String16EEEE`, `_ZN7android22removeAccessorProviderENSt3__18weak_ptrINS_16AccessorProviderEEE`, `_ZN7android2os10BnAccessor10onTransactEjRKNS_6ParcelEPS2_j`, `_ZN7android2os10BnAccessorC2Ev` (+66 more in diff JSON); -imports (3): `_ZdlPv`, `pthread_cond_broadcast`, `pthread_cond_wait`
- Symbols changed `system_ext/lib/libmigl.so`: -exports (62): `_ZN7android15GameInfoMonitor14updateGameInfoEv`, `_ZN7android15GameInfoMonitor16parseGameSceneIdEi`, `_ZN7android15GameInfoMonitor17parseFilterConfigEiii`, `_ZN7android15GameInfoMonitor17parseGameVrsLevelEi`, `_ZN7android25drrMarkCurrentFramebufferEjj`, `_ZN7android29drrUpdateFramebufferDetailMapEjRj`, `_ZN7android4migl18MiGLContextManager27CheckIfMainRenderThreadNameERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android4migl21getCurrentPackageNameEv` (+54 more in diff JSON); +imports (378): `AHardwareBuffer_allocate`, `AHardwareBuffer_describe`, `AHardwareBuffer_lockPlanes`, `AHardwareBuffer_release`, `AHardwareBuffer_unlock`, `ANativeWindow_getFormat`, `ANativeWindow_getWidth`, `ANativeWindow_setBuffersGeometry` (+370 more in diff JSON); +exports (3605): `_Z15MatrixMuiltVec4PfS_S_`, `_ZGVZN7android10EMVMonitor11getInstanceEvE8instance`, `_ZGVZN7android4migl13MiGLSRControl11getInstanceEvE8instance`, `_ZGVZN7android4migl3app20ResolutionController11getInstanceEvE8instance`, `_ZGVZN7android4migl3app6module9BlendFunc7replaceERjS4_S4_S4_E12loggedParams`, `_ZN14AutoAFMECoreSR10DetectJiziEi`, `_ZN14AutoAFMECoreSR10ResetStateEv`, `_ZN14AutoAFMECoreSR11DetectTrainEi` (+3597 more in diff JSON); -imports (9): `_ZNKSt9exception4whatEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcj`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strERKNS_12basic_stringIcS2_S4_EE`, `_ZNSt9exceptionD2Ev`, `_ZTTNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEE` (+1 more in diff JSON)
- Symbols changed `system/system/bin/audioserver`: -exports (252): `_ZN3com7android5media10permission27INativePermissionController11asInterfaceERKN7android2spINS4_7IBinderEEE`, `_ZN7android10NBAIO_Port9negotiateEPKNS_12NBAIO_FormatEmPS1_Rm`, `_ZN7android10NBAIO_Sink8writeViaEPFlPvS1_mEmS1_m`, `_ZN7android10PipeReader15availableToReadEv`, `_ZN7android10PipeReader4readEPvm`, `_ZN7android10PipeReader5flushEv`, `_ZN7android10PipeReaderC1ERNS_4PipeE`, `_ZN7android10PipeReaderC2ERNS_4PipeE` (+244 more in diff JSON); +imports (174): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_delete`, `AIBinder_DeathRecipient_new`, `AIBinder_DeathRecipient_setOnUnlinked` (+166 more in diff JSON); +exports (9): `_ZN7android9PerfSense11checkJitterElll`, `_ZN7android9PerfSense13checkHalBlockEl`, `_ZN7android9PerfSense16analyzeWorkCycleElllPKNS_19FastThreadDumpStateE`, `_ZN7android9PerfSense26checkNormalThreadSelfBlockEl`, `_ZN7android9PerfSense7analyzeElll`, `_ZN7android9PerfSenseC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijm`, `_ZN7android9PerfSenseC2ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEijm`, `_ZTVN3ndk13SharedRefBaseE` (+1 more in diff JSON); -imports (173): `_Z39AAudioConvert_aaudioToAndroidDataFormati`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10addKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10delKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10newKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk15CloudCtrlParserENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN16audio_utils_fifoC1EjjPvb21audio_utils_fifo_sync`, `_ZN16audio_utils_fifoD1Ev`, `_ZN23audio_utils_fifo_reader4readEPvmPK8timespecPm` (+165 more in diff JSON)
- Symbols changed `system_ext/lib64/libmigl.so`: -exports (59): `_ZN7android15GameInfoMonitor14updateGameInfoEv`, `_ZN7android15GameInfoMonitor16parseGameSceneIdEi`, `_ZN7android15GameInfoMonitor17parseFilterConfigEiii`, `_ZN7android15GameInfoMonitor17parseGameVrsLevelEi`, `_ZN7android25drrMarkCurrentFramebufferEjj`, `_ZN7android29drrUpdateFramebufferDetailMapEjRj`, `_ZN7android4migl18MiGLContextManager27CheckIfMainRenderThreadNameERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android4migl21getCurrentPackageNameEv` (+51 more in diff JSON); +imports (366): `AHardwareBuffer_allocate`, `AHardwareBuffer_describe`, `AHardwareBuffer_lockPlanes`, `AHardwareBuffer_release`, `AHardwareBuffer_unlock`, `ANativeWindow_getFormat`, `ANativeWindow_getWidth`, `ANativeWindow_setBuffersGeometry` (+358 more in diff JSON); +exports (3340): `_Z15MatrixMuiltVec4PfS_S_`, `_ZGVZN7android10EMVMonitor11getInstanceEvE8instance`, `_ZGVZN7android4migl13MiGLSRControl11getInstanceEvE8instance`, `_ZGVZN7android4migl3app20ResolutionController11getInstanceEvE8instance`, `_ZGVZN7android4migl3app6module9BlendFunc7replaceERjS4_S4_S4_E12loggedParams`, `_ZN14AutoAFMECoreSR10DetectJiziEi`, `_ZN14AutoAFMECoreSR10ResetStateEv`, `_ZN14AutoAFMECoreSR11DetectTrainEi` (+3332 more in diff JSON); -imports (5): `_ZNKSt9exception4whatEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strERKNS_12basic_stringIcS2_S4_EE`, `_ZNSt9exceptionD2Ev`
- Symbols changed `system/system/lib/libinputflinger.so`: -exports (383): `DEFAULT_SLOW_EVENT_MIN_REPORTING_INTERVAL`, `DEFAULT_SLOW_EVENT_MIN_REPORTING_LATENCY`, `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches` (+375 more in diff JSON); +imports (35): `AParcel_readString`, `AParcel_writeString`, `_ZN7android10InputFlags30connectedDisplaysCursorEnabledEv`, `_ZN7android10InputFlags62connectedDisplaysCursorAndAssociatedDisplayCursorBugfixEnabledEv`, `_ZN7android11InputThreadC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFvvEEESA_b`, `_ZN7android11isFromMouseEjNS_8ToolTypeE`, `_ZN7android13InputVerifier15processMovementEiiiijPKNS_17PointerPropertiesEPKNS_13PointerCoordsEii`, `_ZN7android14isFromTouchpadEjNS_8ToolTypeE` (+27 more in diff JSON); +exports (683): `_RNvCs3Bhxp3AfUES_3log10set_logger`, `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvCs7Nryk2KzUxC_14android_logger9init_once`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvMNtCs2W2gzNFoU56_5input10data_storeNtB2_9DataStore17get_keyboard_type`, `_RNvMNtCs2W2gzNFoU56_5input10data_storeNtB2_9DataStore17set_keyboard_type` (+675 more in diff JSON); -imports (14): `AIBinder_Class_setHandleShellCommand`, `_Unwind_Backtrace`, `_ZN7android11InputThreadC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFvvEEESA_`, `_ZN7android13InputVerifier15processMovementEiiijPKNS_17PointerPropertiesEPKNS_13PointerCoordsEi`, `_ZN7android19QueuedInputListener26notifyConfigurationChangedERKNS_30NotifyConfigurationChangedArgsE`, `_ZN7android22InputListenerInterface6notifyERKNSt3__17variantIJNS_29NotifyInputDevicesChangedArgsENS_30NotifyConfigurationChangedArgsENS_13NotifyKeyArgsENS_16NotifyMotionArgsENS_16NotifySensorArgsENS_16NotifySwitchArgsENS_21NotifyDeviceResetArgsENS_31NotifyPointerCaptureChangedArgsENS_23NotifyVibratorStateArgsEEEE`, `_ZNK7android3gui10WindowInfo18supportsSplitTouchEv`, `_ZNK7android3gui10WindowInfoeqERKS1_` (+6 more in diff JSON)
- Symbols changed `system/system/lib64/libinputflinger.so`: -exports (366): `DEFAULT_SLOW_EVENT_MIN_REPORTING_INTERVAL`, `DEFAULT_SLOW_EVENT_MIN_REPORTING_LATENCY`, `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches` (+358 more in diff JSON); +imports (34): `AParcel_readString`, `AParcel_writeString`, `_ZN7android10InputFlags30connectedDisplaysCursorEnabledEv`, `_ZN7android10InputFlags62connectedDisplaysCursorAndAssociatedDisplayCursorBugfixEnabledEv`, `_ZN7android11InputThreadC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFvvEEESA_b`, `_ZN7android11isFromMouseEjNS_8ToolTypeE`, `_ZN7android13InputVerifier15processMovementEiiiijPKNS_17PointerPropertiesEPKNS_13PointerCoordsEii`, `_ZN7android14isFromTouchpadEjNS_8ToolTypeE` (+26 more in diff JSON); +exports (662): `_RNvCs3Bhxp3AfUES_3log10set_logger`, `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvCs7Nryk2KzUxC_14android_logger9init_once`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvMNtCs2W2gzNFoU56_5input10data_storeNtB2_9DataStore17get_keyboard_type`, `_RNvMNtCs2W2gzNFoU56_5input10data_storeNtB2_9DataStore17set_keyboard_type` (+654 more in diff JSON); -imports (15): `AIBinder_Class_setHandleShellCommand`, `_Unwind_Backtrace`, `_Unwind_GetIP`, `_ZN7android11InputThreadC1ENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_8functionIFvvEEESA_`, `_ZN7android13InputVerifier15processMovementEiiijPKNS_17PointerPropertiesEPKNS_13PointerCoordsEi`, `_ZN7android19QueuedInputListener26notifyConfigurationChangedERKNS_30NotifyConfigurationChangedArgsE`, `_ZN7android22InputListenerInterface6notifyERKNSt3__17variantIJNS_29NotifyInputDevicesChangedArgsENS_30NotifyConfigurationChangedArgsENS_13NotifyKeyArgsENS_16NotifyMotionArgsENS_16NotifySensorArgsENS_16NotifySwitchArgsENS_21NotifyDeviceResetArgsENS_31NotifyPointerCaptureChangedArgsENS_23NotifyVibratorStateArgsEEEE`, `_ZNK7android3gui10WindowInfo18supportsSplitTouchEv` (+7 more in diff JSON)
- Symbols changed `system/system/lib/libandroid_runtime.so`: -exports (102): `_Z10SkStrSplitPKcS0_14SkStrSplitModePN12skia_private6TArrayI8SkStringLb1EEE`, `_Z11SkTabStringRK8SkStringi`, `_Z13SkStrEndsWithPKcS0_`, `_Z13SkStrEndsWithPKcc`, `_Z14SkAppendScalarP8SkStringf20SkScalarAsStringType`, `_Z14SkStrAppendS32Pci`, `_Z14SkStrAppendS64Pcxi`, `_Z14SkStrAppendU32Pcj` (+94 more in diff JSON); +imports (267): `AParcel_getDataPosition`, `AParcel_readBool`, `AParcel_readParcelableArray`, `AParcel_readUint64`, `AParcel_setDataPosition`, `AParcel_writeBool`, `AParcel_writeUint64`, `_Unwind_GetDataRelBase` (+259 more in diff JSON); +exports (310): `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File8metadata`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String17try_reserve_exact`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys12thread_local3key4racyNtB2_7LazyKey9lazy_init`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync5mutex5futexNtB2_5Mutex14lock_contended`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync6rwlock5futexNtB2_6RwLock14read_contended`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync6rwlock5futexNtB2_6RwLock22wake_writer_or_readers`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct5field` (+302 more in diff JSON); -imports (76): `AParcel_readUint64Array`, `AParcel_writeUint64Array`, `CgroupGetAttributePath`, `DropTaskProfilesResourceCaching`, `SetProcessProfilesCached`, `SetTaskProfiles`, `SetUserProfiles`, `UsePerAppMemcg` (+68 more in diff JSON)
- Symbols changed `system/system/lib64/libcxx.dylib.so`: -exports (343): `_RNvMNtCs7ozPSQB1VIA_3cxx6resultNtB2_6Result9exception`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString10push_bytes`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString15to_string_lossy`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString3len`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString5clear`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString6as_ptr`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString6to_str`, `_RNvMNtCs7ozPSQB1VIA_3cxx6stringNtB2_9CxxString7reserve` (+335 more in diff JSON); +imports (24): `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMs7_NtCsfFOaid8y7no_4core3fmtNtB5_9Formatter9write_str`, `_RNvNtCsbT0JEzhv6Ol_5alloc7raw_vec12handle_error`, `_RNvNtCsfFOaid8y7no_4core3fmt5write`, `_RNvNtCsfFOaid8y7no_4core3str16slice_error_fail`, `_RNvNtCsfFOaid8y7no_4core6option13expect_failed`, `_RNvNtCsfFOaid8y7no_4core9panicking9panic_fmt` (+16 more in diff JSON); +exports (340): `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString10push_bytes`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString15to_string_lossy`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString3len`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString5clear`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString6as_ptr`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString6to_str`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString7reserve`, `_RNvMNtCshFyuwdWniDW_3cxx6stringNtB2_9CxxString8as_bytes` (+332 more in diff JSON); -imports (27): `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCsbEj9qdI97k2_4core4charNtB2_13EscapeUnicode3new`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter9write_str`, `_RNvMs8_NtCsbEj9qdI97k2_4core4charNtB5_11EscapeDebug5clear`, `_RNvMs8_NtCsbEj9qdI97k2_4core4charNtB5_11EscapeDebug9backslash`, `_RNvNtCs7ZMMNrpTxEu_5alloc5alloc18handle_alloc_error`, `_RNvNtCs7ZMMNrpTxEu_5alloc7raw_vec17capacity_overflow` (+19 more in diff JSON)
- Symbols changed `system/system/lib64/libregex.dylib.so`: -exports (232): `_RNvMNtCs7vt4HHcNSZM_5regex4execNtB2_11ExecBuilder3new`, `_RNvMNtCs7vt4HHcNSZM_5regex4execNtB2_11ExecBuilder5build`, `_RNvMNtCs7vt4HHcNSZM_5regex4progNtB2_7Program14leads_to_match`, `_RNvMNtCs7vt4HHcNSZM_5regex4progNtB2_7Program16approximate_size`, `_RNvMNtCs7vt4HHcNSZM_5regex4progNtB2_7Program3new`, `_RNvMNtCs7vt4HHcNSZM_5regex4progNtB2_7Program4skip`, `_RNvMNtCs7vt4HHcNSZM_5regex5inputNtB2_7InputAt8next_pos`, `_RNvMNtCs7vt4HHcNSZM_5regex6sparseNtB2_9SparseSet3new` (+224 more in diff JSON); +imports (125): `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax6escape`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCsfGJb9mY5hdM_12aho_corasick7classesNtB2_11ByteClasses10singletons`, `_RNvMNtCsfGJb9mY5hdM_12aho_corasick9prefilterNtB2_9Candidate11into_option`, `_RNvMNtCskdRUI4vCKvA_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCskdRUI4vCKvA_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtNtCsfGJb9mY5hdM_12aho_corasick6packed7patternNtB2_8Patterns3add` (+117 more in diff JSON); +exports (210): `_RNvMNtCsfb91FZ4yNZU_5regex4execNtB2_11ExecBuilder3new`, `_RNvMNtCsfb91FZ4yNZU_5regex4execNtB2_11ExecBuilder5build`, `_RNvMNtCsfb91FZ4yNZU_5regex4progNtB2_7Program14leads_to_match`, `_RNvMNtCsfb91FZ4yNZU_5regex4progNtB2_7Program16approximate_size`, `_RNvMNtCsfb91FZ4yNZU_5regex4progNtB2_7Program3new`, `_RNvMNtCsfb91FZ4yNZU_5regex4progNtB2_7Program4skip`, `_RNvMNtCsfb91FZ4yNZU_5regex5inputNtB2_7InputAt8next_pos`, `_RNvMNtCsfb91FZ4yNZU_5regex6sparseNtB2_9SparseSet3new` (+202 more in diff JSON); -imports (125): `_RNvCsi4RSmLmqZVt_12regex_syntax17is_word_character`, `_RNvCsi4RSmLmqZVt_12regex_syntax6escape`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCs9JgvWB4aaRV_12aho_corasick7classesNtB2_11ByteClasses10singletons`, `_RNvMNtCs9JgvWB4aaRV_12aho_corasick9prefilterNtB2_9Candidate11into_option`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtCsi4RSmLmqZVt_12regex_syntax6parserNtB2_13ParserBuilder5build` (+117 more in diff JSON)
- Symbols changed `system/system/lib64/libandroid_runtime.so`: -exports (82): `_Z10SkStrSplitPKcS0_14SkStrSplitModePN12skia_private6TArrayI8SkStringLb1EEE`, `_Z11SkTabStringRK8SkStringi`, `_Z13SkStrEndsWithPKcS0_`, `_Z13SkStrEndsWithPKcc`, `_Z14SkAppendScalarP8SkStringf20SkScalarAsStringType`, `_Z14SkStrAppendS32Pci`, `_Z14SkStrAppendS64Pcli`, `_Z14SkStrAppendU32Pcj` (+74 more in diff JSON); +imports (268): `AParcel_getDataPosition`, `AParcel_readBool`, `AParcel_readParcelableArray`, `AParcel_readUint64`, `AParcel_setDataPosition`, `AParcel_writeBool`, `AParcel_writeUint64`, `_Unwind_GetDataRelBase` (+260 more in diff JSON); +exports (278): `_RNvMNtCs9ayzTb0J3Pg_3std2fsNtB2_4File8metadata`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String17try_reserve_exact`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys12thread_local3key4racyNtB2_7LazyKey9lazy_init`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync5mutex5futexNtB2_5Mutex14lock_contended`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync6rwlock5futexNtB2_6RwLock14read_contended`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys4sync6rwlock5futexNtB2_6RwLock22wake_writer_or_readers`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct5field` (+270 more in diff JSON); -imports (78): `ABitmap_acquireRef`, `AParcel_readUint64Array`, `AParcel_writeUint64Array`, `CgroupGetAttributePath`, `DropTaskProfilesResourceCaching`, `SetProcessProfilesCached`, `SetTaskProfiles`, `SetUserProfiles` (+70 more in diff JSON)
- Symbols changed `system_ext/lib64/libmagt.so`: -exports (318): `_ZGVZN7hwcpipe6device13instance_implINS0_7syscall6detail5ifaceINS2_5funcs4unixEEEE9set_flagsEvE5eperm`, `_ZGVZN7hwcpipe6device13instance_implINS0_7syscall6detail5ifaceINS2_5funcs4unixEEEE9set_flagsEvE6efault`, `_ZGVZN7hwcpipe6device13instance_implINS0_7syscall6detail5ifaceINS2_5funcs4unixEEEE9set_flagsEvE6einval`, `_ZN7hwcpipe14error_categoryEv`, `_ZN7hwcpipe6detail16counter_database15get_counter_defENS_6device10product_idE15hwcpipe_counterRNSt3__110error_codeE`, `_ZN7hwcpipe6device14get_gpu_familyENS0_10product_idE`, `_ZN7hwcpipe6device16get_gpu_frontendENS0_10product_idE`, `_ZN7hwcpipe6device20get_num_exec_enginesEONS0_25get_num_exec_engines_argsERNSt3__110error_codeE` (+310 more in diff JSON); +imports (13): `_ZN7android6Parcel28writeUtf8VectorAsUtf16VectorERKNSt3__16vectorINS1_12basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS6_IS8_EEEE`, `_ZNK7android6Parcel29readUtf8VectorFromUtf16VectorEPNSt3__16vectorINS1_12basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS6_IS8_EEEE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__16thread6detachEv`, `_ZdaPvm`, `_ZdlPvm`, `closedir`, `opendir` (+5 more in diff JSON); +exports (40): `_Z11count_coresPKc`, `_ZGVN4aidl7android8hardware7thermal29ICoolingDeviceChangedCallback4hashE`, `_ZN3com8mediatek4magt11MagtService10GaiHintCPUEiiiiiPi`, `_ZN3com8mediatek4magt11MagtService15BoostCPUThreadsERKNSt3__16vectorIiNS3_9allocatorIiEEEEiiiiiPi`, `_ZN3com8mediatek4magt11MagtService21BoostCPUThreadsByNameERKNSt3__16vectorINS3_12basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEENS8_ISA_EEEEiiiiiPi`, `_ZN3com8mediatek4magt11MagtService21PredictThreadWorkloadEiiiiPi`, `_ZN3com8mediatek4magt13BpMagtService10GaiHintCPUEiiiiiPi`, `_ZN3com8mediatek4magt13BpMagtService15BoostCPUThreadsERKNSt3__16vectorIiNS3_9allocatorIiEEEEiiiiiPi` (+32 more in diff JSON); -imports (26): `_ZNKSt3__110error_code7messageEv`, `_ZNKSt3__114error_category10equivalentERKNS_10error_codeEi`, `_ZNKSt3__114error_category10equivalentEiRKNS_15error_conditionE`, `_ZNKSt3__114error_category23default_error_conditionEi`, `_ZNSt13runtime_errorC2EPKc`, `_ZNSt14overflow_errorD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__114error_categoryD2Ev` (+18 more in diff JSON)
- Symbols changed `system/system/lib/libaudioflinger.so`: -exports (149): `_ZN7android10permission17PermissionChecker10getServiceEv`, `_ZN7android10permission17PermissionChecker15checkPermissionERKNS_8String16ERKNS_7content22AttributionSourceStateES4_bbbi`, `_ZN7android10permission17PermissionChecker27checkPermissionForPreflightERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionChecker32finishDataDeliveryFromDatasourceEiRKNS_7content22AttributionSourceStateE`, `_ZN7android10permission17PermissionChecker41checkPermissionForPreflightFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionChecker44checkPermissionForDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionChecker49checkPermissionForStartDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionCheckerC1Ev` (+141 more in diff JSON); +imports (179): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_delete`, `AIBinder_DeathRecipient_new`, `AIBinder_DeathRecipient_setOnUnlinked` (+171 more in diff JSON); +exports (288): `_ZGVN4aidl7android8hardware6health19IHealthInfoCallback4hashE`, `_ZGVN4aidl7android8hardware6health7IHealth4hashE`, `_ZGVN7android8hardware5power5stats11IPowerStats4HASHE`, `_ZN3ndk38AParcel_readStdVectorParcelableElementIN4aidl7android8hardware6health11StorageInfoEEEiPK7AParcelPvj`, `_ZN3ndk38AParcel_readStdVectorParcelableElementIN4aidl7android8hardware6health9DiskStatsEEEiPK7AParcelPvj`, `_ZN3ndk39AParcel_writeStdVectorParcelableElementIN4aidl7android8hardware6health11StorageInfoEEEiP7AParcelPKvj`, `_ZN3ndk39AParcel_writeStdVectorParcelableElementIN4aidl7android8hardware6health9DiskStatsEEEiP7AParcelPKvj`, `_ZN4aidl7android8hardware6health10HealthInfo10descriptorE` (+280 more in diff JSON); -imports (60): `_ZN14AudioCloudCtrl12CloudCtrlFwk10addKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10delKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10newKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk15CloudCtrlParserENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN26ComprehensiveVocoderStereo10setChannelEi`, `_ZN26ComprehensiveVocoderStereo11newCVocoderEv`, `_ZN26ComprehensiveVocoderStereo5setFsEf`, `_ZN26ComprehensiveVocoderStereo7processEPhi` (+52 more in diff JSON)
- Symbols changed `system/system/lib64/libaudioflinger.so`: -exports (144): `_ZN7android10permission17PermissionChecker10getServiceEv`, `_ZN7android10permission17PermissionChecker15checkPermissionERKNS_8String16ERKNS_7content22AttributionSourceStateES4_bbbi`, `_ZN7android10permission17PermissionChecker27checkPermissionForPreflightERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionChecker32finishDataDeliveryFromDatasourceEiRKNS_7content22AttributionSourceStateE`, `_ZN7android10permission17PermissionChecker41checkPermissionForPreflightFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionChecker44checkPermissionForDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionChecker49checkPermissionForStartDataDeliveryFromDatasourceERKNS_8String16ERKNS_7content22AttributionSourceStateES4_i`, `_ZN7android10permission17PermissionCheckerC1Ev` (+136 more in diff JSON); +imports (170): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_DeathRecipient_delete`, `AIBinder_DeathRecipient_new`, `AIBinder_DeathRecipient_setOnUnlinked` (+162 more in diff JSON); +exports (288): `_ZGVN4aidl7android8hardware6health19IHealthInfoCallback4hashE`, `_ZGVN4aidl7android8hardware6health7IHealth4hashE`, `_ZGVN7android8hardware5power5stats11IPowerStats4HASHE`, `_ZN3ndk38AParcel_readStdVectorParcelableElementIN4aidl7android8hardware6health11StorageInfoEEEiPK7AParcelPvm`, `_ZN3ndk38AParcel_readStdVectorParcelableElementIN4aidl7android8hardware6health9DiskStatsEEEiPK7AParcelPvm`, `_ZN3ndk39AParcel_writeStdVectorParcelableElementIN4aidl7android8hardware6health11StorageInfoEEEiP7AParcelPKvm`, `_ZN3ndk39AParcel_writeStdVectorParcelableElementIN4aidl7android8hardware6health9DiskStatsEEEiP7AParcelPKvm`, `_ZN4aidl7android8hardware6health10HealthInfo10descriptorE` (+280 more in diff JSON); -imports (57): `_ZN14AudioCloudCtrl12CloudCtrlFwk10addKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10delKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk10newKVPairsEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk15CloudCtrlParserENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN26ComprehensiveVocoderStereo10setChannelEi`, `_ZN26ComprehensiveVocoderStereo11newCVocoderEv`, `_ZN26ComprehensiveVocoderStereo5setFsEf`, `_ZN26ComprehensiveVocoderStereo7processEPhi` (+49 more in diff JSON)
- Symbols changed `system_ext/lib64/libcameraopt.so`: -exports (128): `_ZGVN9cameraopt11JsonManager7g_mutexE`, `_ZGVN9cameraopt6memory11HeapManager7g_mutexE`, `_ZGVN9cameraopt6memory13DmabufManager7g_mutexE`, `_ZGVN9cameraopt6memory16GpuMemoryManager7g_mutexE`, `_ZN9cameraopt11JsonManager11getInstanceEv`, `_ZN9cameraopt11JsonManager7g_mutexE`, `_ZN9cameraopt11JsonManager8instanceE`, `_ZN9cameraopt11JsonManager9insertOneERNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES8_` (+120 more in diff JSON); +imports (178): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Class_setTransactionCodeToFunctionNameMap`, `AIBinder_associateClass`, `AIBinder_dump`, `AIBinder_getClass` (+170 more in diff JSON); +exports (558): `LZ4_compress_destSize_extState`, `LZ4_loadDictSlow`, `LZ4_loadDict_internal`, `_ZGVZN9cameraopt5power15ReduceFrameRate11getInstanceEvE15reduceFrameRate`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera19ICameraOptCallbacks10descriptorE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera19ICameraOptCallbacks10fromBinderERKN3ndk10SpAIBinderE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera19ICameraOptCallbacks12default_implE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera19ICameraOptCallbacks13writeToParcelEP7AParcelRKNSt3__110shared_ptrIS4_EE` (+550 more in diff JSON); -imports (18): `SetTaskProfiles`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera19IQuickCameraService10descriptorE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraService12createBinderEv`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraService16getInterfaceHashEPNSt3__112basic_stringIcNS5_11char_traitsIcEENS5_9allocatorIcEEEE`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraService19getInterfaceVersionEPi`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraServiceC2Ev`, `_ZN4aidl6vendor6xiaomi8hardware11quickcamera20BnQuickCameraServiceD2Ev`, `_ZN7android6Parcel12writeCStringEPKc` (+10 more in diff JSON)
- Symbols changed `system/system/lib64/libmio.dylib.so`: -exports (160): `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll3new`, `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll4poll`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker3new`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker4wake`, `_RNvMNtCs45aivLgbOjg_3mio8interestNtB2_8Interest3add`, `_RNvMNtCs45aivLgbOjg_3mio8interestNtB2_8Interest6remove`, `_RNvMNtNtCs45aivLgbOjg_3mio3net3udpNtB2_9UdpSocket10local_addr`, `_RNvMNtNtCs45aivLgbOjg_3mio3net3udpNtB2_9UdpSocket10take_error` (+152 more in diff JSON); +imports (99): `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream10local_addr`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream10take_error`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream11set_nodelay`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream3ttl`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream4peek`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream7nodelay`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream7set_ttl`, `_RNvMNtNtCs9ayzTb0J3Pg_3std3net3tcpNtB2_9TcpStream8shutdown` (+91 more in diff JSON); +exports (170): `_RNvMNtCsfSjBBUGbVNs_3mio4pollNtB2_4Poll3new`, `_RNvMNtCsfSjBBUGbVNs_3mio4pollNtB2_4Poll4poll`, `_RNvMNtCsfSjBBUGbVNs_3mio5wakerNtB2_5Waker3new`, `_RNvMNtCsfSjBBUGbVNs_3mio5wakerNtB2_5Waker4wake`, `_RNvMNtCsfSjBBUGbVNs_3mio8interestNtB2_8Interest6remove`, `_RNvMNtNtCsfSjBBUGbVNs_3mio3net3udpNtB2_9UdpSocket10local_addr`, `_RNvMNtNtCsfSjBBUGbVNs_3mio3net3udpNtB2_9UdpSocket10take_error`, `_RNvMNtNtCsfSjBBUGbVNs_3mio3net3udpNtB2_9UdpSocket13set_broadcast` (+162 more in diff JSON); -imports (104): `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream10local_addr`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream10take_error`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream11set_nodelay`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream3ttl`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream4peek`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream7nodelay` (+96 more in diff JSON)
- Symbols changed `system/system/lib/libgui.so`: -exports (222): `_Z9notifyFbcRKiRKyS0_S2_S2_`, `_ZN7android13MiSurfaceStub10disxIntfpsEv`, `_ZN7android13MiSurfaceStub11DoNotifyFbcERKiRKyS2_S4_`, `_ZN7android13MiSurfaceStub11doNotifyFbcERKi`, `_ZN7android13MiSurfaceStub11initxIntfpsENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android13MiSurfaceStub28forceModifyBuffersDimensionsERjS1_`, `_ZN7android13MiSurfaceStub32forceModifyBuffersUserDimensionsERjS1_`, `_ZN7android13MiSurfaceStub9doxIntfpsEv` (+214 more in diff JSON); +imports (36): `_ZN7android13GraphicBuffer4fromEP19ANativeWindowBuffer`, `_ZN7android19GraphicBufferMapper12getDataspaceEPK13native_handlePNS_8hardware8graphics6common4V1_29DataspaceE`, `_ZN7android20PictureProfileHandle4NONEE`, `_ZN7android4base11GetPropertyERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZN7android4base14GetIntPropertyIiEET_RKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEES2_S2_S2_`, `_ZN7android6Parcel19writeString16VectorERKNSt3__16vectorINS_8String16ENS1_9allocatorIS3_EEEE`, `_ZN7android6Parcel23writeStrongBinderVectorERKNSt3__16vectorINS_2spINS_7IBinderEEENS1_9allocatorIS5_EEEE`, `_ZN7android6Parcel25writeUniqueFileDescriptorERKNS_4base14unique_fd_implINS1_13DefaultCloserEEE` (+28 more in diff JSON); +exports (518): `_Z7sbeInitv`, `_Z9notifyFbcRKiRKyS0_S0_S0_S2_S2_`, `_ZN3com7android8graphics6libgui5flags9provider_E`, `_ZN7android10GLConsumer18onSlotCountChangedEi`, `_ZN7android10GLConsumer6createERKNS_2spINS_22IGraphicBufferConsumerEEEjbb`, `_ZN7android10GLConsumer6createERKNS_2spINS_22IGraphicBufferConsumerEEEjjbb`, `_ZN7android10GLConsumer6createEjbb`, `_ZN7android10GLConsumer6createEjjbb` (+510 more in diff JSON); -imports (4): `_ZN7android16SortedVectorImplaSERKS0_`, `_ZdlPv`, `geteuid`, `strcasecmp`
- Symbols changed `system/system/lib64/libgui.so`: -exports (221): `_Z9notifyFbcRKiRKmS0_S2_S2_`, `_ZN7android13MiSurfaceStub10disxIntfpsEv`, `_ZN7android13MiSurfaceStub11DoNotifyFbcERKiRKmS2_S4_`, `_ZN7android13MiSurfaceStub11doNotifyFbcERKi`, `_ZN7android13MiSurfaceStub11initxIntfpsENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android13MiSurfaceStub28forceModifyBuffersDimensionsERjS1_`, `_ZN7android13MiSurfaceStub32forceModifyBuffersUserDimensionsERjS1_`, `_ZN7android13MiSurfaceStub9doxIntfpsEv` (+213 more in diff JSON); +imports (35): `_ZN7android13GraphicBuffer4fromEP19ANativeWindowBuffer`, `_ZN7android19GraphicBufferMapper12getDataspaceEPK13native_handlePNS_8hardware8graphics6common4V1_29DataspaceE`, `_ZN7android20PictureProfileHandle4NONEE`, `_ZN7android4base11GetPropertyERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_`, `_ZN7android4base14GetIntPropertyIiEET_RKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEES2_S2_S2_`, `_ZN7android6Parcel19writeString16VectorERKNSt3__16vectorINS_8String16ENS1_9allocatorIS3_EEEE`, `_ZN7android6Parcel23writeStrongBinderVectorERKNSt3__16vectorINS_2spINS_7IBinderEEENS1_9allocatorIS5_EEEE`, `_ZN7android6Parcel25writeUniqueFileDescriptorERKNS_4base14unique_fd_implINS1_13DefaultCloserEEE` (+27 more in diff JSON); +exports (512): `_Z7sbeInitv`, `_Z9notifyFbcRKiRKmS0_S0_S0_S2_S2_`, `_ZN3com7android8graphics6libgui5flags9provider_E`, `_ZN7android10GLConsumer18onSlotCountChangedEi`, `_ZN7android10GLConsumer6createERKNS_2spINS_22IGraphicBufferConsumerEEEjbb`, `_ZN7android10GLConsumer6createERKNS_2spINS_22IGraphicBufferConsumerEEEjjbb`, `_ZN7android10GLConsumer6createEjbb`, `_ZN7android10GLConsumer6createEjjbb` (+504 more in diff JSON); -imports (4): `_ZN7android16SortedVectorImplaSERKS0_`, `_ZdlPv`, `geteuid`, `strcasecmp`
- Symbols changed `system/system/lib64/libbinder_rs.dylib.so`: -exports (145): `_RNvMNtCskMcVcAY5Idp_6binder5stateNtB2_12ProcessState16join_thread_pool`, `_RNvMNtCskMcVcAY5Idp_6binder5stateNtB2_12ProcessState17start_thread_pool`, `_RNvMNtCskMcVcAY5Idp_6binder5stateNtB2_12ProcessState32set_thread_pool_max_thread_count`, `_RNvMNtCskMcVcAY5Idp_6binder7serviceNtB2_16LazyServiceGuard3new`, `_RNvMs0_NtCskMcVcAY5Idp_6binder5errorNtB5_6Status13new_exception`, `_RNvMs0_NtCskMcVcAY5Idp_6binder5errorNtB5_6Status14exception_code`, `_RNvMs0_NtCskMcVcAY5Idp_6binder5errorNtB5_6Status15get_description`, `_RNvMs0_NtCskMcVcAY5Idp_6binder5errorNtB5_6Status17transaction_error` (+137 more in diff JSON); +imports (90): `ABinderRpc_Accessor_asBinder`, `ABinderRpc_Accessor_delegateAccessor`, `ABinderRpc_Accessor_delete`, `ABinderRpc_Accessor_fromBinder`, `ABinderRpc_unregisterAccessorProvider`, `APersistableBundle_delete`, `APersistableBundle_dup`, `APersistableBundle_erase` (+82 more in diff JSON); +exports (181): `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle10get_double`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle10get_string`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle10insert_int`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle11get_int_vec`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle11insert_bool`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle11insert_long`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle12get_bool_vec`, `_RNvMNtCsg8s7oPYrYxu_6binder18persistable_bundleNtB2_17PersistableBundle12get_long_vec` (+173 more in diff JSON); -imports (37): `AIBinder_Class_setHandleShellCommand`, `_RNvMNtNtNtNtCsgTLuu8FROG9_3std3sys4sync5mutex5futexNtB2_5Mutex14lock_contended`, `_RNvMNtNtNtNtCsgTLuu8FROG9_3std3sys4sync5mutex5futexNtB2_5Mutex4wake`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs4_NtNtCsbEj9qdI97k2_4core3ffi5c_strNtB5_4CStr6to_str`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish` (+29 more in diff JSON)
- Symbols changed `system/system/lib64/libclap.dylib.so`: -exports (231): `_RNvMNtNtCsiLbyA6VWjN1_4clap6output3fmtNtB2_9Colorizer12with_content`, `_RNvMNtNtCsiLbyA6VWjN1_4clap6output5usageNtB2_5Usage23create_usage_with_title`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder3argNtB2_3Arg16trailing_var_arg`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder6os_strNtB2_5OsStr12to_os_string`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command10print_help`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command11render_help`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command12arg_internal`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command12debug_assert` (+223 more in diff JSON); +exports (1): `rust_metadata_clap_3d84e60a05262916`; -imports (124): `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs4next`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs4peek`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs4seek`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs9remaining`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12insert_bytes`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtNtNtNtCsgTLuu8FROG9_3std3sys4sync5mutex5futexNtB2_5Mutex4wake` (+116 more in diff JSON)
- Symbols changed `system_ext/lib/libaudiopolicymanagerimpl.so`: -exports (9): `_ZN7android17intersectAndOrderINSt3__13setIjNS1_4lessIjEENS1_9allocatorIjEEEENS1_7greaterIjEEEENS1_6vectorINT_10value_typeENS5_ISC_EEEERKSB_SG_T0_`, `_ZN7android17intersectAndOrderINSt3__13setIjNS1_4lessIjEENS1_9allocatorIjEEEES4_EENS1_6vectorINT_10value_typeENS5_ISA_EEEERKS9_SE_T0_`, `_ZTCN7android16DeviceDescriptorE292_NS_15PolicyAudioPortE`, `_ZTCN7android16DeviceDescriptorE320_NS_21PolicyAudioPortConfigE`, `_ZTCN7android16DeviceDescriptorE80_NS_15AudioPortConfigE`, `_ZThn292_N7android16DeviceDescriptor6attachERKNS_2spINS_8HwModuleEEE`, `_ZThn292_N7android16DeviceDescriptor6detachEv`, `_ZThn80_N7android16DeviceDescriptor20applyAudioPortConfigEPK17audio_port_configPS1_` (+1 more in diff JSON); +imports (219): `_ZN14AudioCloudCtrl12CloudCtrlFwk12data_fwk_mapE`, `_ZN14AudioCloudCtrl12CloudCtrlFwk14isKvPairsExistEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk18isSupportCloudCtrlE`, `_ZN7android10VectorImpl13editArrayImplEv`, `_ZN7android10VectorImpl3addEPKv`, `_ZN7android10VectorImpl5clearEv`, `_ZN7android10VectorImpl8insertAtEPKvjj`, `_ZN7android10VectorImplC2ERKS0_` (+211 more in diff JSON); +exports (715): `_Z16get_headset_type15audio_devices_t`, `_Z25send_cinema_mode_to_xlog_PKc`, `_Z27send_headphone_type_to_xlog15audio_devices_tPKc14audio_format_tS1_`, `_Z30send_projection_screen_to_xlogi`, `_ZN3com7android5media5audio9provider_E`, `_ZN7android10AudioPatchC1EPK11audio_patchj`, `_ZN7android10AudioPatchC2EPK11audio_patchj`, `_ZN7android12engineConfig10xmlDeleterI7_xmlDocEE` (+707 more in diff JSON); -imports (6): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcj`, `_ZThn80_NK7android20DeviceDescriptorBase17toAudioPortConfigEP17audio_port_configPKS1_`, `_ZdlPv`, `memcpy`, `memmove`, `memset`
- Symbols changed `system/system/lib/libinput.so`: -exports (214): `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy` (+206 more in diff JSON); +imports (13): `_ZN3fmt3v117vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_7contextEEE`, `_ZN7android6Parcel12writeString8ERKNS_7String8E`, `_ZN7android9companion13virtualdevice5flags9provider_E`, `_ZNK7android6Parcel11readString8Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEjc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSEc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEd` (+5 more in diff JSON); +exports (522): `_RNvCs3Bhxp3AfUES_3log10set_logger`, `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvCs7Nryk2KzUxC_14android_logger9init_once`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5build`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5parse` (+514 more in diff JSON); -imports (10): `_Unwind_Backtrace`, `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN7android6Parcel12writeCStringEPKc`, `_ZNK7android6Parcel11readCStringEv`, `_ZdlPv`, `atoi`, `getcwd` (+2 more in diff JSON)
- Symbols changed `system/system/lib64/libsocket2.dylib.so`: -exports (186): `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket10accept_raw`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket10local_addr`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket11nonblocking`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket11peek_sender`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket13recv_vectored`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket13send_vectored`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket15connect_timeout`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket15recv_with_flags` (+178 more in diff JSON); +imports (38): `_RNvMNtCs9ayzTb0J3Pg_3std4timeNtB2_7Instant3now`, `_RNvMNtCs9ayzTb0J3Pg_3std4timeNtB2_7Instant7elapsed`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList5entry`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList6finish`, `_RNvMs6_NtNtCs9ayzTb0J3Pg_3std2io5errorNtB5_5Error4__new`, `_RNvMs7_NtCsfFOaid8y7no_4core3fmtNtB5_9Formatter10debug_list` (+30 more in diff JSON); +exports (187): `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket10accept_raw`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket10local_addr`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket11nonblocking`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket11peek_sender`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket13recv_vectored`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket13send_vectored`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket15connect_timeout`, `_RNvMNtCs8VcAdbcWrzj_7socket26socketNtB2_6Socket15recv_with_flags` (+179 more in diff JSON); -imports (37): `_RNvMNtCsgTLuu8FROG9_3std4timeNtB2_7Instant3now`, `_RNvMNtCsgTLuu8FROG9_3std4timeNtB2_7Instant7elapsed`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter3pad` (+29 more in diff JSON)
- Symbols changed `system_ext/lib64/libaudiopolicymanagerimpl.so`: +imports (218): `_ZN14AudioCloudCtrl12CloudCtrlFwk12data_fwk_mapE`, `_ZN14AudioCloudCtrl12CloudCtrlFwk14isKvPairsExistEPKcS2_`, `_ZN14AudioCloudCtrl12CloudCtrlFwk18isSupportCloudCtrlE`, `_ZN7android10VectorImpl13editArrayImplEv`, `_ZN7android10VectorImpl3addEPKv`, `_ZN7android10VectorImpl5clearEv`, `_ZN7android10VectorImpl8insertAtEPKvmm`, `_ZN7android10VectorImplC2ERKS0_` (+210 more in diff JSON); +exports (557): `_Z16get_headset_type15audio_devices_t`, `_Z25send_cinema_mode_to_xlog_PKc`, `_Z27send_headphone_type_to_xlog15audio_devices_tPKc14audio_format_tS1_`, `_Z30send_projection_screen_to_xlogi`, `_ZN3com7android5media5audio9provider_E`, `_ZN7android10AudioPatchC1EPK11audio_patchj`, `_ZN7android10AudioPatchC2EPK11audio_patchj`, `_ZN7android12engineConfig10xmlDeleterI7_xmlDocEE` (+549 more in diff JSON); -imports (2): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZdlPv`
- Symbols changed `system/system/lib64/libaconfig_rust_proto.dylib.so`: -exports (123): `_RNvMs5_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB5_13Flag_metadata7purpose`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration10clear_name`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration11description`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration13mut_namespace`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration13set_namespace`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration15clear_namespace`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration15mut_description`, `_RNvMs_NtCsvBvsbkwwoV_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration15set_description` (+115 more in diff JSON); +imports (93): `_RNvMNtCs8LavjPUTXsQ_8protobuf11cached_sizeNtB2_10CachedSize3get`, `_RNvMNtCs8LavjPUTXsQ_8protobuf11cached_sizeNtB2_10CachedSize3set`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int32`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream11read_string`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream22read_raw_varint32_slow`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream22read_raw_varint64_slow`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream9check_eof` (+85 more in diff JSON); +exports (110): `_RNvMs5_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB5_13Flag_metadata7purpose`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration10clear_name`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration13mut_namespace`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration13set_namespace`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration15clear_namespace`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration15mut_description`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration15set_description`, `_RNvMs_NtCskkxJr20hUtW_18aconfig_rust_proto7aconfigNtB4_16Flag_declaration17clear_description` (+102 more in diff JSON); -imports (92): `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtCsl6PVfGnnOwv_8protobuf11cached_sizeNtB2_10CachedSize3get`, `_RNvMNtCsl6PVfGnnOwv_8protobuf11cached_sizeNtB2_10CachedSize3set`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int32`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream11read_string`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream22read_raw_varint32_slow` (+84 more in diff JSON)
- Symbols changed `system/system/lib64/libregex_syntax.dylib.so`: -exports (147): `_RNvCsi4RSmLmqZVt_12regex_syntax11escape_into`, `_RNvCsi4RSmLmqZVt_12regex_syntax17is_word_character`, `_RNvCsi4RSmLmqZVt_12regex_syntax21try_is_word_character`, `_RNvCsi4RSmLmqZVt_12regex_syntax6escape`, `_RNvMNtCsi4RSmLmqZVt_12regex_syntax3astNtB2_5Error7pattern`, `_RNvMNtCsi4RSmLmqZVt_12regex_syntax3hirNtB2_5Error7pattern`, `_RNvMNtCsi4RSmLmqZVt_12regex_syntax4utf8NtB2_12Utf8Sequence3len`, `_RNvMNtCsi4RSmLmqZVt_12regex_syntax4utf8NtB2_12Utf8Sequence7matches` (+139 more in diff JSON); +imports (67): `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList5entry`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList6finish`, `_RNvMs7_NtCsfFOaid8y7no_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs7_NtCsfFOaid8y7no_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs7_NtCsfFOaid8y7no_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish` (+59 more in diff JSON); +exports (130): `_RNvCslJajOe3FYXJ_12regex_syntax11escape_into`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax6escape`, `_RNvMNtCslJajOe3FYXJ_12regex_syntax4utf8NtB2_12Utf8Sequence7matches`, `_RNvMNtCslJajOe3FYXJ_12regex_syntax4utf8NtB2_12Utf8Sequence7reverse`, `_RNvMNtNtCslJajOe3FYXJ_12regex_syntax3ast7visitorNtB2_11HeapVisitor12induct_class`, `_RNvMNtNtCslJajOe3FYXJ_12regex_syntax3ast7visitorNtB2_11HeapVisitor3pop` (+122 more in diff JSON); -imports (62): `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field2_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter26debug_struct_field1_finish` (+54 more in diff JSON)
- Symbols changed `system/system/lib64/libinput.so`: -exports (189): `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy` (+181 more in diff JSON); +imports (13): `_ZN3fmt3v117vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_7contextEEE`, `_ZN7android6Parcel12writeString8ERKNS_7String8E`, `_ZN7android9companion13virtualdevice5flags9provider_E`, `_ZNK7android6Parcel11readString8Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEaSEc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEd` (+5 more in diff JSON); +exports (478): `_RNvCs3Bhxp3AfUES_3log10set_logger`, `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvCs7Nryk2KzUxC_14android_logger9init_once`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5build`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5parse` (+470 more in diff JSON); -imports (11): `_Unwind_Backtrace`, `_Unwind_GetIP`, `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN7android6Parcel12writeCStringEPKc`, `_ZNK7android6Parcel11readCStringEv`, `_ZdlPv`, `atoi` (+3 more in diff JSON)
- Symbols changed `system/system/bin/prng_seeder`: +imports (201): `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvMCsa5Bub1Mh56O_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMNtCs5reGX2apDAa_6anyhow3fmtNtNtB4_5error9ErrorImpl5debug`, `_RNvMNtNtCs41JFiqAhOgN_12clap_builder7builder12app_settingsNtB2_8AppFlags6is_set`, `_RNvMNtNtCs41JFiqAhOgN_12clap_builder7builder12arg_settingsNtB2_8ArgFlags5unset`, `_RNvMNtNtCs41JFiqAhOgN_12clap_builder7builder7commandNtB2_7Command12arg_internal`, `_RNvMNtNtCs41JFiqAhOgN_12clap_builder7builder7commandNtB2_7Command13render_usage_` (+193 more in diff JSON); -imports (185): `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMNtCs4Lia0CjfQRv_6anyhow3fmtNtNtB4_5error9ErrorImpl5debug`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs4fileNtB2_4File8from_std`, `_RNvMNtNtCs4n2JulaOD7q_5tokio4sync7oneshotNtB2_4Task9drop_task`, `_RNvMNtNtCs4n2JulaOD7q_5tokio7runtime7builderNtB2_7Builder18new_current_thread` (+177 more in diff JSON)
- Symbols changed `system/system/lib/libminikin.so`: -exports (180): `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy` (+172 more in diff JSON); +imports (8): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEjjjjjjPKc`, `_ZdaPvj`, `_ZdlPvj`, `calloc`, `com_android_text_flags_typeface_redesign_readonly`, `poll`, `posix_memalign`; +exports (326): `_RNvCs3Bhxp3AfUES_3log10set_logger`, `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvCs7Nryk2KzUxC_14android_logger9init_once`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5build`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5parse` (+318 more in diff JSON); -imports (11): `_Unwind_Backtrace`, `_ZdlPv`, `clock_gettime`, `com_android_text_flags_lazy_variation_instance`, `com_android_text_flags_letter_spacing_justification`, `com_android_text_flags_miui_layout_engine_second_version`, `com_android_text_flags_phrase_strict_fallback`, `com_android_text_flags_word_style_auto` (+3 more in diff JSON)
- Symbols changed `system/system/lib64/libminikin.so`: -exports (177): `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy` (+169 more in diff JSON); +imports (8): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZdaPvm`, `_ZdlPvm`, `calloc`, `com_android_text_flags_typeface_redesign_readonly`, `poll`, `posix_memalign`; +exports (327): `_RNvCs3Bhxp3AfUES_3log10set_logger`, `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCs5b3REH0QRha_6logger4init`, `_RNvCs7Nryk2KzUxC_14android_logger9init_once`, `_RNvCslJajOe3FYXJ_12regex_syntax17is_word_character`, `_RNvCslJajOe3FYXJ_12regex_syntax21try_is_word_character`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5build`, `_RNvMNtCs4hCtqQXZedT_10env_filter6filterNtB2_7Builder5parse` (+319 more in diff JSON); -imports (12): `_Unwind_Backtrace`, `_Unwind_GetIP`, `_ZdlPv`, `clock_gettime`, `com_android_text_flags_lazy_variation_instance`, `com_android_text_flags_letter_spacing_justification`, `com_android_text_flags_miui_layout_engine_second_version`, `com_android_text_flags_phrase_strict_fallback` (+4 more in diff JSON)
- Symbols changed `system/system/lib64/libhwui.so`: +imports (185): `AIBinder_Weak_delete`, `AIBinder_Weak_new`, `AIBinder_Weak_promote`, `AIBinder_decStrong`, `AIBinder_incStrong`, `AMEDIAFORMAT_KEY_COLOR_FORMAT`, `AMEDIAFORMAT_KEY_CSD_0`, `AMEDIAFORMAT_KEY_HEIGHT` (+177 more in diff JSON); +exports (230): `ABitmap_compressWithGainmap`, `_Z17sk_malloc_canfailmm`, `_Z24SkColorTypeBytesPerPixel11SkColorType`, `_Z25SkColorTypeIsAlwaysOpaque11SkColorType`, `_Z26SkFontMgr_New_Custom_Emptyv`, `_Z7sk_freePv`, `_ZN10SkPixelRef12setImmutableEv`, `_ZN10SkPixelRef18setImmutableWithIDEj` (+222 more in diff JSON); -imports (16): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN7minikin14FontCollection29createCollectionWithVariationERKNSt3__16vectorINS_13FontVariationENS1_9allocatorIS3_EEEE`, `_ZNK7minikin10FontFamily15getClosestMatchENS_9FontStyleE`, `_ZNK7minikin4Font19getAdjustedTypefaceEii`, `_ZNKSt9exception4whatEv`, `__strrchr_chk`, `com_android_text_flags_deprecate_ui_fonts`, `com_android_text_flags_fix_double_underline` (+8 more in diff JSON)
- Symbols changed `system/system/lib/libhwui.so`: +imports (183): `AIBinder_Weak_delete`, `AIBinder_Weak_new`, `AIBinder_Weak_promote`, `AIBinder_decStrong`, `AIBinder_incStrong`, `AMEDIAFORMAT_KEY_COLOR_FORMAT`, `AMEDIAFORMAT_KEY_CSD_0`, `AMEDIAFORMAT_KEY_HEIGHT` (+175 more in diff JSON); +exports (230): `ABitmap_compressWithGainmap`, `_Z17sk_malloc_canfailjj`, `_Z24SkColorTypeBytesPerPixel11SkColorType`, `_Z25SkColorTypeIsAlwaysOpaque11SkColorType`, `_Z26SkFontMgr_New_Custom_Emptyv`, `_Z7sk_freePv`, `_ZN10SkPixelRef12setImmutableEv`, `_ZN10SkPixelRef18setImmutableWithIDEj` (+222 more in diff JSON); -imports (18): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN7minikin14FontCollection29createCollectionWithVariationERKNSt3__16vectorINS_13FontVariationENS1_9allocatorIS3_EEEE`, `_ZNK7minikin10FontFamily15getClosestMatchENS_9FontStyleE`, `_ZNK7minikin4Font19getAdjustedTypefaceEii`, `_ZNKSt9exception4whatEv`, `com_android_text_flags_deprecate_ui_fonts`, `com_android_text_flags_fix_double_underline`, `com_android_text_flags_miui_layout_engine_second_version` (+10 more in diff JSON)
- Symbols changed `system/system/lib/libapexsupport.so`: -exports (175): `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String11try_reserve`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCsbEj9qdI97k2_4core4charNtB2_13EscapeUnicode3new`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int64`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10skip_field` (+167 more in diff JSON); +imports (2): `_ZdlPvj`, `posix_memalign`; +exports (165): `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int64`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10skip_field`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream11read_string`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream12read_unknown`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream14skip_raw_bytes`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream16read_string_into`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream22read_raw_varint32_slow` (+157 more in diff JSON); -imports (5): `_Unwind_Backtrace`, `_ZdlPv`, `getcwd`, `memalign`, `writev`
- Symbols changed `system/system/lib64/libapexsupport.so`: -exports (171): `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String11try_reserve`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtCsbEj9qdI97k2_4core4charNtB2_13EscapeUnicode3new`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCsfzVWbeeoR30_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int64`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream10skip_field` (+163 more in diff JSON); +imports (2): `_ZdlPvm`, `posix_memalign`; +exports (161): `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10push_limit`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10read_int64`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream10skip_field`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream11read_string`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream12read_unknown`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream14skip_raw_bytes`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream16read_string_into`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream22read_raw_varint32_slow` (+153 more in diff JSON); -imports (6): `_Unwind_Backtrace`, `_Unwind_GetIP`, `_ZdlPv`, `getcwd`, `memalign`, `writev`
- Symbols changed `system/system/lib64/libjni.dylib.so`: -exports (102): `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv10get_string`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv11get_java_vm`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv11get_version`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv13new_int_array`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv14new_byte_array`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv14new_char_array`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv14new_long_array`, `_RNvMNtNtCsj43ylv9pcH7_3jni7wrapper6jnienvNtB2_6JNIEnv15exception_check` (+94 more in diff JSON); +imports (56): `_RNvCs3Bhxp3AfUES_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCsfmiVlAwZgJe_5cesu813to_java_cesu8`, `_RNvCsfmiVlAwZgJe_5cesu815from_java_cesu8`, `_RNvMNtCsbT0JEzhv6Ol_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtNtNtNtCs9ayzTb0J3Pg_3std3sys12thread_local3key4racyNtB2_7LazyKey9lazy_init`, `_RNvMs2_NtCs9ayzTb0J3Pg_3std6threadNtB5_6Thread4name`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList5entry`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList6finish` (+48 more in diff JSON); +exports (101): `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv10get_string`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv11get_java_vm`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv11get_version`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv13new_int_array`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv14new_byte_array`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv14new_char_array`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv14new_long_array`, `_RNvMNtNtCs10sel9Z9wf6_3jni7wrapper6jnienvNtB2_6JNIEnv15exception_check` (+93 more in diff JSON); -imports (51): `_RNvCseqwShxSnhT0_5cesu813to_java_cesu8`, `_RNvCseqwShxSnhT0_5cesu815from_java_cesu8`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtNtCsgTLuu8FROG9_3std10sys_common16thread_local_keyNtB2_9StaticKey9lazy_init`, `_RNvMs2_NtCsgTLuu8FROG9_3std6threadNtB5_6Thread4name`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list` (+43 more in diff JSON)
- Symbols changed `system_ext/lib64/libcammsger.so`: -exports (100): `_ZN10optservice10reader_runEPv`, `_ZN10optservice11camOptMsger11getInstanceEv`, `_ZN10optservice11camOptMsger17camOptSendMessageEiPKci`, `_ZN10optservice11camOptMsger18camOptMessagerInitEv`, `_ZN10optservice11camOptMsger19notifyCameraConnectENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEiS7_`, `_ZN10optservice11camOptMsger22camOptRegisterCallbackEPFviPKciE`, `_ZN10optservice11camOptMsger22notifyCameraDisconnectENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEiS7_`, `_ZN10optservice11camOptMsgerC1Ev` (+92 more in diff JSON); +imports (54): `_ZN7android10VectorImpl13finish_vectorEv`, `_ZN7android10VectorImpl16editItemLocationEm`, `_ZN7android10VectorImplC2Emj`, `_ZN7android10VectorImplD2Ev`, `_ZN7android14CameraMetadata14getTagFromNameEPKcPKNS_19VendorTagDescriptorEPj`, `_ZN7android14CameraMetadataC1Ev`, `_ZN7android14CameraMetadataD1Ev`, `_ZN7android19VendorTagDescriptor28getGlobalVendorTagDescriptorEv` (+46 more in diff JSON); +exports (263): `_ZGVN4aidl7android8hardware6camera6device13ICameraDevice4hashE`, `_ZGVN4aidl7android8hardware6camera6device20ICameraDeviceSession4hashE`, `_ZGVN4aidl7android8hardware6camera6device21ICameraDeviceCallback4hashE`, `_ZGVN4aidl7android8hardware6camera6device21ICameraOfflineSession4hashE`, `_ZGVN4aidl7android8hardware6camera6device23ICameraInjectionSession4hashE`, `_ZGVZ13log_get_levelvE5level`, `_ZN12intent_aware8cammsger10reader_runEPv`, `_ZN12intent_aware8cammsger11MtkPlatform10notifyInitEv` (+255 more in diff JSON); -imports (4): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__19to_stringEi`, `_ZdlPv`
- Symbols changed `system/system/lib64/libaconfig_storage_file.dylib.so`: -exports (59): `_RNvCs84zYE8o9mEo_20aconfig_storage_file10list_flags`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file14get_table_size`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file14list_flags_cxx`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file18read_file_to_bytes`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file18read_u8_from_bytes`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file19read_u32_from_bytes`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file20list_flags_with_info`, `_RNvCs84zYE8o9mEo_20aconfig_storage_file24list_flags_with_info_cxx` (+51 more in diff JSON); +imports (91): `_RNvMNtCs5reGX2apDAa_6anyhow3fmtNtNtB4_5error9ErrorImpl5debug`, `_RNvMNtCs8LavjPUTXsQ_8protobuf18coded_input_streamNtB2_16CodedInputStream9check_eof`, `_RNvMNtCs8LavjPUTXsQ_8protobuf19coded_output_streamNtB2_17CodedOutputStream18reserve_additional`, `_RNvMNtCs8LavjPUTXsQ_8protobuf19coded_output_streamNtB2_17CodedOutputStream3vec`, `_RNvMNtCs8LavjPUTXsQ_8protobuf19coded_output_streamNtB2_17CodedOutputStream5flush`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList5entry`, `_RNvMs5_NtNtCsfFOaid8y7no_4core3fmt8buildersNtB5_9DebugList6finish`, `_RNvMs6_NtCs5reGX2apDAa_6anyhow5errorNtB5_9ErrorImpl5error` (+83 more in diff JSON); +exports (87): `_RNvCs1tNMbaSkRXL_20aconfig_storage_file10list_flags`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file14get_table_size`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file14list_flags_cxx`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file18read_file_to_bytes`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file18read_u8_from_bytes`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file19read_u32_from_bytes`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file19read_u64_from_bytes`, `_RNvCs1tNMbaSkRXL_20aconfig_storage_file20list_flags_with_info` (+79 more in diff JSON); -imports (88): `_RNvMNtCs4Lia0CjfQRv_6anyhow3fmtNtNtB4_5error9ErrorImpl5debug`, `_RNvMNtCsl6PVfGnnOwv_8protobuf18coded_input_streamNtB2_16CodedInputStream9check_eof`, `_RNvMNtCsl6PVfGnnOwv_8protobuf19coded_output_streamNtB2_17CodedOutputStream18reserve_additional`, `_RNvMNtCsl6PVfGnnOwv_8protobuf19coded_output_streamNtB2_17CodedOutputStream3vec`, `_RNvMNtCsl6PVfGnnOwv_8protobuf19coded_output_streamNtB2_17CodedOutputStream5flush`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field2_finish` (+80 more in diff JSON)
- Symbols changed `system/system/lib64/libaudiopolicymanagerdefault.so`: -exports (34): `_Z16get_headset_type15audio_devices_t`, `_Z27send_headphone_type_to_xlog15audio_devices_tPKc14audio_format_t`, `_Z30send_projection_screen_to_xlogv`, `_ZN7android10isNavigateENS_8String16E`, `_ZN7android13FadeInHandler17onMessageReceivedERKNS_2spINS_8AMessageEEE`, `_ZN7android13FadeInHandler5startEv`, `_ZN7android13FadeInHandlerD0Ev`, `_ZN7android13FadeInHandlerD1Ev` (+26 more in diff JSON); +imports (112): `_ZN14FeatureManager15isFeatureEnableEi`, `_ZN7android13FeatureOption25MTK_USING_VENDOR_BEFORE_VE`, `_ZN7android13SensorManager20getDynamicSensorListERNS_6VectorINS_6SensorEEE`, `_ZN7android13SensorManager21getInstanceForPackageERKNS_8String16E`, `_ZN7android14AudioParameter15keySamplingRateE`, `_ZN7android16ClientDescriptor18initClientInfoStubEv`, `_ZN7android16getFirstDeviceIdERKNSt3__16vectorIiNS0_9allocatorIiEEEE`, `_ZN7android19AudioPackageManager14getPackageNameEj` (+104 more in diff JSON); +exports (52): `LogNodes`, `_ZGVZN7android17SpatializerHelper36isStereoSpatializationFeatureEnabledEvE27stereoSpatializationEnabled`, `_ZN7android18AudioPolicyManager12isReuseInputEj15audio_session_t`, `_ZN7android18AudioPolicyManager13computeVolumeERNS_13IVolumeCurvesENS_12VolumeSourceEiRKNSt3__13setI15audio_devices_tNS4_4lessIS6_EENS4_9allocatorIS6_EEEEbb`, `_ZN7android18AudioPolicyManager13setIsCERegionEb`, `_ZN7android18AudioPolicyManager14setVoiceVolumeEfibi`, `_ZN7android18AudioPolicyManager15getInputForAttrE18audio_attributes_tii17audio_config_base19audio_input_flags_ti15audio_session_tRKNS_7content22AttributionSourceStateE`, `_ZN7android18AudioPolicyManager16getAppMaskByNameENS_8String16E` (+44 more in diff JSON); -imports (37): `_ZN22AudioPolicyManagerStub19checkDynamicLogInitEv`, `_ZN3com7android5media11audioserver9provider_E`, `_ZN7android20AudioInputDescriptor11getNavigateEv`, `_ZN7android20AudioInputDescriptor11setNavigateEb`, `_ZN7android20AudioInputDescriptor6getSVAEv`, `_ZN7android20AudioInputDescriptor6setSVAEb`, `_ZN7android20AudioInputDescriptorC1ERKNS_2spINS_9IOProfileEEEPNS_26AudioPolicyClientInterfaceE`, `_ZN7android20PermissionController17getPackagesForUidEjRNS_6VectorINS_8String16EEE` (+29 more in diff JSON)
- Symbols changed `system/system/lib/libaudioclient.so`: -exports (89): `_ZN15AudioClientStub18adjustMiuiLogLevelEj`, `_ZN15AudioClientStub18setDynamicLogLevelEj`, `_ZN15AudioClientStub22storeMiuiLogParametersEjb`, `_ZN7android10AudioTrack13mMaliciousAppE`, `_ZN7android10AudioTrack14isMaliciousAppENS_8String16E`, `_ZN7android10AudioTrack17getRoutedDeviceIdEv`, `_ZN7android10AudioTrack18isLongTimeZeroDataEPKvi`, `_ZN7android10AudioTrack19onAudioDeviceUpdateEii` (+81 more in diff JSON); +imports (54): `_ZN7android10mediautils7details14ServiceHandler11getInstanceINS_8String16EQoosr3stdE9is_same_vIT_PKcEsr3stdE9is_same_vIS5_S4_EEENSt3__110shared_ptrIS2_EERKS5_`, `_ZN7android15BatteryNotifier23noteDeviceUpdateToPowerEjiii`, `_ZN7android15BatteryNotifier28noteTrackVolumeUpdateToPowerEjiiff`, `_ZN7android16getFirstDeviceIdERKNSt3__16vectorIiNS0_9allocatorIiEEEE`, `_ZN7android17areDeviceIdsEqualERKNSt3__16vectorIiNS0_9allocatorIiEEEES6_`, `_ZN7android19getProcessNameByPidEPcj`, `_ZN7android5media19IAudioPolicyService10descriptorE`, `_ZN7android7MiEvent9putStringERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_` (+46 more in diff JSON); +exports (178): `LogNodes`, `_ZGVN7android24AudioPolicyServiceTraits3mCvE`, `_ZGVN7android24AudioPolicyServiceTraits6mMutexE`, `_ZGVN7android24AudioPolicyServiceTraits7mClientE`, `_ZGVN7android24AudioPolicyServiceTraits8mServiceE`, `_ZGVN7android25AudioFlingerServiceTraits3mCvE`, `_ZGVN7android25AudioFlingerServiceTraits6mMutexE`, `_ZGVN7android25AudioFlingerServiceTraits7mClientE` (+170 more in diff JSON); -imports (9): `_ZN7android14AudioParameter7valueOnE`, `_ZN7android15BatteryNotifier19noteMuteAudioInNeedEjiii`, `_ZN7android16SortedVectorImplaSERKS0_`, `_ZNSt3__118condition_variable10notify_oneEv`, `_ZdlPv`, `__open_2`, `__vsprintf_chk`, `fread` (+1 more in diff JSON)
- ... and 1572 more symbol-changed binaries in diff JSON

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 74 | 6 | 27 | 89 | 0 |
| `odm` | 19 | 13 | 187 | 975 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 363 | 196 | 521 | 954 | 164 |
| `system` | 334 | 209 | 2387 | 1416 | 1066 |
| `system_dlkm` | 0 | 0 | 62 | 9 | 0 |
| `system_ext` | 868 | 578 | 1284 | 546 | 595 |
| `vendor` | 26 | 12 | 268 | 5761 | 0 |
| `vendor_dlkm` | 3 | 0 | 242 | 8 | 0 |

> Note: 20 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `boot_ramdisk:vendor_boot/vendor_ramdisk00_type1:vendor_file_contexts, boot_ramdisk:vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts, boot_ramdisk:vendor_boot/vendor_ramdisk01_recovery:vendor_file_contexts, boot_ramdisk:vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts, kernel_modules:changed_md_list, vintf:hals_md_list, init_and_fstab:changed_md_list, init_and_fstab:system/system/etc/init/atrace.rc`, ....
