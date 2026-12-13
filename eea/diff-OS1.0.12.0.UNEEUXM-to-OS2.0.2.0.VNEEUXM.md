# Firmware Diff: `OS1.0.12.0.UNEEUXM` -> `OS2.0.2.0.VNEEUXM`

**Device:** Xiaomi 14T (`degas`, `MediaTek Dimensity 8300 Ultra (MT6897)`) | **Region:** Europe (EEA) (`eea`)

## Executive Overview

| Field | From | To |
|---|---|---|
| Version | `OS1.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| Build Date | 2024-11-15 | 2024-11-27 |
| HyperOS | 1.0 | 2.0 |
| Android | 14.0 | 15.0 |
| Security Patch | 2024-11-01 | 2024-11-01 |
| Anti-Rollback (`anti_version`) | `1` | `1` (`unchanged`) |
| Kernel | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` | `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023` |

## At-a-Glance Summary

| Metric | Count / Status |
|---|---|
| Fastboot files changed / added / removed | 46 total (45 modified, 1 added, 0 removed; 14 unchanged) |
| Dynamic `super` partitions resized / added / removed | 7 resized, 0 added, 0 removed |
| Kernel / DTB / DTBO / Modem changed | kernel=False, dtb=True, dtbo=True, modem=True |
| Functional property changes (metadata churn) | 141 functional (50 build-metadata props, 38 regional cust/opcust *.prop profiles folded) |
| VINTF HAL changes | 275 |
| APKs added / removed / updated | +35 / -37 / ~328 |
| APEX modules added / removed / updated | +5 / -3 / ~33 |
| Partition filesystem entries | +2368 / -657 / ~3380 (10032 unchanged, 1657 derived `.odex`/`.vdex`/`.fsv_meta`/etc. folded) |

## Boot, Kernel, Ramdisks & Device Tree

- **Kernel version unchanged:** `Linux version 6.1.78-android14-11-gb6577b760481-ab12075023`

- **`init_boot.img`**: `ramdisk`: +3 / -0 / ~2 entries
- **`vendor_boot.img`**: `vendor_ramdisk00_type1`: +1 / -0 / ~234 entries; `vendor_ramdisk01_recovery`: +60 / -0 / ~7 entries
- **Kernel modules (`.ko`)**: 512 -> 514 (+2 / -0 / ~452 changed)

<details>
<summary>Kernel module (`.ko`) details</summary>

- Added: `vendor_boot/lib/modules/crash_module.ko`
- Added: `vendor_dlkm/lib/modules/powersave.ko`
- Uniform vermagic change across all 452 changed modules: `6.1.78-android14-11-ga1e277088b4b SMP preempt mod_unload modversions aarch64` -> `6.1.78-android14-11-g2eaecb8598d9 SMP preempt mod_unload modversions aarch64`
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
- Changed: `vendor_boot/lib/modules/clk-mt6897-cam.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-ccu.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-img.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-mdpsys.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-mmsys.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-peri.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-vcodec.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897-vlp.ko`
- Changed: `vendor_boot/lib/modules/clk-mt6897.ko`
- Changed: `vendor_boot/lib/modules/clkbuf.ko`
- Changed: `vendor_boot/lib/modules/cmdq-platform-mt6897.ko`
- Changed: `vendor_boot/lib/modules/cmdq_helper_inf.ko`
- Changed: `vendor_boot/lib/modules/cpq.ko`
- Changed: `vendor_boot/lib/modules/cqhci.ko`
- Changed: `vendor_boot/lib/modules/dbg_error_flag.ko`
- Changed: `vendor_boot/lib/modules/dbgtop-drm.ko`
- Changed: `vendor_boot/lib/modules/debug_ext.ko`
- Changed: `vendor_boot/lib/modules/device-apc-common.ko`
- Changed: `vendor_boot/lib/modules/device-apc-mt6897.ko`
- Changed: `vendor_boot/lib/modules/drm_display_helper.ko`
- ... and 412 more changed modules in diff JSON

</details>

<details>
<summary>Ramdisk config diffs (7 file(s))</summary>

**`init_boot/ramdisk:system/etc/ramdisk/build.prop`**

```diff
--- a/ramdisk:system/etc/ramdisk/build.prop
+++ b/ramdisk:system/etc/ramdisk/build.prop
@@ -10,11 +10,11 @@
 ro.product.bootimage.marketname=Xiaomi 14T
 ro.product.bootimage.cert=2406APNFAG
-ro.bootimage.build.date=Fri Nov 15 11:50:07 UTC 2024
-ro.bootimage.build.date.utc=1731671407
-ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys
+ro.bootimage.build.date=Tue Nov 26 16:21:50 UTC 2024
+ro.bootimage.build.date.utc=1732638110
+ro.bootimage.build.fingerprint=Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys
 ro.bootimage.build.id=UP1A.231005.007
 ro.bootimage.build.tags=release-keys
 ro.bootimage.build.type=user
-ro.bootimage.build.version.incremental=V816.0.12.0.UNEEUXM
+ro.bootimage.build.version.incremental=OS2.0.2.0.VNEEUXM
 ro.bootimage.build.version.release=14
 ro.bootimage.build.version.release_or_codename=14
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_file_contexts
+++ b/vendor_ramdisk00_type1:vendor_file_contexts
@@ -122,4 +122,5 @@
 /(vendor|odm)/lib(64)?/libanc_single_bokeh\.so           u:object_r:same_process_hal_file:s0
 /(odm|vendor|system/vendor)/bin/mlipayd_mitee     u:object_r:hal_mlipay_default_exec:s0
+/(vendor|odm|system/vendor)/etc/charger(/.*)?       u:object_r:batteryantiaging_cfg_file:s0
 /(vendor|system/vendor|odm)/bin/hw/mfp-daemon   u:object_r:hal_fingerprint_default_exec:s0
 /(vendor|system/vendor)/bin/general_service64           u:object_r:minidump64_exec:s0
@@ -307,4 +308,5 @@
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys.common.service     u:object_r:hal_misysimpl_default_exec:s0
 /(vendor|system\/vendor)/bin/hw/android\.hardware\.identity-service\.mitee@5\.0  u:object_r:hal_identity_default_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor\.xiaomi\.hardware\.videoservice-service      u:object_r:hal_videoservice_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.secure_element-service\.nxp            u:object_r:hal_secure_element_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.contexthub@1\.[0-9]+-service     u:object_r:hal_contexthub_default_exec:s0
@@ -315,4 +317,5 @@
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.fingerprint-service u:object_r:hal_fingerprint_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.soter@1\.0-service           u:object_r:teei_hal_wechat_exec:s0
+/(odm|vendor/odm|system/vendor)/bin/vendor\.xiaomi\.hardware\.mikeybag-service     u:object_r:hal_mikeybag_default_exec:s0
 /(vendor|system/vendor|odm)/bin/hw/vendor.xiaomi.hardware.fx.tunnel-service u:object_r:hal_fingerprint_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.broadcastradio@\d+\.\d+-service u:object_r:hal_broadcastradio_default_exec:s0
@@ -351,4 +354,5 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.identity@1\.0-service\.trustonic u:object_r:hal_identity_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.secure_element@1\.2-service-tms       u:object_r:hal_secure_element_default_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.batteryantiaging-service     u:object_r:hal_batteryantiaging_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.keymaster@4\.1-javacard.service      u:object_r:hal_keymaster_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.biometrics\.face-service\.example u:object_r:hal_face_default_exec:s0
@@ -533,4 +537,5 @@
 /dev/als_ps(/.*)?     u:object_r:als_ps_device:s0
 /dev/hidraw[0-9]*                  u:object_r:hidraw_device:s0
+/dev/fs16xx(/.*)?  u:object_r:fs16xx_device:s0
 /mnt/rescue(/.*)?           u:object_r:cache_file:s0
 /dev/gpsmdl.*(/.*)? u:object_r:gpsmdl_device:s0
@@ -591,4 +596,5 @@
 /vendor/lib(64)?/libanc_dc_base\.so                       u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libmiai_deblur\.so                       u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/libmvpu_config\.so                      u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libglslcompiler\.so     u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libpq_cust_base\.so                              u:object_r:same_process_hal_file:s0
@@ -635,4 +641,6 @@
 /vendor/lib(64)?/com.xiaomi.plugin.hdr\.so                u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/com.xiaomi.plugin.ldc\.so                u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/libmvpu_engine_25_pub\.so               u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/libmvpu_pattern_25_pub\.so              u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/hw/vulkan\.mali\.mt[0-9]+\.so    u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libHalSuperSensorServer\.so              u:object_r:same_process_hal_file:s0
@@ -649,4 +657,6 @@
 /vendor/lib(64)?/com.xiaomi.plugin.swflip\.so             u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/com.xiaomi.plugin.miaiie\.so             u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/mt6897/libneuron_runtime\.so             u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/mt6989/libneuron_runtime\.so             u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/hw/gralloc\.mt[0-9]+[a-z]*\.so   u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/arm\.graphics-ndk_platform\.so                   u:object_r:same_process_hal_file:s0
@@ -805,4 +815,5 @@
 /data/log_temp(/.*)?                u:object_r:logtemp_data_file:s0
 /vendor/app/t6(/.*)? u:object_r:tkcore_systa_file:s0
+/sys/powersave(/.*)?                                 u:object_r:sysfs_power_save:s0
 /dev/v4l-subdev.*    u:object_r:mtk_v4l2_media_device:s0
 /data/duraspeed(/.*)? u:object_r:duraspeed_data_file:s0
@@ -951,4 +962,5 @@
 /dev/socket/netdiag(/.*)? u:object_r:netdiag_socket:s0
 /data/vendor/t6/app(/.*)?  u:object_r:tkcore_spta_file:s0
+/mnt/rescue/misight(/.*)?               u:object_r:data_log_misight_file:s0
 /data/vendor/images(/.*)?               u:object_r:ta_data_file:s0
 /data/vendor/fpdump(/.*)?                       u:object_r:vendor_fingerprint_data_file_fpdump:s0
@@ -1184,4 +1196,5 @@
 /dev/socket/rild-mtk-ut-2-md2(/.*)?  u:object_r:rild_mtk_ut_2_md2_socket:s0
 /mnt/rescue/update_engine_log(/.*)?     u:object_r:update_engine_log_data_file:s0
+/data/vendor/batteryantiaging(/.*)?         u:object_r:batteryantiaging_cache_file:s0
 /dev/block/by-name/loader_ext(_[ab])?               u:object_r:loader_ext_block_device:s0
 /dev/block/by-name/connsys_bt(_[ab])?               u:object_r:connsys_bt_block_device:s0
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_property_contexts
+++ b/vendor_ramdisk00_type1:vendor_property_contexts
@@ -448,4 +448,6 @@
 
 persist.vendor.mtk_dc_call_capability u:object_r:vendor_mtk_dc_call_prop:s0
+
+persist.vendor.mtk.dch.enable u:object_r:vendor_mtk_dc_call_prop:s0
 
 persist.vendor.service.atci u:object_r:vendor_mtk_persist_service_atci_prop:s0
@@ -843,7 +845,4 @@
 vendor.miui.wifi.p2p.enable160m u:object_r:vendor_miui_wifi_p2p_feature_prop:s0
 vendor.miui.wifi.p2p.enablemlo u:object_r:vendor_miui_wifi_p2p_feature_prop:s0
-
-#gps_l1_only
-persist.vendor.gps.l1.only       u:object_r:vendor_gps_l1only_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -898,4 +897,7 @@
 persist.vendor.watermark_scale_factor u:object_r:vendor_wmark_prop:s0 exact int
 
+#gps_l1_only
+persist.vendor.gps.l1.only       u:object_r:vendor_gps_l1only_prop:s0
+
 # wlan logs
 persist.vendor.tcpdump.enable u:object_r:vendor_wlan_logs_prop:s0
@@ -904,4 +906,7 @@
 #wifi disable_eht
 persist.vendor.wlan.disable.eht          u:object_r:vendor_wlan_eht_prop:s0
+
+# mm video
+persist.vendor.video.vpp.json.broken          u:object_r:vendor_video_mi_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -944,4 +949,9 @@
 persist.vendor.sys.applet_configuration.status     u:object_r:vendor_payment_security_prop:s0
 persist.vendor.sys.keymint_configuration.status    u:object_r:vendor_payment_security_prop:s0
+
+# neccessary for n11a
+ro.boot.socid                                      u:object_r:vendor_cpuid_prop:s0
+odm.security.socid.trigger                         u:object_r:vendor_payment_security_prop:s0
+odm.security.socid.provision.status                u:object_r:vendor_payment_security_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -949,4 +959,5 @@
 persist.vendor.sys.pay.fido              u:object_r:vendor_payment_security_prop:s0
 persist.vendor.sys.pay.fido2             u:object_r:vendor_payment_security_prop:s0
+persist.vendor.sys.pay.fido2pass         u:object_r:vendor_payment_security_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -956,6 +967,11 @@
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
-#line 1 "vendor/xiaomi/proprietary/miface/impl/sepolicy/common/property_contexts"
-persist.vendor.security.securecamera      u:object_r:vendor_secure_camera_prop:s0
+#line 1 "vendor/xiaomi/proprietary/miface/impl/res/sepolicy/common/property_contexts"
+
+vendor.miface.*         u:object_r:vendor_miface_prop:s0
+ro.vendor.miface.*      u:object_r:vendor_miface_prop:s0
+persist.vendor.miface.* u:object_r:vendor_miface_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
 #line 1 "vendor/xiaomi/proprietary/miriskmanager/impl/sepolicy/property_contexts"
 odm.security.rootpub.trigger                  u:object_r:vendor_payment_security_prop:s0
@@ -963,4 +979,8 @@
 odm.security.rootpub.load                     u:object_r:vendor_payment_security_prop:s0
 odm.security.rotatekey.load                   u:object_r:vendor_payment_security_prop:s0
+#line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "vendor/xiaomi/proprietary/batteryantiaging/aidl/default/sepolicy/mtk_unwireless/property_contexts"
+persist.vendor.batteryantiaging     u:object_r:vendor_batteryantiaging_prop:s0
 #line 1 "out/out_hal/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1102,4 +1122,8 @@
 ro.vendor.disable_idle_fps.threshold        u:object_r:vendor_displayfeature_prop:s0
 
+ro.vendor.mi_sf.idle_disable_add_gray.enable        u:object_r:vendor_displayfeature_prop:s0
+
+ro.vendor.mi_sf.idle_disable_add_gray.level        u:object_r:vendor_displayfeature_prop:s0
+
 vendor.hbm.enable            u:object_r:vendor_displayfeature_prop:s0
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk00_type1:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk00_type1:vendor_service_contexts
+++ b/vendor_ramdisk00_type1:vendor_service_contexts
@@ -144,9 +144,12 @@
 vendor.xiaomi.hardware.vsimapp.IVSIMService/default        u:object_r:hal_vsimapp_service:s0
 vendor.xiaomi.hardware.otrpagent2.IOTrPAgent/default        u:object_r:hal_otrpagent_service:s0
-vendor.xiaomi.hardware.seccam.IMiSecCam/default  u:object_r:hal_miface_service:s0
+vendor.xiaomi.hardware.aon.IAlwaysOn/miaonservicebymiface u:object_r:hal_miface_service:s0
+vendor.xiaomi.hardware.aek.IAEKService/default            u:object_r:hal_miface_service:s0
 vendor.xiaomi.hardware.mrm.IMrm/default            u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mrm.IMiCertificate/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mrm.IMrmRemoteAuth/default  u:object_r:hal_mrm_service:s0
+vendor.xiaomi.hardware.mikeybag.IMiKeyBagService/default       u:object_r:hal_mikeybag_service:s0
 vendor.xiaomi.hardware.micharge.IMiCharge/default   u:object_r:hal_micharge_service:s0
+vendor.xiaomi.hardware.batteryantiaging.IBatteryAntiAging/default   u:object_r:hal_batteryantiaging_service:s0
 vendor.xiaomi.hw.touchfeature.ITouchFeature/default u:object_r:hal_touchfeature_xiaomi_service:s0
 com.goodix.FingerprintService                                           u:object_r:goodix_fingerprint_service:s0
@@ -165,4 +168,5 @@
 vendor.xiaomi.hardware.mtkblackbox.IMtkblackboxImpl/default       u:object_r:hal_mtkblackboximpl_service:s0
 vendor.novatek.hardware.visdisplaysrv.IVisdisplaysrv/default         u:object_r:hal_visdisplaysrv_service:s0
+vendor.xiaomi.hardware.videoservice.IVideoService/default   u:object_r:hal_videoservice_service:s0
 android.hardware.security.keymint.IKeyMintDevice/strongbox      u:object_r:hal_keymint_service:s0
 android.hardware.security.sharedsecret.ISharedSecret/strongbox  u:object_r:hal_sharedsecret_service:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_file_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_file_contexts
+++ b/vendor_ramdisk01_recovery:vendor_file_contexts
@@ -122,4 +122,5 @@
 /(vendor|odm)/lib(64)?/libanc_single_bokeh\.so           u:object_r:same_process_hal_file:s0
 /(odm|vendor|system/vendor)/bin/mlipayd_mitee     u:object_r:hal_mlipay_default_exec:s0
+/(vendor|odm|system/vendor)/etc/charger(/.*)?       u:object_r:batteryantiaging_cfg_file:s0
 /(vendor|system/vendor|odm)/bin/hw/mfp-daemon   u:object_r:hal_fingerprint_default_exec:s0
 /(vendor|system/vendor)/bin/general_service64           u:object_r:minidump64_exec:s0
@@ -303,4 +304,5 @@
 /(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.misys.common.service     u:object_r:hal_misysimpl_default_exec:s0
 /(vendor|system\/vendor)/bin/hw/android\.hardware\.identity-service\.mitee@5\.0  u:object_r:hal_identity_default_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor\.xiaomi\.hardware\.videoservice-service      u:object_r:hal_videoservice_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.secure_element-service\.nxp            u:object_r:hal_secure_element_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.contexthub@1\.[0-9]+-service     u:object_r:hal_contexthub_default_exec:s0
@@ -311,4 +313,5 @@
 /(vendor|system/vendor)/bin/hw/vendor\.mediatek\.hardware\.fingerprint-service u:object_r:hal_fingerprint_default_exec:s0
 /(vendor|system/vendor)/bin/hw/vendor\.microtrust\.hardware\.soter@1\.0-service           u:object_r:teei_hal_wechat_exec:s0
+/(odm|vendor/odm|system/vendor)/bin/vendor\.xiaomi\.hardware\.mikeybag-service     u:object_r:hal_mikeybag_default_exec:s0
 /(vendor|system/vendor|odm)/bin/hw/vendor.xiaomi.hardware.fx.tunnel-service u:object_r:hal_fingerprint_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.broadcastradio@\d+\.\d+-service u:object_r:hal_broadcastradio_default_exec:s0
@@ -347,4 +350,5 @@
 /(vendor|system/vendor)/bin/hw/android\.hardware\.identity@1\.0-service\.trustonic u:object_r:hal_identity_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.secure_element@1\.2-service-tms       u:object_r:hal_secure_element_default_exec:s0
+/(vendor|system/vendor)/bin/hw/vendor.xiaomi.hardware.batteryantiaging-service     u:object_r:hal_batteryantiaging_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.keymaster@4\.1-javacard.service      u:object_r:hal_keymaster_default_exec:s0
 /(vendor|system/vendor)/bin/hw/android\.hardware\.biometrics\.face-service\.example u:object_r:hal_face_default_exec:s0
@@ -529,4 +533,5 @@
 /dev/als_ps(/.*)?     u:object_r:als_ps_device:s0
 /dev/hidraw[0-9]*                  u:object_r:hidraw_device:s0
+/dev/fs16xx(/.*)?  u:object_r:fs16xx_device:s0
 /mnt/rescue(/.*)?           u:object_r:cache_file:s0
 /dev/gpsmdl.*(/.*)? u:object_r:gpsmdl_device:s0
@@ -587,4 +592,5 @@
 /vendor/lib(64)?/libanc_dc_base\.so                       u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libmiai_deblur\.so                       u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/libmvpu_config\.so                      u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libglslcompiler\.so     u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libpq_cust_base\.so                              u:object_r:same_process_hal_file:s0
@@ -631,4 +637,6 @@
 /vendor/lib(64)?/com.xiaomi.plugin.hdr\.so                u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/com.xiaomi.plugin.ldc\.so                u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/libmvpu_engine_25_pub\.so               u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/libmvpu_pattern_25_pub\.so              u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/hw/vulkan\.mali\.mt[0-9]+\.so    u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/libHalSuperSensorServer\.so              u:object_r:same_process_hal_file:s0
@@ -645,4 +653,6 @@
 /vendor/lib(64)?/com.xiaomi.plugin.swflip\.so             u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/com.xiaomi.plugin.miaiie\.so             u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/mt6897/libneuron_runtime\.so             u:object_r:same_process_hal_file:s0
+/vendor/lib(64)?/mt6989/libneuron_runtime\.so             u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/hw/gralloc\.mt[0-9]+[a-z]*\.so   u:object_r:same_process_hal_file:s0
 /vendor/lib(64)?/arm\.graphics-ndk_platform\.so                   u:object_r:same_process_hal_file:s0
@@ -801,4 +811,5 @@
 /data/log_temp(/.*)?                u:object_r:logtemp_data_file:s0
 /vendor/app/t6(/.*)? u:object_r:tkcore_systa_file:s0
+/sys/powersave(/.*)?                                 u:object_r:sysfs_power_save:s0
 /dev/v4l-subdev.*    u:object_r:mtk_v4l2_media_device:s0
 /data/duraspeed(/.*)? u:object_r:duraspeed_data_file:s0
@@ -946,4 +957,5 @@
 /dev/socket/netdiag(/.*)? u:object_r:netdiag_socket:s0
 /data/vendor/t6/app(/.*)?  u:object_r:tkcore_spta_file:s0
+/mnt/rescue/misight(/.*)?               u:object_r:data_log_misight_file:s0
 /data/vendor/images(/.*)?               u:object_r:ta_data_file:s0
 /data/vendor/fpdump(/.*)?                       u:object_r:vendor_fingerprint_data_file_fpdump:s0
@@ -1179,4 +1191,5 @@
 /dev/socket/rild-mtk-ut-2-md2(/.*)?  u:object_r:rild_mtk_ut_2_md2_socket:s0
 /mnt/rescue/update_engine_log(/.*)?     u:object_r:update_engine_log_data_file:s0
+/data/vendor/batteryantiaging(/.*)?         u:object_r:batteryantiaging_cache_file:s0
 /dev/block/by-name/loader_ext(_[ab])?               u:object_r:loader_ext_block_device:s0
 /dev/block/by-name/connsys_bt(_[ab])?               u:object_r:connsys_bt_block_device:s0
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_property_contexts
+++ b/vendor_ramdisk01_recovery:vendor_property_contexts
@@ -448,4 +448,6 @@
 
 persist.vendor.mtk_dc_call_capability u:object_r:vendor_mtk_dc_call_prop:s0
+
+persist.vendor.mtk.dch.enable u:object_r:vendor_mtk_dc_call_prop:s0
 
 persist.vendor.service.atci u:object_r:vendor_mtk_persist_service_atci_prop:s0
@@ -843,7 +845,4 @@
 vendor.miui.wifi.p2p.enable160m u:object_r:vendor_miui_wifi_p2p_feature_prop:s0
 vendor.miui.wifi.p2p.enablemlo u:object_r:vendor_miui_wifi_p2p_feature_prop:s0
-
-#gps_l1_only
-persist.vendor.gps.l1.only       u:object_r:vendor_gps_l1only_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -898,4 +897,7 @@
 persist.vendor.watermark_scale_factor u:object_r:vendor_wmark_prop:s0 exact int
 
+#gps_l1_only
+persist.vendor.gps.l1.only       u:object_r:vendor_gps_l1only_prop:s0
+
 # wlan logs
 persist.vendor.tcpdump.enable u:object_r:vendor_wlan_logs_prop:s0
@@ -904,4 +906,7 @@
 #wifi disable_eht
 persist.vendor.wlan.disable.eht          u:object_r:vendor_wlan_eht_prop:s0
+
+# mm video
+persist.vendor.video.vpp.json.broken          u:object_r:vendor_video_mi_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -944,4 +949,9 @@
 persist.vendor.sys.applet_configuration.status     u:object_r:vendor_payment_security_prop:s0
 persist.vendor.sys.keymint_configuration.status    u:object_r:vendor_payment_security_prop:s0
+
+# neccessary for n11a
+ro.boot.socid                                      u:object_r:vendor_cpuid_prop:s0
+odm.security.socid.trigger                         u:object_r:vendor_payment_security_prop:s0
+odm.security.socid.provision.status                u:object_r:vendor_payment_security_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -951,6 +961,11 @@
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
-#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/miface/impl/sepolicy/common/property_contexts"
-persist.vendor.security.securecamera      u:object_r:vendor_secure_camera_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/miface/impl/res/sepolicy/common/property_contexts"
+
+vendor.miface.*         u:object_r:vendor_miface_prop:s0
+ro.vendor.miface.*      u:object_r:vendor_miface_prop:s0
+persist.vendor.miface.* u:object_r:vendor_miface_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/miriskmanager/impl/sepolicy/property_contexts"
 odm.security.rootpub.trigger                  u:object_r:vendor_payment_security_prop:s0
@@ -958,4 +973,8 @@
 odm.security.rootpub.load                     u:object_r:vendor_payment_security_prop:s0
 odm.security.rotatekey.load                   u:object_r:vendor_payment_security_prop:s0
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
+
+#line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/namespace_checked/vendor/xiaomi/proprietary/batteryantiaging/aidl/default/sepolicy/mtk/property_contexts"
+persist.vendor.batteryantiaging     u:object_r:vendor_batteryantiaging_prop:s0
 #line 1 "out/out_vext/soong/.intermediates/system/sepolicy/contexts/vendor_property_contexts/android_common/gen/newline"
 
@@ -1097,4 +1116,8 @@
 ro.vendor.disable_idle_fps.threshold        u:object_r:vendor_displayfeature_prop:s0
 
+ro.vendor.mi_sf.idle_disable_add_gray.enable        u:object_r:vendor_displayfeature_prop:s0
+
+ro.vendor.mi_sf.idle_disable_add_gray.level        u:object_r:vendor_displayfeature_prop:s0
+
 vendor.hbm.enable            u:object_r:vendor_displayfeature_prop:s0
 
@@ -1267,4 +1290,7 @@
 ro.vendor.display.hyperos.miDualDPU_support        u:object_r:vendor_displayfeature_prop:s0
 
+# property for hyperos dualDPU gamebox version
+ro.vendor.display.hyperos.miDualDPU_gamebox_version        u:object_r:vendor_displayfeature_prop:s0
... (truncated at 80 lines; compare full snapshots)
```

**`vendor_boot/vendor_ramdisk01_recovery:vendor_service_contexts`**

```diff
--- a/vendor_ramdisk01_recovery:vendor_service_contexts
+++ b/vendor_ramdisk01_recovery:vendor_service_contexts
@@ -140,9 +140,12 @@
 vendor.xiaomi.hardware.mlipay.IMlipayService/default        u:object_r:hal_mlipay_service:s0
 vendor.xiaomi.hardware.soterservice.ISoter/default        u:object_r:hal_soterservice_service:s0
-vendor.xiaomi.hardware.seccam.IMiSecCam/default  u:object_r:hal_miface_service:s0
+vendor.xiaomi.hardware.aon.IAlwaysOn/miaonservicebymiface u:object_r:hal_miface_service:s0
+vendor.xiaomi.hardware.aek.IAEKService/default            u:object_r:hal_miface_service:s0
 vendor.xiaomi.hardware.mrm.IMrm/default            u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mrm.IMiCertificate/default  u:object_r:hal_mrm_service:s0
 vendor.xiaomi.hardware.mrm.IMrmRemoteAuth/default  u:object_r:hal_mrm_service:s0
+vendor.xiaomi.hardware.mikeybag.IMiKeyBagService/default       u:object_r:hal_mikeybag_service:s0
 vendor.xiaomi.hardware.micharge.IMiCharge/default   u:object_r:hal_micharge_service:s0
+vendor.xiaomi.hardware.batteryantiaging.IBatteryAntiAging/default   u:object_r:hal_batteryantiaging_service:s0
 vendor.xiaomi.hw.touchfeature.ITouchFeature/default u:object_r:hal_touchfeature_xiaomi_service:s0
 com.goodix.FingerprintService                                           u:object_r:goodix_fingerprint_service:s0
@@ -161,4 +164,5 @@
 vendor.xiaomi.hardware.mtkblackbox.IMtkblackboxImpl/default       u:object_r:hal_mtkblackboximpl_service:s0
 vendor.novatek.hardware.visdisplaysrv.IVisdisplaysrv/default         u:object_r:hal_visdisplaysrv_service:s0
+vendor.xiaomi.hardware.videoservice.IVideoService/default   u:object_r:hal_videoservice_service:s0
 android.hardware.security.keymint.IKeyMintDevice/strongbox      u:object_r:hal_keymint_service:s0
 android.hardware.security.sharedsecret.ISharedSecret/strongbox  u:object_r:hal_sharedsecret_service:s0
```

</details>

- **`dtbo_0`**: changed (86.3 KiB -> 86.4 KiB; +0 / -0 nodes, 2 property deltas; subsystems: battery)

<details>
<summary>DTS unified diff for dtbo_0</summary>

```diff
--- a/dtbo_0.dts
+++ b/dtbo_0.dts
@@ -1623,4 +1623,5 @@
 			ac-charger-current = <0x16e360>;
 			ac-charger-input-current = <0x1e8480>;
+			boot-battery-voltage = <0x362b30>;
 			charging-host-charger-current = <0x16e360>;
 			fast-charge-voltage = <0xc1c>;
@@ -1629,4 +1630,5 @@
 			pd-charger-current = <0x16e360>;
 			pre-charger-current = <0x3d090>;
+			shutdown-voltage = <0xd48>;
 			ta-ac-charger-current = <0x16e360>;
 			temp-t3-threshold = <0x2d>;
```

</details>
- **`vendor_boot_dtb_0`**: changed (390.8 KiB -> 390.8 KiB; +0 / -0 nodes, 2 property deltas; subsystems: debug)

<details>
<summary>DTS unified diff for vendor_boot_dtb_0</summary>

```diff
--- a/vendor_boot_dtb_0.dts
+++ b/vendor_boot_dtb_0.dts
@@ -6423,5 +6423,5 @@
 			dfd-disable-efuse = <0x19 0x1e>;
 			dfd-timeout = <0x2710>;
-			enabled = <0x00>;
+			enabled = <0x01>;
 			hw-version = <0x23>;
 			nr-big-core = <0x04>;
@@ -6448,5 +6448,5 @@
 			compatible = "mediatek,dfd_soc";
 			dfd-timeout = <0x1000>;
-			enabled = <0x00>;
+			enabled = <0x01>;
 			phandle = <0x263>;
 		};
```

</details>

## Fastboot Images & Dynamic `super` Layout

<details>
<summary>Fastboot image deltas (46 total: 45 modified, 1 added, 0 removed)</summary>

| File | Status | Old Size | New Size | Delta | New SHA-256 (prefix) | Banners / Notes |
|---|---|---:|---:|---:|---|---|
| `images/misc.img` | added | - | 4.0 KiB | +4.0 KiB | `ad7facb2586f` | - |
| `flash_all.bat` | changed | 6.5 KiB | 6.6 KiB | +107 B | `45f20e08e8b8` | - |
| `flash_all.sh` | changed | 6.9 KiB | 7.0 KiB | +109 B | `6a0dfb904ea1` | - |
| `flash_all_except_storage.bat` | changed | 6.3 KiB | 6.4 KiB | +107 B | `7777cbde1340` | - |
| `flash_all_except_storage.sh` | changed | 6.7 KiB | 6.8 KiB | +109 B | `c09512a75c3b` | - |
| `flash_all_lock.bat` | changed | 6.5 KiB | 6.6 KiB | +107 B | `dcfa3346a78e` | - |
| `flash_all_lock.sh` | changed | 6.8 KiB | 6.9 KiB | +109 B | `192bc6a64f5a` | - |
| `images/PGPT_UFS` | changed | 20.0 KiB | 20.0 KiB | 0 B | `8000707f8a19` | - |
| `images/apusys.img` | changed | 1.77 MiB | 1.77 MiB | 0 B | `3a07dab7dde7` | - |
| `images/audio_dsp.img` | changed | 7.39 MiB | 7.38 MiB | -3.0 KiB | `811443069add` | - |
| `images/boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `23d1711876cf` | - |
| `images/ccu.img` | changed | 99.9 KiB | 99.9 KiB | 0 B | `2fce6c846da5` | - |
| `images/connsys_bt.img` | changed | 736.4 KiB | 736.5 KiB | +144 B | `1db5acf46b19` | - |
| `images/connsys_gnss.img` | changed | 515.3 KiB | 515.3 KiB | 0 B | `2c6d7e9f9f32` | - |
| `images/connsys_wifi.img` | changed | 1.54 MiB | 1.54 MiB | 0 B | `34c4dbc3777e` | - |
| `images/countrycode.img` | changed | 1.00 MiB | 1.00 MiB | 0 B | `8da8857f41a5` | - |
| `images/crclist.txt` | changed | 581 B | 579 B | -2 B | `daae91356ed2` | - |
| `images/download_agent/flash.xml` | changed | 396 B | 396 B | 0 B | `83cec919dd35` | - |
| `images/dpm.img` | changed | 629.6 KiB | 629.6 KiB | 0 B | `204cc29ba6e2` | - |
| `images/dtbo.img` | changed | 90.1 KiB | 8.00 MiB | +7.91 MiB | `d1f78d40c7af` | - |
| `images/efuse.img` | changed | 4.7 KiB | 4.7 KiB | 0 B | `26957c3d37af` | - |
| `images/gpueb.img` | changed | 611.5 KiB | 611.5 KiB | +16 B | `5a7420e38208` | - |
| `images/gz.img` | changed | 3.70 MiB | 3.70 MiB | 0 B | `d8b605c8f395` | - |
| `images/init_boot.img` | changed | 8.00 MiB | 8.00 MiB | 0 B | `888afc962fd6` | - |
| `images/lk.img` | changed | 3.49 MiB | 3.49 MiB | +80 B | `1c53f0c518f1` | `b2c0c7d76_202411151154` -> `b2e4d4181_202411261626` |
| `images/logo.bin` | changed | 3.31 MiB | 3.31 MiB | 0 B | `02b69a45517e` | - |
| `images/mcf_ota.img` | changed | 32.00 MiB | 32.00 MiB | 0 B | `bab4475c5d5d` | - |
| `images/mcupm.img` | changed | 724.5 KiB | 724.6 KiB | +16 B | `c17812902e89` | - |
| `images/modem.img` | changed | 87.27 MiB | 87.23 MiB | -43.4 KiB | `4f5a627f1551` | `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V2.P27_2024` -> `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P60`, `MOLY.NR17.R1.MP3.TC8.PR3.SP.V1.P60_2024` |
| `images/mvpu_algo.img` | changed | 58.1 KiB | 58.1 KiB | 0 B | `425a5f1ecda2` | - |
| `images/pi_img.img` | changed | 77.6 KiB | 77.6 KiB | 0 B | `e34992e89269` | - |
| `images/preloader_degas.bin` | changed | 733.3 KiB | 732.0 KiB | -1.3 KiB | `230bcc1994de` | `20241115-115446` -> `20241126-162643` |
| `images/scatter_checksum.xml` | changed | 2.5 KiB | 2.5 KiB | -1 B | `18cd5e7bc3c5` | - |
| `images/scp.img` | changed | 3.14 MiB | 3.14 MiB | +4.0 KiB | `209b03eab19c` | - |
| `images/sparsecrclist.txt` | changed | 767 B | 809 B | +42 B | `3356af2c5401` | - |
| `images/spmfw.img` | changed | 20.8 KiB | 21.0 KiB | +176 B | `0bfed4e411ca` | - |
| `images/sspm.img` | changed | 742.8 KiB | 742.8 KiB | 0 B | `b15849562e81` | - |
| `images/super.img` | changed | 7.32 GiB | 7.74 GiB | +429.90 MiB | `311982f752e0` | - |
| `images/tee.img` | changed | 4.13 MiB | 4.13 MiB | 0 B | `2ea79a814a71` | - |
| `images/userdata.img` | changed | 926.50 MiB | 926.54 MiB | +40.0 KiB | `0258a75f0a7c` | - |
| `images/vbmeta.img` | changed | 8.0 KiB | 8.0 KiB | 0 B | `00dc73026d53` | - |
| `images/vbmeta_system.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `edeb6138089a` | - |
| `images/vbmeta_vendor.img` | changed | 4.0 KiB | 4.0 KiB | 0 B | `57b2feb8ce3b` | - |
| `images/vcp.img` | changed | 1.83 MiB | 1.84 MiB | +8.3 KiB | `8fb576d6df9d` | - |
| `images/vendor_boot.img` | changed | 64.00 MiB | 64.00 MiB | 0 B | `fb03daf8bfc6` | - |
| `misc.txt` | changed | 157 B | 154 B | -3 B | `a07ef0eee771` | - |

</details>

<details>
<summary>Flashing script & scatter changes (5 script(s), 0 scatter entry(s))</summary>

**`crclist.txt`**

```diff
--- a/crclist.txt
+++ b/crclist.txt
@@ -1,29 +1,29 @@
 CRC-LIST
-vendor_boot_a 0x38ac425f
-init_boot_a 0xbf167f58
-mcupm_a 0xf1c822cb
-mcf_ota_a 0x6e04aa30
-gz_a 0xe2e627d0
-spmfw_a 0xf1c22568
-mvpu_algo_a 0x86dce497
-pi_img_a 0xb4ee8f79
-connsys_bt_a 0x99475fe7
-connsys_gnss_a 0xc1ad0575
-vbmeta_vendor_a 0x3ab20fbc
-connsys_wifi_a 0x8d55436c
-preloader2 0x2254a468
-dtbo_a 0xc4f3cd98
-gpueb_a 0x1e8e4eac
-vbmeta_a 0x94084d55
-scp_a 0xc0b62901
-boot_a 0x776807fc
-preloader1 0x2254a468
-lk_a 0x11fb20cc
-ccu_a 0x56b55eb4
-vcp_a 0x7c603686
-apusys_a 0xd6cda190
-dpm_a 0xd9a18386
-sspm_a 0x32664021
-tee_a 0xab1c4d30
-vbmeta_system_a 0xd727cb27
-logo_a 0xf26b2ce1
+vendor_boot_a 0x53c657d2
+init_boot_a 0x98963857
+mcupm_a 0x13a6175c
+mcf_ota_a 0xf026b562
+gz_a 0x215d62ee
+spmfw_a 0xbe149e61
+mvpu_algo_a 0x366650bc
+pi_img_a 0x6426b649
+connsys_bt_a 0x232d5a91
+connsys_gnss_a 0x1250e040
+vbmeta_vendor_a 0x8477041d
+connsys_wifi_a 0xbfe2f99d
+preloader2 0x421e2078
+dtbo_a 0x5cd35488
+gpueb_a 0x712abafb
+vbmeta_a 0x9dd6d373
+scp_a 0xa345f677
+boot_a 0x71752495
+preloader1 0x421e2078
+lk_a 0x45986065
+ccu_a 0xfaeaa08e
+vcp_a 0x730be80
+apusys_a 0xf271881c
+dpm_a 0x52f9e01b
+sspm_a 0xd2873207
+tee_a 0x71b8e3fe
+vbmeta_system_a 0xb22d45b
+logo_a 0x9a371686
```

**`flash_all.sh`**

```diff
--- a/flash_all.sh
+++ b/flash_all.sh
@@ -98,4 +98,5 @@
 fastboot $* flash rescue           ${SCRIPT_PATH}/images/rescue.img         || handle_error flash rescue error
 fastboot $* flash userdata         ${SCRIPT_PATH}/images/userdata.img       || handle_error flash userdata error
+fastboot $* flash misc             ${SCRIPT_PATH}/images/misc.img           || handle_error flash misc error
 fastboot $* flash boot_ab          ${SCRIPT_PATH}/images/boot.img           || handle_error flash boot_ab error
 fastboot $* flash init_boot_ab     ${SCRIPT_PATH}/images/init_boot.img      || handle_error flash init_boot_ab error
```

**`flash_all_except_storage.sh`**

```diff
--- a/flash_all_except_storage.sh
+++ b/flash_all_except_storage.sh
@@ -96,4 +96,5 @@
 fastboot $* flash super            ${SCRIPT_PATH}/images/super.img          || handle_error flash super error
 fastboot $* flash rescue           ${SCRIPT_PATH}/images/rescue.img         || handle_error flash rescue error
+fastboot $* flash misc             ${SCRIPT_PATH}/images/misc.img           || handle_error flash misc error
 fastboot $* flash boot_ab          ${SCRIPT_PATH}/images/boot.img           || handle_error flash boot_ab error
 fastboot $* flash init_boot_ab     ${SCRIPT_PATH}/images/init_boot.img      || handle_error flash init_boot_ab error
```

**`flash_all_lock.sh`**

```diff
--- a/flash_all_lock.sh
+++ b/flash_all_lock.sh
@@ -98,4 +98,5 @@
 fastboot $* flash rescue           ${SCRIPT_PATH}/images/rescue.img         || handle_error flash rescue error
 fastboot $* flash userdata         ${SCRIPT_PATH}/images/userdata.img       || handle_error flash userdata error
+fastboot $* flash misc             ${SCRIPT_PATH}/images/misc.img           || handle_error flash misc error
 fastboot $* flash boot_ab          ${SCRIPT_PATH}/images/boot.img           || handle_error flash boot_ab error
 fastboot $* flash init_boot_ab     ${SCRIPT_PATH}/images/init_boot.img      || handle_error flash init_boot_ab error
```

**`sparsecrclist.txt`**

```diff
--- a/sparsecrclist.txt
+++ b/sparsecrclist.txt
@@ -1,3 +1,3 @@
 SPARSECRC-LIST
-super 59 0x89686cf5 0x96d36285 0x29a1df2e 0x499abe55 0xb29fb470 0x26633f5b 0xb515d112 0xdd927a40 0xe25df376 0x33aae546 0x5b856e6e 0x598147d2 0x17221249 0x39da73d4 0x95152c0 0xa14828cc 0x3f7baff9 0x4ad75460 0xee067364 0x54334b3b 0x327f8f74 0xd2c3864c 0x69a853c3 0x58e1391f 0xc731fc96 0xddf391bc 0xc2567418 0x20a10190 0x86d4376a 0x3d0c2c93 0x7528df58 0xabece5e1 0x426edf51 0x627368c5 0xf5df4604 0xa64b6533 0xbc08ee2a 0x13df1c21 0x879841 0x1232d2d5 0x49397df2 0x6960ce7 0x70535093 0x339152ae 0x6d19d635 0x9d2ebc50 0x47672e47 0x4465e3b5 0xe86637c 0xff80112b 0xac752524 0x18f7018d 0xa6922a9b 0xcebb5c27 0x95a0e519 0x8e807d5d 0x5a95431f 0xffce96b4 0x69229582
-userdata 8 0x2f3eda72 0xb45cbc27 0x6f51abeb 0xfd95f266 0x3e09cd6d 0xf10a45c3 0x6c164718 0x16bdb21c
+super 63 0x828746d2 0xbebe898e 0xe15951a0 0x7e00ae1 0xeb1ca10b 0xccafee9e 0x6d83454b 0x215ddf73 0x12129948 0x18e8bc12 0x7cbfe87f 0x2af86bd9 0x64a85e4b 0xd554e6b0 0x97b55d34 0x33f90e3e 0x5ccab008 0x96089722 0x1206736 0xee78370c 0x244f362c 0x369ae2b6 0xfe7947c1 0xb8132179 0x1814a5a3 0x4537d85f 0xc70002eb 0x5e442038 0x604a7425 0xceed4622 0x464ef561 0xd46178bc 0x795f6f67 0x4bf49507 0xa5e9736 0xc2349a9c 0xffebddaa 0x20bb0e96 0xf007ffea 0x55f8bceb 0xfd439ad4 0xf3e4144 0x44684831 0xdb3c1a6a 0x5c935726 0xf93a021f 0x202d36b8 0x23b4a1f2 0xb7a6f75f 0x812f102a 0xcb4f1e5f 0xf57ade3 0x5ee0ebfb 0x6cddfaa4 0x2d3b4ab2 0x6ed78de2 0xdd838fc2 0x7bbfb86d 0xf8b7e92f 0xd85d4e74 0xf4bd982e 0xddacfed8 0xd719298
+userdata 8 0x10d0ca5 0x9e9d41ac 0xeefba8c1 0xefd8ba0f 0xc786b9c9 0xdfb0cc6e 0xedc06ca0 0xda1d7c4d
```


</details>

| Dynamic Partition | Group | Status | Old Size | New Size | Delta | Files (Old -> New) |
|---|---|---|---:|---:|---:|---:|
| `mi_ext` | `main_a` | resized | 687.62 MiB | 794.98 MiB | +107.36 MiB | 143 -> 267 |
| `odm` | `main_a` | resized | 890.48 MiB | 890.92 MiB | +448.0 KiB | 1053 -> 1063 |
| `odm_dlkm` | `main_a` | unchanged | 340.0 KiB | 340.0 KiB | 0 B | 5 -> 5 |
| `product` | `main_a` | resized | 3.02 GiB | 3.04 GiB | +22.37 MiB | 1796 -> 1687 |
| `system` | `main_a` | resized | 664.64 MiB | 784.42 MiB | +119.78 MiB | 3058 -> 4010 |
| `system_dlkm` | `main_a` | unchanged | 7.10 MiB | 7.10 MiB | 0 B | 71 -> 71 |
| `system_ext` | `main_a` | resized | 526.92 MiB | 706.88 MiB | +179.96 MiB | 1670 -> 2388 |
| `vendor` | `main_a` | resized | 1.59 GiB | 1.59 GiB | +896.0 KiB | 6024 -> 6039 |
| `vendor_dlkm` | `main_a` | resized | 16.99 MiB | 17.13 MiB | +144.0 KiB | 249 -> 250 |

## System Properties (`*.prop`)

| Partition | Key | Change | From | To |
|---|---|---|---|---|
| `mi_ext` | `ro.appsflyer.preinstall.path` | added | - | `/data/miui/pai/pre_install.appsflyer` |
| `mi_ext` | `ro.mi.os.version.code` | changed | `1` | `2` |
| `mi_ext` | `ro.mi.os.version.incremental` | changed | `OS1.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `mi_ext` | `ro.mi.os.version.name` | changed | `OS1.0` | `OS2.0` |
| `mi_ext` | `ro.miui.pai.preinstall.path` | added | - | `/data/miui/pai/` |
| `mi_ext` | `ro.vendor.imeisv` | changed | `06` | `07` |
| `odm` | `debug.video.dynamic.c2hal.log` | added | - | `false` |
| `odm` | `persist.vendor.HWCRemapBrightness.MaxRemapSilkybrightness` | added | - | `15603` |
| `odm` | `persist.vendor.HWCRemapBrightness.MaxTolerancefac` | added | - | `1.09` |
| `odm` | `persist.vendor.HWCRemapBrightness.MinTolerancefac` | added | - | `1` |
| `odm` | `persist.vendor.HWCRemapBrightness.ToleranceEnable` | added | - | `1` |
| `odm` | `persist.vendor.HWCRemapBrightness.ToleranceNit` | added | - | `500` |
| `odm` | `persist.vendor.sensor.onetrack` | removed | `true` | - |
| `odm` | `ro.surface_flinger.game_default_frame_rate_override` | added | - | `60` |
| `odm` | `vendor.audio.useXiaomiSpatializer` | changed | `true` | `false` |
| `product` | `persist.miui.extm.memory_conf_file` | removed | `/system_ext/etc/perfinit_bdsize_zram_4_0.conf` | - |
| `product` | `persist.sys.activity_helper.enable` | added | - | `true` |
| `product` | `persist.sys.app_dexfile_preload.enable` | added | - | `true` |
| `product` | `persist.sys.art_startup_class_preload.enable` | added | - | `true` |
| `product` | `persist.sys.bitmap_scale_opt_enable` | added | - | `true` |
| `product` | `persist.sys.cross_process_jump_response_opt` | added | - | `true` |
| `product` | `persist.sys.dexpreload.big_prime_cores` | added | - | `7` |
| `product` | `persist.sys.dexpreload.cpu_cores` | added | - | `0-7` |
| `product` | `persist.sys.dexpreload.other_cores` | added | - | `0-6` |
| `product` | `persist.sys.dynamic_usap_enabled` | added | - | `true` |
| `product` | `persist.sys.element_transition_supported` | added | - | `true` |
| `product` | `persist.sys.hyper_transition` | added | - | `true` |
| `product` | `persist.sys.install_resolve_eagerly.enable` | added | - | `false` |
| `product` | `persist.sys.notification_launch` | added | - | `true` |
| `product` | `persist.sys.precache.appstrs3` | changed | `com.android.provision,com.miui.home,com.android.systemui,com.miui.weather2` | `com.android.provision,com.miui.home,com.android.systemui` |
| `product` | `persist.sys.prestart.feedback.enable` | added | - | `true` |
| `product` | `persist.sys.prestart.proc` | added | - | `true` |
| `product` | `persist.sys.raise_region_sampling_prio` | added | - | `true` |
| `product` | `persist.sys.sf_charge_anim_supported` | added | - | `true` |
| `product` | `persist.sys.smart_gc.enable` | added | - | `true` |
| `product` | `persist.sys.smart_gc.packages` | added | - | `com.miui.home,com.android.systemui` |
| `product` | `persist.sys.usap_pool_enabled` | added | - | `true` |
| `product` | `persist.wm.extensions.enabled` | added | - | `true` |
| `product` | `ro.appsflyer.preinstall.path` | removed | `/data/miui/pai/pre_install.appsflyer` | - |
| `product` | `ro.com.google.gmsversion` | changed | `14_202408` | `15_202409` |
| `product` | `ro.config.miui_activity_embedding_enable` | added | - | `true` |
| `product` | `ro.config.miui_orientation_projection_enable` | added | - | `true` |
| `product` | `ro.facebook.partnerid` | removed | `Null` | - |
| `product` | `ro.miui.pai.preinstall.path` | removed | `/data/miui/pai/` | - |
| `product` | `ro.ms.ltw.enable` | removed | `true` | - |
| `product` | `ro.product.ab_ota_partitions` | changed | `product` | `boot,product,system,system_ext,vendor` |
| `product` | `ro.product.build.16k_page.enabled` | added | - | `false` |
| `product` | `ro.product.build.no_bionic_page_size_macro` | added | - | `true` |
| `product` | `ro.product.build.version.release` | changed | `14` | `15` |
| `product` | `ro.product.build.version.release_or_codename` | changed | `14` | `15` |
| `product` | `ro.product.build.version.sdk` | changed | `34` | `35` |
| `product` | `ro.product.cpu.pagesize.max` | changed | `4096` | `16384` |
| `product` | `ro.product.product.cert` | added | - | `""` |
| `product` | `ro.product.product.marketname` | added | - | `""` |
| `product` | `ro.product.product.name` | changed | `miproduct_degas_eea` | `degas` |
| `product` | `ro.product.vndk.version` | removed | `34` | - |
| `system` | `bluetooth.profile.sap.server.enabled` | changed | `false` | `true` |
| `system` | `dalvik.vm.enable_pr_dexopt` | added | - | `true` |
| `system` | `debug.sf.auto_latch_unsignaled` | removed | `false` | - |
| `system` | `debug.sf.latch_unsignaled` | removed | `true` | - |
| `system` | `debug.sf.treat_170m_as_sRGB` | added | - | `1` |
| `system` | `persist.miui.disable_quick_snap` | removed | `true` | - |
| `system` | `pm.dexopt.boot-after-ota.concurrency` | added | - | `4` |
| `system` | `pm.dexopt.install-bulk-secondary-downgraded` | changed | `extract` | `verify` |
| `system` | `pm.dexopt.post-boot` | changed | `extract` | `verify` |
| `system` | `ro.audio.flinger_standbytime_ms` | added | - | `1000` |
| `system` | `ro.audio.ihaladaptervendorextension_enabled` | added | - | `true` |
| `system` | `ro.build.version.known_codenames` | changed | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake` | `Base,Base11,Cupcake,Donut,Eclair,Eclair01,EclairMr1,Froyo,Gingerbread,GingerbreadMr1,Honeycomb,HoneycombMr1,HoneycombMr2,IceCreamSandwich,IceCreamSandwichMr1,JellyBean,JellyBeanMr1,JellyBeanMr2,Kitkat,KitkatWatch,Lollipop,LollipopMr1,M,N,NMr1,O,OMr1,P,Q,R,S,Sv2,Tiramisu,UpsideDownCake,VanillaIceCream` |
| `system` | `ro.build.version.release` | changed | `14` | `15` |
| `system` | `ro.build.version.release_or_codename` | changed | `14` | `15` |
| `system` | `ro.build.version.release_or_preview_display` | changed | `14` | `15` |
| `system` | `ro.build.version.sdk` | changed | `34` | `35` |
| `system` | `ro.build.version.trunk` | added | - | `15` |
| `system` | `ro.logd.auditd.events` | added | - | `false` |
| `system` | `ro.logd.auditd.main` | added | - | `false` |
| `system` | `ro.mediatek.version.branch` | changed | `alps-mp-u0.mssi1.tc8sp3` | `alps-mp-v0.mssi1.tc8sp2` |
| `system` | `ro.mediatek.version.release` | changed | `alps-mp-u0.mp1.tc8sp3-V1` | `alps-mp-v0.mp1.tc8sp2-V1` |
| `system` | `ro.product.locale` | changed | `en-GB` | `en-US` |
| `system` | `ro.property_service.async_persist_writes` | added | - | `true` |
| `system` | `ro.surface_flinger.game_default_frame_rate_override` | added | - | `60` |
| `system` | `ro.system.build.version.release` | changed | `14` | `15` |
| `system` | `ro.system.build.version.release_or_codename` | changed | `14` | `15` |
| `system` | `ro.system.build.version.sdk` | changed | `34` | `35` |
| `system` | `ro.system.product.cpu.abilist` | changed | `arm64-v8a` | `arm64-v8a,armeabi-v7a,armeabi` |
| `system` | `ro.system.product.cpu.abilist32` | changed | `""` | `armeabi-v7a,armeabi` |
| `system` | `sys.dfcservice.compress.prog` | added | - | `0` |
| `system_ext` | `persist.miui.extm.version` | changed | `3.0` | `4.0` |
| `system_ext` | `persist.sys.debug.fdtrack_abort_threshold` | removed | `4096` | - |
| `system_ext` | `persist.sys.debug.fdtrack_enable_threshold` | removed | `2048` | - |
| `system_ext` | `persist.sys.miui_scout_enable` | removed | `true` | - |
| `system_ext` | `persist.sys.stability.enable_dmabuf_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_fd_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_process_exit_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_rss_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_sentinel_resource_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.enable_thread_monitor` | added | - | `true` |
| `system_ext` | `persist.sys.stability.maintain_factory_reboot_days` | added | - | `60` |
| `system_ext` | `persist.sys.stability.reboot_days` | added | - | `7` |
| `system_ext` | `persist.wm.extensions.activity_embedding_guard_with_android_15` | added | - | `false` |
| `system_ext` | `persist.wm.extensions.enabled` | added | - | `true` |
| `system_ext` | `ro.control_privapp_permissions` | added | - | `disable` |
| `system_ext` | `ro.cp_system_other_odex` | added | - | `0` |
| `system_ext` | `ro.mi.development` | added | - | `""` |
| `system_ext` | `ro.miui.ui.font.mi_font_path` | added | - | `/system/fonts/MiSansVF.ttf` |
| `system_ext` | `ro.nnapi.extensions.deny_on_product` | added | - | `true` |
| `system_ext` | `ro.product.system_ext.brand` | changed | `Android` | `Xiaomi` |
| `system_ext` | `ro.product.system_ext.cert` | added | - | `""` |
| `system_ext` | `ro.product.system_ext.marketname` | added | - | `""` |
| `system_ext` | `ro.product.system_ext.model` | changed | `AOSP on ARM64` | `missi` |
| `system_ext` | `ro.product.system_ext.name` | changed | `missi_phone_eea_only64` | `missi` |
| `system_ext` | `ro.system_ext.build.version.release` | changed | `14` | `15` |
| `system_ext` | `ro.system_ext.build.version.release_or_codename` | changed | `14` | `15` |
| `system_ext` | `ro.system_ext.build.version.sdk` | changed | `34` | `35` |
| `vendor` | `persist.vendor.audio.cinema.thermal_control` | added | - | `true` |
| `vendor` | `persist.vendor.batteryantiaging` | added | - | `1` |
| `vendor` | `persist.vendor.mtk.dch.enable` | added | - | `0` |
| `vendor` | `persist.vendor.mtk.dch.enable.2` | added | - | `0` |
| `vendor` | `persist.vendor.mtk_dc_call_capability` | added | - | `0` |
| `vendor` | `ro.hardware.wlan.mimo` | added | - | `1` |
| `vendor` | `ro.lmk.psi_complete_stall_ms` | changed | `100` | `700` |
| `vendor` | `ro.lmk.psi_partial_stall_ms` | removed | `70` | - |
| `vendor` | `ro.lmk.swap_free_low_percentage` | changed | `30` | `10` |
| `vendor` | `ro.lmk.thrashing_limit` | changed | `30` | `100` |
| `vendor` | `ro.lmk.thrashing_limit_decay` | changed | `2` | `10` |
| `vendor` | `ro.odm.mm.vibrator.si_sys_f0_path` | added | - | `sys/bus/i2c/drivers/sih_haptic_688X/0-006b/f0_value` |
| `vendor` | `ro.odm.mm.vibrator.sys_f0_path` | added | - | `sys/bus/i2c/drivers/awinic_haptic/0-005a/f0_value` |
| `vendor` | `ro.vendor.build.security_patch` | changed | `2024-10-01` | `2024-11-01` |
| `vendor` | `ro.vendor.miface.started` | added | - | `true` |
| `vendor` | `ro.vendor.touchfeature.type` | changed | `247` | `255` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.product.odm.marketname` | changed | `Xiaomi 14T` | `degas` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.product.system_dlkm.brand` | removed | `Android` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.product.system_dlkm.device` | removed | `missi` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.product.system_dlkm.manufacturer` | removed | `Xiaomi` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.product.system_dlkm.model` | removed | `AOSP on ARM64` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.product.system_dlkm.name` | removed | `missi_phone_eea_only64` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.tags` | removed | `release-keys` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.type` | removed | `user` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.release` | removed | `14` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.release_or_codename` | removed | `14` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.sdk` | removed | `34` | - |
| `system_ext` (`etc/mtklog-config.prop`) | `com.mediatek.log.mobile.maxsize` | changed | `8000` | `1000` |

- Regional `cust`/`opcust` `*.prop` profiles folded: `mi_ext` (19 added, 36 keys), `product` (19 removed, 36 keys)

<details>
<summary>Build-metadata property updates (50 keys)</summary>

| Partition | Key | From | To |
|---|---|---|---|
| `odm` | `ro.odm.build.date` | `Fri Nov 15 11:50:07 UTC 2024` | `Tue Nov 26 16:21:50 UTC 2024` |
| `odm` | `ro.odm.build.date.utc` | `1731671407` | `1732638110` |
| `odm` | `ro.odm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `odm` | `ro.odm.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `odm_dlkm` | `ro.odm_dlkm.build.date` | `Fri Nov 15 11:50:07 UTC 2024` | `Tue Nov 26 16:21:50 UTC 2024` |
| `odm_dlkm` | `ro.odm_dlkm.build.date.utc` | `1731671407` | `1732638110` |
| `odm_dlkm` | `ro.odm_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `odm_dlkm` | `ro.odm_dlkm.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `product` | `ro.product.build.date` | `Fri Nov 15 11:52:05 UTC 2024` | `Wed Nov 27 00:26:09 CST 2024` |
| `product` | `ro.product.build.date.utc` | `1731671525` | `1732638369` |
| `product` | `ro.product.build.fingerprint` | `Xiaomi/degas_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/degas/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `product` | `ro.product.build.id` | `UP1A.231005.007` | `AP3A.240905.015.A2` |
| `product` | `ro.product.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `system` | `ro.build.date` | `Fri Nov 15 11:52:02 UTC 2024` | `Wed Nov 27 00:25:56 CST 2024` |
| `system` | `ro.build.date.utc` | `1731671522` | `1732638356` |
| `system` | `ro.build.description` | `missi_phone_eea_only64-user 14 UP1A.231005.007 V816.0.12.0.UNEEUXM release-keys` | `missi-user 15 AP3A.240905.015.A2 OS2.0.2.0.VNEEUXM release-keys` |
| `system` | `ro.build.display.id` | `UP1A.231005.007` | `AP3A.240905.015.A2` |
| `system` | `ro.build.flavor` | `missi_phone_eea_only64-user` | `missi-user` |
| `system` | `ro.build.host` | `pangu-build-component-system-376605-fdvbv-hrc7c-zm24h` | `pangu-build-component-system-344741-hx35v-lcjd3-c8zhh` |
| `system` | `ro.build.id` | `UP1A.231005.007` | `AP3A.240905.015.A2` |
| `system` | `ro.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `system` | `ro.system.build.date` | `Fri Nov 15 11:52:02 UTC 2024` | `Wed Nov 27 00:25:56 CST 2024` |
| `system` | `ro.system.build.date.utc` | `1731671522` | `1732638356` |
| `system` | `ro.system.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `system` | `ro.system.build.id` | `UP1A.231005.007` | `AP3A.240905.015.A2` |
| `system` | `ro.system.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `system_dlkm` | `ro.system_dlkm.build.date` | `Fri Nov 15 11:50:07 UTC 2024` | `Tue Nov 26 16:21:50 UTC 2024` |
| `system_dlkm` | `ro.system_dlkm.build.date.utc` | `1731671407` | `1732638110` |
| `system_dlkm` | `ro.system_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `system_dlkm` | `ro.system_dlkm.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `system_ext` | `ro.system_ext.build.date` | `Fri Nov 15 11:52:02 UTC 2024` | `Wed Nov 27 00:25:56 CST 2024` |
| `system_ext` | `ro.system_ext.build.date.utc` | `1731671522` | `1732638356` |
| `system_ext` | `ro.system_ext.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/missi/missi:15/AP3A.240905.015.A2/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `system_ext` | `ro.system_ext.build.id` | `UP1A.231005.007` | `AP3A.240905.015.A2` |
| `system_ext` | `ro.system_ext.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `vendor` | `ro.vendor.build.date` | `Fri Nov 15 11:50:07 UTC 2024` | `Tue Nov 26 16:21:50 UTC 2024` |
| `vendor` | `ro.vendor.build.date.utc` | `1731671407` | `1732638110` |
| `vendor` | `ro.vendor.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `vendor` | `ro.vendor.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date` | `Fri Nov 15 11:50:07 UTC 2024` | `Tue Nov 26 16:21:50 UTC 2024` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.date.utc` | `1731671407` | `1732638110` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.fingerprint` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/degas_eea/degas:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `vendor_dlkm` | `ro.vendor_dlkm.build.version.incremental` | `V816.0.12.0.UNEEUXM` | `OS2.0.2.0.VNEEUXM` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.odm.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `odm` (`etc/degas_jp_kd_build.prop`) | `ro.vendor.build.fingerprint` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | `Xiaomi/XIG07_jp_kdi/XIG07:14/UP1A.231005.007/OS2.0.2.0.VNEEUXM:user/release-keys` |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date` | `Fri Nov 15 11:52:02 UTC 2024` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.date.utc` | `1731671522` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.fingerprint` | `Android/missi_phone_eea/missi:14/UP1A.231005.007/V816.0.12.0.UNEEUXM:user/release-keys` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.id` | `UP1A.231005.007` | - |
| `system` (`system/system_dlkm/etc/build.prop`) | `ro.system_dlkm.build.version.incremental` | `V816.0.12.0.UNEEUXM` | - |

</details>

## VINTF HALs, Features, Init & SELinux

- HAL added: `odm/etc/vintf/manifest/manifest_vendor.xiaomi.hardware.mikeybag.xml:vendor.xiaomi.hardware.mikeybag` (format=aidl;transport=;versions=;fqnames=)
- HAL added: `odm/etc/vintf/manifest_rothko.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/SIM2,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.dch` (format=aidl;transport=;versions=;fqnames=IMtkRadioExDc/slot1,IMtkRadioExDc/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.ims` (format=aidl;transport=;versions=;fqnames=IMtkRadioExIms/slot1,IMtkRadioExIms/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.messaging` (format=aidl;transport=;versions=;fqnames=IMtkRadioExMessaging/slot1,IMtkRadioExMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.modem` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExModem/slot1,IMtkRadioExModem/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.network` (format=aidl;transport=;versions=;fqnames=IMtkRadioExNetwork/slot1,IMtkRadioExNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.rcs` (format=aidl;transport=;versions=;fqnames=IMtkRadioExRcs/slot1,IMtkRadioExRcs/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.sim` (format=aidl;transport=;versions=;fqnames=IMtkRadioExSim/slot1,IMtkRadioExSim/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_jpsb.xml:vendor.mediatek.hardware.mtkradioex.voice` (format=aidl;transport=;versions=;fqnames=IMtkRadioExVoice/slot1,IMtkRadioExVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.data` (format=aidl;transport=;versions=2;fqnames=IRadioData/slot1,IRadioData/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.ims` (format=aidl;transport=;versions=;fqnames=IRadioIms/slot1,IRadioIms/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.messaging` (format=aidl;transport=;versions=2;fqnames=IRadioMessaging/slot1,IRadioMessaging/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.modem` (format=aidl;transport=;versions=2;fqnames=IRadioModem/imsSlot1,IRadioModem/imsSlot2,IRadioModem/se1,IRadioModem/se2,IRadioModem/slot1,IRadioModem/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.network` (format=aidl;transport=;versions=2;fqnames=IRadioNetwork/imsSlot1,IRadioNetwork/imsSlot2,IRadioNetwork/slot1,IRadioNetwork/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.sap` (format=aidl;transport=;versions=;fqnames=ISap/slot1,ISap/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.sim` (format=aidl;transport=;versions=2;fqnames=IRadioSim/imsSlot1,IRadioSim/imsSlot2,IRadioSim/se1,IRadioSim/se2,IRadioSim/slot1,IRadioSim/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.radio.voice` (format=aidl;transport=;versions=2;fqnames=IRadioVoice/imsSlot1,IRadioVoice/imsSlot2,IRadioVoice/slot1,IRadioVoice/slot2)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:android.hardware.secure_element` (format=aidl;transport=;versions=;fqnames=ISecureElement/SIM1,ISecureElement/eSE1)
- HAL added: `odm/etc/vintf/manifest_rothko_lmcr.xml:vendor.mediatek.hardware.mtkradioex.data` (format=aidl;transport=;versions=2;fqnames=IMtkRadioExData/slot1,IMtkRadioExData/slot2)
- ... and 110 more added HALs in diff JSON
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.atrace`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.audio`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.audio.effect`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.authsecret`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.automotive.audiocontrol`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.automotive.evs`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.automotive.vehicle`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.biometrics.face`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.biometrics.fingerprint`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.bluetooth`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.bluetooth.audio`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.boot`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.broadcastradio`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.camera.provider`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.cas`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.configstore`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.confirmationui`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.contexthub`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.drm`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.dumpstate`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.gatekeeper`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.gnss`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.graphics.allocator`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.graphics.composer`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.graphics.mapper`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.health`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.health.storage`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.input.classifier`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.ir`
- HAL removed: `system/system/etc/vintf/compatibility_matrix.4.xml:android.hardware.keymaster`
- ... and 53 more removed HALs in diff JSON
- HAL changed: `system/system/etc/vintf/compatibility_matrix.5.xml:android.hardware.media.c2` (`format=hidl;transport=;versions=1.0-1;fqnames=` -> `format=hidl;transport=;versions=1.0;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.6.xml:android.hardware.media.c2` (`format=hidl;transport=;versions=1.0-2;fqnames=` -> `format=hidl;transport=;versions=1.0;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.7.xml:android.hardware.automotive.audiocontrol` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.7.xml:android.hardware.light` (`format=aidl;transport=;versions=2;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.7.xml:android.hardware.media.c2` (`format=hidl;transport=;versions=1.0-2;fqnames=` -> `format=hidl;transport=;versions=1.0;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.8.xml:android.hardware.biometrics.face` (`format=aidl;transport=;versions=3;fqnames=` -> `format=aidl;transport=;versions=3-4;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.8.xml:android.hardware.media.c2` (`format=hidl;transport=;versions=1.0-2;fqnames=` -> `format=hidl;transport=;versions=1.0;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.config` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.data` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.ims` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.messaging` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.modem` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.network` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.sim` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.radio.voice` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:android.hardware.soundtrigger3` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.apuware.apusys` (`format=aidl;transport=;versions=1,2,3;fqnames=` -> `format=aidl;transport=;versions=1,2,3,4,5;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.apuware.xrp` (`format=hidl;transport=;versions=1.0,2.0;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.camera.aovservice` (`format=aidl;transport=;versions=1-3;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.camera.postproc` (`format=hidl;transport=;versions=1.0;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.engineermode` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.gnss` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.gpuserv` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1,2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.hdcpwifidisplay` (`format=hidl;transport=;versions=1.0;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mbrain` (`format=aidl;transport=;versions=1,2;fqnames=` -> `format=aidl;transport=;versions=1,2,3,5,6;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mms` (`format=hidl;transport=;versions=1.6-7;fqnames=` -> `format=aidl;transport=;versions=;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkpower` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkpower_applist` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkradioex.data` (`format=aidl;transport=;versions=1-2;fqnames=` -> `format=aidl;transport=;versions=1-3;fqnames=`)
- HAL changed: `system/system/etc/vintf/compatibility_matrix.device.xml:vendor.mediatek.hardware.mtkradioex.dch` (`format=aidl;transport=;versions=;fqnames=` -> `format=aidl;transport=;versions=1-2;fqnames=`)
- ... and 22 more changed HALs in diff JSON
- System features: +0 / -1 (-`android.software.contextualsearch`)
- Init `.rc` & `fstab`: +20 / -7 / ~42 files
- SELinux policy: types +90/-2, attributes +1729/-332, allow rules 23338 -> 23938 (+600), contexts +300/-62

<details>
<summary>Init `.rc` & `fstab` details (+20 / -7 / ~42)</summary>

- Added: `odm/etc/init/vendor.xiaomi.hardware.mikeybag-miteeservice.rc`
- Added: `system/system/etc/init/UprobeStats.rc`
- Added: `system/system/etc/init/aconfigd.rc`
- Added: `system/system/etc/init/drmserver_dynamic.rc`
- Added: `system/system/etc/init/hw/drmserver.zygote64.rc`
- Added: `system/system/etc/init/hw/drmserver.zygote64_32.rc`
- Added: `system/system/etc/init/kcmdlinectrl.rc`
- Added: `system/system/etc/init/misctrl.rc`
- Added: `system/system/etc/init/netbpfload.rc`
- Added: `system/system/etc/init/virtual_camera.hal.rc`
- Added: `system_ext/etc/init/aee_aed.rc`
- Added: `system_ext/etc/init/android.hardware.audio.parameter_parser.service.rc`
- Added: `system_ext/etc/init/android.hidl.allocator@1.0-service.rc`
- Added: `system_ext/etc/init/hwservicemanager.rc`
- Added: `system_ext/etc/init/hyper_bpfloader.rc`
- Added: `system_ext/etc/init/init.miuitcptracker.rc`
- Added: `system_ext/etc/init/init.xiaomi.cammsger.rc`
- Added: `system_ext/etc/init/native.hang@1.0-service.rc`
- Added: `vendor/etc/init/miface_start_with_system_boot.rc`
- Added: `vendor/etc/init/vendor.xiaomi.hardware.batteryantiaging-service.rc`
- Removed: `system/system/etc/init/android.hidl.allocator@1.0-service.rc`
- Removed: `system/system/etc/init/bpfloader.rc`
- Removed: `system/system/etc/init/drmserver.rc`
- Removed: `system/system/etc/init/hwservicemanager.rc`
- Removed: `system/system/etc/init/mtpd.rc`
- Removed: `system/system/etc/init/racoon.rc`
- Removed: `system_ext/etc/init/init.fslog.rc`

**`system/init.environ.rc`**

```diff
--- a/system/init.environ.rc
+++ b/system/init.environ.rc
@@ -15,2 +15,3 @@
     
     
+    
```

**`system/system/etc/init/atrace.rc`**

```diff
--- a/system/system/etc/init/atrace.rc
+++ b/system/system/etc/init/atrace.rc
@@ -14,4 +14,6 @@
     chmod 0666 /sys/kernel/debug/tracing/trace_clock
     chmod 0666 /sys/kernel/tracing/trace_clock
+    chmod 0666 /sys/kernel/debug/tracing/buffer_percent
+    chmod 0666 /sys/kernel/tracing/buffer_percent
     chmod 0666 /sys/kernel/debug/tracing/buffer_size_kb
     chmod 0666 /sys/kernel/tracing/buffer_size_kb
@@ -94,4 +96,8 @@
     chmod 0666 /sys/kernel/debug/tracing/events/binder/binder_set_priority/enable
     chmod 0666 /sys/kernel/tracing/events/binder/binder_set_priority/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/binder/binder_command/enable
+    chmod 0666 /sys/kernel/tracing/events/binder/binder_command/enable
+    chmod 0666 /sys/kernel/debug/tracing/events/binder/binder_return/enable
+    chmod 0666 /sys/kernel/tracing/events/binder/binder_return/enable
     chmod 0666 /sys/kernel/debug/tracing/events/i2c/enable
     chmod 0666 /sys/kernel/tracing/events/i2c/enable
@@ -229,8 +235,4 @@
     chmod 0666 /sys/kernel/tracing/events/thermal/cdev_update/enable
 
-# Tracing disabled by default
-    write /sys/kernel/debug/tracing/tracing_on 0
-    write /sys/kernel/tracing/tracing_on 0
-
 # Read and truncate the kernel trace.
     chmod 0666 /sys/kernel/debug/tracing/trace
@@ -311,21 +313,12 @@
     chmod 0666 /sys/kernel/debug/tracing/events/synthetic/suspend_resume_minimal/enable
 
-on late-init && property:ro.boot.fastboot.boottrace=enabled
-    setprop debug.atrace.tags.enableflags 802922
-    setprop persist.traced.enable 0
-    write /sys/kernel/tracing/events/binder/binder_transaction/enable 1
-    write /sys/kernel/tracing/events/binder/binder_transaction_received/enable 1
-    write /sys/kernel/tracing/events/binder/binder_transaction_alloc_buf/enable 1
-    write /sys/kernel/tracing/events/binder/binder_set_priority/enable 1
-    write /sys/kernel/tracing/events/binder/binder_lock/enable 1
-    write /sys/kernel/tracing/events/binder/binder_locked/enable 1
-    write /sys/kernel/tracing/events/binder/binder_unlock/enable 1
-    write /sys/kernel/debug/tracing/tracing_on 1
-    write /sys/kernel/tracing/tracing_on 1
+on late-init && property:ro.boot.fastboot.boottrace=
+    write /sys/kernel/debug/tracing/tracing_on 0
+    write /sys/kernel/tracing/tracing_on 0
 
 # Only create the tracing instance if persist.mm_events.enabled
 # Attempting to remove the tracing instance after it has been created
 # will likely fail with EBUSY as it would be in use by traced_probes.
-on post-fs-data && property:persist.mm_events.enabled=true
+on mm_events_property_available && property:persist.mm_events.enabled=true
 # Create MM Events Tracing Instance for Kmem Activity Trigger
     mkdir /sys/kernel/debug/tracing/instances/mm_events 0755 system system
@@ -412,4 +405,7 @@
     chmod 0666 /sys/kernel/tracing/instances/mm_events/per_cpu/cpu23/trace
 
+on property:ro.persistent_properties.ready=true
+    trigger mm_events_property_available
+
 # Handle hyp tracing instance
 on late-init && property:ro.boot.hypervisor.vm.supported=1
@@ -535,5 +531,4 @@
     chmod 0440 /sys/kernel/tracing/hyp/events/hyp/host_mem_abort/id
 
-
 on property:persist.debug.atrace.boottrace=1
     start boottrace
@@ -545,15 +540,23 @@
     oneshot
 
-on property:sys.boot_completed=1 && property:ro.boot.fastboot.boottrace=enabled
-    setprop debug.atrace.tags.enableflags 0
-    setprop persist.traced.enable 1
-    write /sys/kernel/tracing/events/binder/binder_transaction/enable 0
-    write /sys/kernel/tracing/events/binder/binder_transaction_received/enable 0
-    write /sys/kernel/tracing/events/binder/binder_transaction_alloc_buf/enable 0
-    write /sys/kernel/tracing/events/binder/binder_set_priority/enable 0
-    write /sys/kernel/tracing/events/binder/binder_lock/enable 0
-    write /sys/kernel/tracing/events/binder/binder_locked/enable 0
-    write /sys/kernel/tracing/events/binder/binder_unlock/enable 0
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/audioserver.rc`**

```diff
--- a/system/system/etc/init/audioserver.rc
+++ b/system/system/etc/init/audioserver.rc
@@ -3,6 +3,8 @@
     user audioserver
     # media gid needed for /dev/fm (radio) and for /data/misc/media (tee)
-    group audio camera drmrpc media mediadrm net_bt net_bt_admin net_bw_acct wakelock log
+    group audio camera drmrpc media mediadrm net_bt net_bt_admin net_bw_acct wakelock log system
     capabilities BLOCK_SUSPEND
+    # match rtprio cur / max with sensor service as we handle AR/VR HID sensor data.
+    rlimit rtprio 10 10
     ioprio rt 4
     task_profiles ProcessCapacityHigh HighPerformance
@@ -63,6 +65,4 @@
 
 # MTK DebugLogger Dynamic Settings
-on property:vendor.af.audioserver.restart=0
-    stop audioserver
 on property:vendor.af.audioserver.restart=1
-    start audioserver
+    restart audioserver
```

**`system/system/etc/init/bootanim.rc`**

```diff
--- a/system/system/etc/init/bootanim.rc
+++ b/system/system/etc/init/bootanim.rc
@@ -2,5 +2,5 @@
     class core animation
     # MIUI MOD: DMS_BootAnimationPolicy
-    #user graphics
+    # user graphics
     user audioserver
     # END DMS_BootAnimationPolicy
```

**`system/system/etc/init/cameraserver.rc`**

```diff
--- a/system/system/etc/init/cameraserver.rc
+++ b/system/system/etc/init/cameraserver.rc
@@ -1,13 +1,24 @@
-on property:sys.boot_completed=1
-    write /proc/${persist.vendor.camera.provider.pid}/reclaim anon
+# MIUI ADD: Camera_PerformanceEnhance
+on property:persist.sys.camera.cameraservice.uid_idle=1
+    exec_background /system/bin/micompactmemory ${persist.vendor.camera.provider.pid} anon
+# END Camera_PerformanceEnhance
 
 service cameraserver /system/bin/cameraserver
     class main
     user cameraserver
+# MIUI ADD: Camera_MemoryEnhance
+#   group audio camera input drmrpc
     group audio camera input drmrpc readproc
+# END Camera_MemoryEnhance
     ioprio rt 4
-    task_profiles CameraServiceCapacity MaxPerformance
+# MIUI ADD: Camera_PerformanceEnhance
+#    task_profiles CameraServiceCapacity MaxPerformance
+    task_profiles CameraServiceCapacity CameraServicePerformance
+# END Camera_PerformanceEnhance
     rlimit rtprio 10 10
-    writepid /dev/memcg/camera/service/cgroup.procs
+    capabilities SYS_NICE
     onrestart class_restart cameraWatchdog
     interface aidl android.frameworks.cameraservice.service.ICameraService/default
+# MIUI ADD: Camera_MemoryEnhance
+    writepid /dev/memcg/camera/service/cgroup.procs
+# END Camera_MemoryEnhance
```

**`system/system/etc/init/dumpstate.rc`**

```diff
--- a/system/system/etc/init/dumpstate.rc
+++ b/system/system/etc/init/dumpstate.rc
@@ -36,2 +36,11 @@
     oneshot
 # END DumpState_LiteBugReport
+
+# MIUI ADD: Stability_MiniBugreport
+service hyperBugreportState /system/bin/dumpstate -M
+    socket dumpstate stream 0660 shell log
+    class main
+    disabled
+    oneshot
+    user root
+# END Stability_MiniBugreport
```

**`system/system/etc/init/hw/init.rc`**

```diff
--- a/system/system/etc/init/hw/init.rc
+++ b/system/system/etc/init/hw/init.rc
@@ -37,12 +37,15 @@
     # cgroup for system_server and surfaceflinger
     mkdir /dev/memcg/system 0550 system system
-    
+
     # MIUI ADD: Performance_MemoryEnhance
     # cgroup for MemoryFreezeProcess
     mkdir /dev/memcg/freeze-app 0755 system system
     write /dev/memcg/freeze-app/memory.swappiness 60
+    # END Performance_MemoryEnhance
+
+    # MIUI ADD: Performance_MemoryEnhance
     mkdir /dev/memcg/protected-app 0755 system system
     # END Performance_MemoryEnhance
-    
+
     # symlink the Android specific /dev/tun to Linux expected /dev/net/tun
     mkdir /dev/net 0755 root root
@@ -82,7 +85,5 @@
     # the libraries are available to the processes started after this statement.
     exec_start apexd-bootstrap
-
-    # Generate linker config based on apex mounted in bootstrap namespace
-    update_linker_config
+    perform_apex_config --bootstrap
 
     # These must already exist by the time boringssl_self_test32 / boringssl_self_test64 run.
@@ -101,9 +102,17 @@
     # checker programs.
     mkdir /dev/fscklogs 0770 root system
-    # MIUI ADD: Performance_MemoryEnhance
-    on property:sys.boot_completed=1
+
+    # Create tmpfs for use by the shell user.
+    mount tmpfs tmpfs /tmp
+    restorecon /tmp
+    chown shell shell /tmp
+    chmod 0771 /tmp
+
+# MIUI ADD: Performance_MemoryEnhance
+on property:sys.boot_completed=1
     write /dev/memcg/freeze-app/memory.anno_writeback_enable 1
     write /dev/memcg/protected-app/memory.anno_writeback_protected 1
-    # END Performance_MemoryEnhance
+# END Performance_MemoryEnhance
+
 on init
     sysclktz 0
@@ -116,4 +125,7 @@
     symlink /proc/self/fd/1 /dev/stdout
     symlink /proc/self/fd/2 /dev/stderr
+
+    # Create socket dir for ot-daemon
+    mkdir /dev/socket/ot-daemon 0770 thread_network thread_network
 
     # Create energy-aware scheduler tuning nodes
@@ -252,4 +264,5 @@
     write /dev/blkio/blkio.group_idle 0
     write /dev/blkio/background/blkio.group_idle 0
+    write /dev/blkio/background/blkio.prio.class restrict-to-be
 
     restorecon_recursive /mnt
@@ -313,4 +326,7 @@
     mkdir /mnt/runtime/full 0755 root root
     mkdir /mnt/runtime/full/self 0755 root root
+
+    # For Pre-reboot Dexopt
+    mkdir /mnt/pre_reboot_dexopt 0755 artd artd
 
     # Symlink to keep legacy apps working in multi-user world
@@ -392,23 +408,10 @@
     copy /dev/cpuset/mems /dev/cpuset/camera-daemon/mems
 
-# MIUI ADD: Camera_PerformanceEnhance
-    #create cpuset for camera background
-    mkdir /dev/cpuset/camera-background
-    copy /dev/cpuset/cpus /dev/cpuset/camera-background/cpus
-    copy /dev/cpuset/mems /dev/cpuset/camera-background/mems
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/hw/init.usb.rc`**

```diff
--- a/system/system/etc/init/hw/init.usb.rc
+++ b/system/system/etc/init/hw/init.usb.rc
@@ -19,4 +19,5 @@
     updatable
     seclabel u:r:adbd:s0
+    user root
 
 on property:vendor.sys.usb.adb.disabled=*
```

**`system/system/etc/init/hw/init.zygote32.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote32.rc
+++ b/system/system/etc/init/hw/init.zygote32.rc
@@ -14,7 +14,7 @@
     onrestart restart cameraserver
     onrestart restart media
-    onrestart restart media.tuner
+    onrestart restart --only-if-running media.tuner
     onrestart restart netd
     onrestart restart wificond
-    task_profiles ProcessCapacityHigh
+    task_profiles ProcessCapacityHigh MaxPerformance
     critical window=${zygote.critical_window.minute:-off} target=zygote-fatal
```

**`system/system/etc/init/hw/init.zygote64.rc`**

```diff
--- a/system/system/etc/init/hw/init.zygote64.rc
+++ b/system/system/etc/init/hw/init.zygote64.rc
@@ -14,5 +14,5 @@
     onrestart restart cameraserver
     onrestart restart media
-    onrestart restart media.tuner
+    onrestart restart --only-if-running media.tuner
     onrestart restart netd
     onrestart restart wificond
```

**`system/system/etc/init/keystore2.rc`**

```diff
--- a/system/system/etc/init/keystore2.rc
+++ b/system/system/etc/init/keystore2.rc
@@ -12,2 +12,4 @@
     group keystore readproc log
     task_profiles ProcessCapacityHigh
+    # The default memlock limit of 65536 bytes is too low for keystore.
+    rlimit memlock unlimited unlimited
```

**`system/system/etc/init/lmkd.rc`**

```diff
--- a/system/system/etc/init/lmkd.rc
+++ b/system/system/etc/init/lmkd.rc
@@ -10,4 +10,7 @@
 on property:lmkd.reinit=1
     exec_background /system/bin/lmkd --reinit
+
+on property:sys.boot_completed=1
+    exec_background /system/bin/lmkd --boot_completed
 
 # reinitialize lmkd after device finished booting if experiments set any flags during boot
@@ -42,6 +45,8 @@
     setprop lmkd.reinit ${sys.boot_completed:-0}
 
-on property:persist.device_config.lmkd_native.thrashing_limit_critical=*
-    setprop lmkd.reinit ${sys.boot_completed:-0}
+# N19A-V code for BUGN19AUPV-868 by p-shaoweijie at 2024/09/24 start
+#on property:persist.device_config.lmkd_native.thrashing_limit_critical=*
+#    setprop lmkd.reinit ${sys.boot_completed:-0}
+# N19A-V code for BUGN19AUPV-868 by p-shaoweijie at 2024/09/24 end
 
 on property:persist.device_config.lmkd_native.swap_util_max=*
@@ -50,2 +55,11 @@
 on property:persist.device_config.lmkd_native.filecache_min_kb=*
     setprop lmkd.reinit ${sys.boot_completed:-0}
+
+on property:persist.device_config.lmkd_native.direct_reclaim_threshold_ms=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
+
+on property:persist.device_config.lmkd_native.swap_compression_ratio=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
+
+on property:persist.device_config.lmkd_native.lowmem_min_oom_score=*
+    setprop lmkd.reinit ${sys.boot_completed:-0}
```

**`system/system/etc/init/logd.rc`**

```diff
--- a/system/system/etc/init/logd.rc
+++ b/system/system/etc/init/logd.rc
@@ -19,6 +19,6 @@
     task_profiles ServiceCapacityLow
 
-# Limit SELinux denial generation to 5/second
-service logd-auditctl /system/bin/auditctl -r 5
+# Limit SELinux denial generation, defaulting to 5/second
+service logd-auditctl /system/bin/auditctl -r ${persist.logd.audit.rate:-5}
     oneshot
     disabled
@@ -35,2 +35,5 @@
 on property:sys.boot_completed=1
     start logd-auditctl
+
+on property:persist.logd.audit.rate=*
+    start logd-auditctl
```

**`system/system/etc/init/mtectrl.rc`**

```diff
--- a/system/system/etc/init/mtectrl.rc
+++ b/system/system/etc/init/mtectrl.rc
@@ -13,9 +13,9 @@
 # limitations under the License.
 
-on property:arm64.memtag.bootctl=*
+on property:arm64.memtag.bootctl=* && property:ro.arm64.memtag.bootctl_supported=1
   wait_for_prop arm64.memtag.bootctl_loaded 1
   exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} ${persist.device_config.runtime_native_boot.bootloader_override:-default}
 
-on property:persist.device_config.runtime_native_boot.bootloader_override=*
+on property:persist.device_config.runtime_native_boot.bootloader_override=* && property:ro.arm64.memtag.bootctl_supported=1
   wait_for_prop arm64.memtag.bootctl_loaded 1
   exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} ${persist.device_config.runtime_native_boot.bootloader_override:-default}
@@ -23,8 +23,11 @@
 # adbd gets initialized in init, so run before that. this makes sure that the
 # user does not change the value before we initialize it
-on early-init && property:ro.arm64.memtag.bootctl_supported=1
+on early-boot && property:ro.arm64.memtag.bootctl_supported=1
   exec_background -- /system/bin/mtectrl -s arm64.memtag.bootctl -f arm64.memtag.bootctl_loaded
 
-on shutdown && property:ro.arm64.memtag.bootctl_supported=1
+on shutdown && property:ro.arm64.memtag.bootctl_supported=1 && property:arm64.memtag.bootctl_loaded=*
   # This doesn't use wait_for_prop to not stall the shutdown.
   exec -- /system/bin/mtectrl ${arm64.memtag.bootctl:-none} ${persist.device_config.runtime_native_boot.bootloader_override:-default}
+
+on property:persist.device_config.runtime_native_boot.bootloader_override=force_on
+  setprop persist.sys.mte.permissive 1
```

**`system/system/etc/init/netd.rc`**

```diff
--- a/system/system/etc/init/netd.rc
+++ b/system/system/etc/init/netd.rc
@@ -33,7 +33,2 @@
 on property:persist.vendor.net.doxlat=false
     setprop net.464xlat.cellular.enabled false
-
-# MIUI ADD: NETWORK_LogEnhance
-# open MDnsSdListener log
-setprop log.tag.MDnsDS D
-# END NETWORK_LogEnhance
```

**`system/system/etc/init/odsign.rc`**

```diff
--- a/system/system/etc/init/odsign.rc
+++ b/system/system/etc/init/odsign.rc
@@ -4,11 +4,8 @@
     group system
     disabled # does not start with the core class
-    # Explicitly specify empty capabilities, otherwise odsign will inherit all
-    # the capabilities from init.
-    # Note: whether a process can use capabilities is controlled by SELinux, so
-    # inheriting all the capabilities from init is not a security issue.
-    # However, for defense-in-depth and just for the sake of bookkeeping it's
-    # better to explicitly state that odsign doesn't need any capabilities.
-    capabilities
+    # We need SYS_NICE in order to allow the crosvm child process to use it.
+    # (b/322197421). odsign itself never uses it (and isn't allowed to by
+    # SELinux).
+    capabilities SYS_NICE
 
 # Note that odsign is not oneshot, but stopped manually when it exits. This
```

**`system/system/etc/init/perfetto.rc`**

```diff
--- a/system/system/etc/init/perfetto.rc
+++ b/system/system/etc/init/perfetto.rc
@@ -20,5 +20,5 @@
     user nobody
     group nobody
-    task_profiles ServiceCapacityLow
+    task_profiles ProcessCapacityHigh HighEnergySaving
 
 service traced_probes /system/bin/traced_probes
@@ -29,5 +29,5 @@
     # only on userdebug/eng via selinux (see traced_probes.te).
     group nobody readproc log readtracefs
-    task_profiles ServiceCapacityLow
+    task_profiles ProcessCapacityHigh HighEnergySaving
     # Clean up procfs configuration even if traced_probes crashes
     # unexpectedly.
@@ -57,4 +57,7 @@
     # by the bug reporting UI (ls+getattr).
     mkdir /data/misc/perfetto-traces/bugreport 0773 root shell
+
+    # Traces in this directory are only accessed by system server
+    mkdir /data/misc/perfetto-traces/profiling 0777 root shell
 
     # This directory allows shell to save configs file in a place where the
@@ -117,20 +120,4 @@
     trigger perfetto_maybe_trace_on_boot
 
-# MIUI ADD: Performance_PerformanceEnhance
-on post-fs-data && property:ro.product.device=rothko
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fbt_systrace/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fstb_systrace/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fpsgo_main_systrace/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fpsgo_main_trace/enable
-
-on post-fs-data && property:ro.product.device=degas
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fbt_systrace/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fstb_systrace/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fpsgo_main_systrace/enable
-    chmod 0666 /sys/kernel/tracing/events/fpsgo/fpsgo_main_trace/enable
-# END Performance_PerformanceEnhance
-
 service perfetto_trace_on_boot /system/bin/perfetto -c /data/misc/perfetto-configs/boottrace.pbtxt --txt -o /data/misc/perfetto-traces/boottrace.perfetto-trace
     disabled
@@ -144,4 +131,56 @@
 # Then create a new config which contains `activate_triggers: <trigger name>` where <trigger name> is
 # the name specified in configuration used in perfetto_trace_on_boot.
-on property:sys.boot_completed=1
+on property:sys.boot_completed=1 && property:init.svc.perfetto_trace_on_boot=running
     exec -- /system/bin/perfetto -c /data/misc/perfetto-configs/stopboottracetrigger.pbtxt --txt
+
+# Forcefully enable select userspace (atrace) tracing categories early into the
+# userspace boot. This is primarily for capturing zygote events without waiting
+# for perfetto daemons or the /data partition.
+on late-init && property:ro.boot.fastboot.boottrace=enabled
+    setprop debug.atrace.tags.enableflags 802922
+
+# disable on boot complete when using textual ftrace tracing without perfetto.
+on property:sys.boot_completed=1 && property:ro.boot.fastboot.boottrace=enabled && property:init.svc.perfetto_trace_on_boot=
+    setprop debug.atrace.tags.enableflags 0
+    write /sys/kernel/debug/tracing/tracing_on 0
+    write /sys/kernel/tracing/tracing_on 0
+
+# These must be set as soon as possible for processes guarded by
+# android.sdk_sysprop_guard to find and cache the memory locations of
+# where these sysprops are stored, particularly SurfaceFlinger which starts
+# very early.
+# TODO(b/281329340): remove this when no longer needed.
+on init
+    setprop debug.perfetto.sdk_sysprop_guard_generation 0
+    setprop debug.hwui.skia_tracing_enabled false
+    setprop debug.hwui.skia_use_perfetto_track_events false
+    setprop debug.renderengine.skia_tracing_enabled false
+    setprop debug.renderengine.skia_use_perfetto_track_events false
+
+##############################################################################
+#  perfetto_persistent_sysui_tracing_for_bugreport - Keeps a persistent active
+#  tracing session, for debugging purposes
+##############################################################################
... (truncated at 80 lines; compare full snapshots)
```

**`system/system/etc/init/servicemanager.rc`**

```diff
--- a/system/system/etc/init/servicemanager.rc
+++ b/system/system/etc/init/servicemanager.rc
@@ -12,4 +12,4 @@
     onrestart class_restart --only-enabled hal
     onrestart class_restart --only-enabled early_hal
-    task_profiles ServiceCapacityLow
+    task_profiles ProcessCapacityHigh
     shutdown critical
```

**`system/system/etc/init/simpleperf.rc`**

```diff
--- a/system/system/etc/init/simpleperf.rc
+++ b/system/system/etc/init/simpleperf.rc
@@ -1,3 +1,9 @@
+# Not a service because services can only be stopped with SIGKILL
+# (or SIGTERM+200ms+SIGKILL with gentle_kill), and simpleperf
+# needs more than 200ms to clean up.
 
-on zygote-start && property:ro.debuggable=1 && property:persist.simpleperf.boot_record=*
-  exec_background /system/bin/simpleperf boot-record --log-to-android-buffer --record "${persist.simpleperf.boot_record}"
+on early-init && property:ro.boot.simpleperf.boot_record=*
+  exec_background u:r:su:s0 root root -- /system/bin/simpleperf record -a -g --exclude-perf -o /tmp/boot_perf.data
+
+on property:sys.boot_completed=1 && property:ro.boot.simpleperf.boot_record=*
+  exec u:r:su:s0 root root -- /system/bin/killall simpleperf
```

**`system/system/etc/init/surfaceflinger.rc`**

```diff
--- a/system/system/etc/init/surfaceflinger.rc
+++ b/system/system/etc/init/surfaceflinger.rc
@@ -9,4 +9,7 @@
     socket pdx/system/vr/display/manager    stream 0666 system graphics u:object_r:pdx_display_manager_endpoint_socket:s0
     socket pdx/system/vr/display/vsync      stream 0666 system graphics u:object_r:pdx_display_vsync_endpoint_socket:s0
+    # MIUI ADD: Performance_UnfairMem
+    writepid /proc/mi_mem_engine/sf_pid
+    # END Performance_UnfairMem
 
 on property:vendor.debug.sf.restart=1
```

**`system/system/etc/init/update_engine.rc`**

```diff
--- a/system/system/etc/init/update_engine.rc
+++ b/system/system/etc/init/update_engine.rc
@@ -1,2 +1,3 @@
+# LINT.IfChange
 service update_engine /system/bin/update_engine --logtostderr --logtofile --foreground
     class late_start
@@ -8,2 +9,3 @@
 on property:ro.boot.slot_suffix=*
     enable update_engine
+# LINT.ThenChange(update_engine_nostats.rc)
```

**`system/system/etc/ueventd.rc`**

```diff
--- a/system/system/etc/ueventd.rc
+++ b/system/system/etc/ueventd.rc
@@ -30,4 +30,9 @@
    devname uevent_devpath
    dirname /dev/dma_heap
+
+subsystem vfio
+    devname uevent_devpath
+    dirname /dev/vfio
+
 # ueventd can only set permissions on device nodes and their associated
 # sysfs attributes, not on arbitrary paths.
@@ -50,4 +55,5 @@
 /dev/hwbinder             0666   root       root
 /dev/vndbinder            0666   root       root
+/dev/vfio/*               0666   root       root
 
 /dev/pmsg0                0222   root       log
@@ -77,4 +83,5 @@
 /dev/usb_accessory        0660   root       usb
 /dev/tun                  0660   system     vpn
+/dev/hidraw*              0660   system     system
 
 # CDMA radio interface MUX
```

**`system_ext/etc/init/aee_aed64.rc`**

```diff
--- a/system_ext/etc/init/aee_aed64.rc
+++ b/system_ext/etc/init/aee_aed64.rc
@@ -2,2 +2,3 @@
     group root readproc system debuggerd log package_info radio
     writepid /dev/cpuset/system-background/tasks
+    user root
```

**`system_ext/etc/init/aee_aed64_v2.rc`**

```diff
--- a/system_ext/etc/init/aee_aed64_v2.rc
+++ b/system_ext/etc/init/aee_aed64_v2.rc
@@ -2,4 +2,5 @@
     group root readproc system debuggerd log package_info radio
     writepid /dev/cpuset/system-background/tasks
+    user root
 
 service aee-reinit_v2 /system_ext/bin/aee_aed64_v2 --reinit
```

**`system_ext/etc/init/hw/meta_init.system.rc`**

```diff
--- a/system_ext/etc/init/hw/meta_init.system.rc
+++ b/system_ext/etc/init/hw/meta_init.system.rc
@@ -16,5 +16,5 @@
 import /system/etc/init/vold.rc
 import /system/etc/init/servicemanager.rc
-import /system/etc/init/hwservicemanager.rc
+import /system_ext/etc/init/hwservicemanager.rc
 import /system/etc/init/android.hidl.allocator@1.0-service.rc
 
@@ -204,4 +204,5 @@
 
 
+    mount bpf bpf /sys/fs/bpf nodev noexec nosuid
     # enable armv8_deprecated instruction hooks
     write /proc/sys/abi/swp 1
@@ -363,4 +364,6 @@
     critical
     seclabel u:r:ueventd:s0
+    user root
+    shutdown critical
 
 service console /system/bin/sh
@@ -379,11 +382,4 @@
     start console
 
-# adbd is controlled via property triggers in init.<platform>.usb.rc
-service adbd /apex/com.android.adbd/bin/adbd --root_seclabel=u:r:su:s0
-    class core
-    socket adbd seqpacket 660 system system
-    disabled
-    override
-    seclabel u:r:adbd:s0
 
 #INTERNAL_START
```
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/hypsys_system.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.hbt.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.milletmonitor.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.miui.cameraopt.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/init.miui.ext.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/memory.swap.native@1.0-service.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/mobile_log_d.rc`
- Modified (inline diff cap reached; compare full snapshots): `system_ext/etc/init/virtual_keyboard.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/hw/init.modem.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/hw/init.project.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/miface.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/nfc-service-nxp.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/vendor.mediatek.hardware.mtkpower@1.0-init.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/vendor.xiaomi.hardware.displayfeature_aidl-service.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/vendor.xiaomi.hardware.fbo@1.0-service.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/vendor.xiaomi.hardware.micharge-service.rc`
- Modified (inline diff cap reached; compare full snapshots): `vendor/etc/init/vendor.xiaomi.hidl.minet@1.0-service.rc`

</details>

## Packages & Native Binaries

<details>
<summary>APK & APEX changes (+40 / -40 / ~361)</summary>

| Kind | Package / Path | Change | Version | Size Delta |
|---|---|---|---|---:|
| apex | `com.android.nfcservices` | added | `352090000` | +6.77 MiB |
| apex | `com.android.profiling` | added | `352090000` | +756.0 KiB |
| apex | `com.android.uwb` | added | `352090000` | +4.58 MiB |
| apex | `com.google.android.tzdata6` | added | `350820260` | +884.0 KiB |
| apex | `com.android.vndk.v34` | added (moved from `system`) | `1` | +40.33 MiB |
| apk | `com.altice.android.myapps` | added (moved from `product`) | `1.8.2` | +24.93 MiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.hg.apk)` | added | `1.0.33.2` | +847.5 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.hgie.apk)` | added | `1.0.33.2` | +847.5 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.or.apk)` | added | `1.0.200309.0_140810` | +286.6 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.tfde.apk)` | added | `1.0.200309.0_140810` | +284.0 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.ti.apk)` | added | `1.0.33.0` | +333.5 KiB |
| apk | `com.aura.oobe.vodafone` | added (moved from `product`) | `7.1.42.0` | +17.09 MiB |
| apk | `com.booking.aidprovider` | added (moved from `product`) | `1.3` | +1.03 MiB |
| apk | `com.dti.bouyguestelecom` | added (moved from `product`) | `10.3.042-6642` | +38.08 MiB |
| apk | `com.dti.telefonica` | added (moved from `product`) | `21.1.0-190` | +10.05 MiB |
| apk | `com.ebay.carrier` | added (moved from `product`) | `android-30` | +7.3 KiB |
| apk | `com.instagram.android` | added (moved from `product`) | `stub (101.0.23)` | +444.5 KiB |
| apk | `com.ironsource.appcloud.oobe.hutchison` | added (moved from `product`) | `8.1.4.0` | +17.89 MiB |
| apk | `com.miui.cotaservice` | added (moved from `product`) | `1.1.0` | +121.5 KiB |
| apk | `com.orange.aura.oobe` | added (moved from `product`) | `7.1.34.0` | +17.32 MiB |
| apk | `com.orange.update` | added (moved from `product`) | `6.2.2.1` | +5.04 MiB |
| apk | `com.sfr.android.sfrjeux` | added (moved from `product`) | `9.0.3` | +20.88 MiB |
| apk | `tv.chili.companion.android` | added (moved from `product`) | `1.4` | +24.1 KiB |
| apk | `android.auto_generated_characteristics_rro` | added | `15` | +250.2 KiB |
| apk | `com.android.companiondevicemanager.auto_generated_characteristics_rro` | added | `15` | +8.3 KiB |
| apk | `com.android.phone.auto_generated_characteristics_rro` | added | `15` | +21.0 KiB |
| apk | `com.android.providers.telephony.auto_generated_characteristics_rro` | added | `15` | +401.6 KiB |
| apk | `com.google.android.overlay.gmsconfig.photos` | added | `1.0` | +8.3 KiB |
| apk | `com.google.android.overlay.modules.healthfitness.forframework` | added | `1.0` | +12.3 KiB |
| apk | `com.android.DeviceAsWebcam` | added | `15` | +2.13 MiB |
| apk | `com.android.avatarpicker` | added | `15` | +6.36 MiB |
| apk | `com.android.devicediagnostics` | added | `15` | +13.01 MiB |
| apk | `com.android.providers.contactkeys` | added | `15` | +32.8 KiB |
| apk | `com.android.intentresolver` | added (moved from `system`) | `2021-11` | +7.43 MiB |
| apk | `com.mediatek.atmwifimeta` | added | `2.1.01.00` | +1.07 MiB |
| apk | `com.mediatek.datachannel.service` | added | `15` | +104.4 KiB |
| apk | `com.mediatek.magtapp` | added | `15` | +106.0 KiB |
| apk | `com.miui.powerkeeper` | added (moved from `system`) | `4.2.00` | +12.84 MiB |
| apk | `com.xiaomi.cameramind` | added | `1.0.0` | +3.36 MiB |
| apk | `com.xiaomi.phone` | added | `15.0.2` | +6.15 MiB |
| apex | `com.android.vndk.v34` | removed (moved to `system_ext`) | `1` | -25.12 MiB |
| apex | `com.google.android.tzdata5` | removed | `341510070` | -864.0 KiB |
| apex | `com.android.vndk.v30` | removed | `1` | -63.75 MiB |
| apk | `com.android.provision.resource.overlay` | removed | `1.0` | -16.7 KiB |
| apk | `com.android.settings.resource.overlay` | removed | `1.0` | -20.8 KiB |
| apk | `com.altice.android.myapps` | removed (moved to `mi_ext`) | `1.8.2` | -24.93 MiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.hg.apk)` | removed | `1.0.33.2` | -847.5 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.hgie.apk)` | removed | `1.0.33.2` | -847.5 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.or.apk)` | removed | `1.0.200309.0_140810` | -286.6 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.tfde.apk)` | removed | `1.0.200309.0_140810` | -284.0 KiB |
| apk | `com.amazon.appmanager (com.amazon.appmanager.ti.apk)` | removed | `1.0.33.0` | -333.5 KiB |
| apk | `com.android.internal.systemui.navbar.gestural_extra_wide_back` | removed | `1.0` | -12.3 KiB |
| apk | `com.android.internal.systemui.navbar.gestural_narrow_back` | removed | `1.0` | -12.3 KiB |
| apk | `com.android.internal.systemui.navbar.gestural_wide_back` | removed | `1.0` | -12.3 KiB |
| apk | `com.android.wallpaperpicker` | removed | `1.0` | -316.9 KiB |
| apk | `com.aura.oobe.vodafone` | removed (moved to `mi_ext`) | `6.3.19.0` | -15.91 MiB |
| apk | `com.booking.aidprovider` | removed (moved to `mi_ext`) | `1.3` | -1.03 MiB |
| apk | `com.dti.bouyguestelecom` | removed (moved to `mi_ext`) | `10.3.042-6642` | -38.08 MiB |
| apk | `com.dti.telefonica` | removed (moved to `mi_ext`) | `21.1.0-190` | -10.05 MiB |
| apk | `com.ebay.carrier` | removed (moved to `mi_ext`) | `android-30` | -7.3 KiB |
| apk | `com.google.android.apps.chromecast.app` | removed | `2.46.1.7` | -60.60 MiB |
| apk | `com.instagram.android` | removed (moved to `mi_ext`) | `stub (101.0.23)` | -444.5 KiB |
| apk | `com.ironsource.appcloud.oobe.hutchison` | removed (moved to `mi_ext`) | `6.3.83.0` | -16.45 MiB |
| apk | `com.miui.cotaservice` | removed (moved to `mi_ext`) | `1.0.9` | -121.5 KiB |
| apk | `com.orange.aura.oobe` | removed (moved to `mi_ext`) | `7.1.34.0` | -17.32 MiB |
| apk | `com.orange.update` | removed (moved to `mi_ext`) | `6.2.2.1` | -5.04 MiB |
| apk | `com.sfr.android.sfrjeux` | removed (moved to `mi_ext`) | `9.0.3` | -20.88 MiB |
| apk | `tv.chili.companion.android` | removed (moved to `mi_ext`) | `1.4` | -24.1 KiB |
| apk | `com.android.intentresolver` | removed (moved to `system_ext`) | `2021-11` | -3.19 MiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-hdpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-ldpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-mdpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-tvdpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xhdpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxhdpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.google.android.networkstack (NetworkStackGoogle-xxxhdpi.apk)` | removed | `341911000` | -16.4 KiB |
| apk | `com.miui.powerkeeper` | removed (moved to `system_ext`) | `4.2.00` | -12.19 MiB |
| apk | `com.modemdebug` | removed | `3.0` | -12.4 KiB |
| apk | `com.miui.freeform` | removed | `14` | -23.70 MiB |
| apk | `com.xiaomi.tuiservice` | removed | `14` | -24.4 KiB |
| apex | `com.android.apex.cts.shim` | updated | `1` -> `1` | -8.0 KiB |
| apex | `com.android.btservices` | updated | `340090000` -> `352090000` | -2.00 MiB |
| apex | `com.android.i18n` | updated | `1` -> `1` | +2.77 MiB |
| apex | `com.android.rkpd` | updated | `1` -> `352090000` | +260.0 KiB |
| apex | `com.android.runtime` | updated | `1` -> `1` | +3.06 MiB |
| apex | `com.android.virt` | updated | `2` -> `2` | +16.90 MiB |
| apex | `com.google.android.adbd` | updated | `341520010` -> `350820380` | -1.88 MiB |
| apex | `com.google.android.adservices` | updated | `341913040` -> `350820260` | -13.44 MiB |
| apex | `com.google.android.appsearch` | updated | `341810000` -> `350820380` | -2.00 MiB |
| apex | `com.google.android.art` | updated | `341913000` -> `350820380` | -14.75 MiB |
| apex | `com.google.android.cellbroadcast` | updated | `341810000` -> `350820380` | -11.17 MiB |
| apex | `com.google.android.configinfrastructure` | updated | `341510000` -> `350820380` | -19.4 KiB |
| apex | `com.google.android.conscrypt` | updated | `341911000` -> `350820380` | -1.29 MiB |
| apex | `com.google.android.extservices` | updated | `341911003` -> `350820383` | -4.68 MiB |
| apex | `com.google.android.healthfitness` | updated | `341811030` -> `350820380` | -7.75 MiB |
| apex | `com.google.android.ipsec` | updated | `341611000` -> `350820380` | -515.4 KiB |
| apex | `com.google.android.media` | updated | `341917000` -> `350820380` | -2.64 MiB |
| apex | `com.google.android.media.swcodec` | updated | `341711000` -> `350820380` | -14.21 MiB |
| apex | `com.google.android.mediaprovider` | updated | `341914020` -> `350820380` | -287.4 KiB |
| apex | `com.google.android.neuralnetworks` | updated | `341510000` -> `350820380` | -719.4 KiB |
| apex | `com.google.android.ondevicepersonalization` | updated | `341812000` -> `350820260` | -7.50 MiB |
| apex | `com.google.android.os.statsd` | updated | `341812000` -> `350820260` | -1.71 MiB |
| apex | `com.google.android.permission` | updated | `341810000` -> `350820380` | -10.85 MiB |
| apex | `com.google.android.resolv` | updated | `341810000` -> `350820380` | -2.09 MiB |
| apex | `com.google.android.scheduling` | updated | `341510000` -> `350820380` | -243.4 KiB |
| apex | `com.google.android.sdkext` | updated | `341710000` -> `350820380` | -475.4 KiB |
| apex | `com.google.android.tethering` | updated | `341810050` -> `350820380` | -5.65 MiB |
| apex | `com.google.android.wifi` | updated | `341810030` -> `350820380` | -4.94 MiB |
| apex | `com.google.mainline.primary.libs` | updated | `341919000` -> `350728000` | +1.18 MiB |
| apex | `com.android.compos` | updated | `2` -> `2` | +608.0 KiB |
| apex | `com.android.vndk.v31` | updated | `1` -> `1` | +16.68 MiB |
| apex | `com.android.vndk.v33` | updated | `1` -> `1` | +18.74 MiB |
| apex | `com.google.android.widevine.nonupdatable` | updated | `341113000` -> `341910000` | +4.0 KiB |
| apk | `com.duokan.phone.remotecontroller` | updated | `6.8.4R` -> `6.8.5R` | 0 B |
| apk | `com.google.ambient.streaming` | updated | `1.0` -> `1.0` | +2.48 MiB |
| apk | `com.google.android.apps.magazines` | updated | `5.80.0.530381353` -> `5.97.0.597036872` | +1.79 MiB |
| apk | `com.google.android.apps.messaging` | updated | `messages.android_20240430_01_RC02.phone_dynamic` -> `messages.android_20240806_01_RC02.phone_dynamic` | +1.19 MiB |
| apk | `com.google.android.apps.subscriptions.red` | updated | `1.180.532524126` -> `1.212.619303886` | +1.02 MiB |
| apk | `com.google.android.as` | updated | `U.1.playstore.oemfull.551370458` -> `V.5.playstore.oemfull.651703547` | +3.81 MiB |
| apk | `com.google.android.calendar` | updated | `2023.32.1-554466968-release` -> `2024.33.1-668425156-release` | -1.24 MiB |
| apk | `com.google.android.contacts` | updated | `4.39.53.668481974` -> `4.40.48.672619802` | -16.1 KiB |
| apk | `com.google.android.dialer` | updated | `130.0.633020954` -> `141.0.666893082` | +808.1 KiB |
| apk | `com.mi.global.shop` | updated | `4.9.23` -> `4.9.28` | +65.1 KiB |
| apk | `com.mi.globalbrowser` | updated | `14.17.0.3-gn` -> `14.17.0.8-gn` | +3.4 KiB |
| apk | `com.miui.euicc` | updated | `2.1.7` -> `3.0.4` | +313.7 KiB |
| apk | `com.miui.huanji` | updated | `4.3.3` -> `4.4.0.8-OS2` | -1.20 MiB |
| apk | `com.miui.yellowpage` | updated | `15.202403250` -> `16.202409140` | +233.8 KiB |
| apk | `com.tencent.soter.soterserver` | updated | `2.0.240718` -> `2.0.240826` | +60.3 KiB |
| apk | `com.xiaomi.glgm` | updated | `3.6.7.9` -> `3.6.7.6` | -395.9 KiB |
| apk | `com.xiaomi.joyose` | updated | `2.3.47` -> `2.3.68` | +14.6 KiB |
| apk | `com.xiaomi.mipicks` | updated | `32.6.5.0` -> `32.6.8.0` | +5.22 MiB |
| apk | `com.xiaomi.payment` | updated | `1.12.14-global` -> `1.13.0-global` | -3.45 MiB |
| apk | `org.ifaa.aidl.manager` | updated | `1.0.240227` -> `1.0.240903` | +4.0 KiB |
| apk | `android.aosp.overlay` | updated | `14` -> `15` | 0 B |
| apk | `android.aosp.overlay.telephony` | updated | `14` -> `15` | 0 B |
| apk | `android.autoinstalls.config.Xiaomi.model` | updated | `1` -> `1` | 0 B |
| apk | `android.miui.home.launcher.res` | updated | `14` -> `15` | 0 B |
| apk | `android.miui.overlay` | updated | `14` -> `15` | -81 B |
| apk | `android.miui.overlay.telephony` | updated | `14` -> `15` | 0 B |
| apk | `android.miui.poco.launcher.res` | updated | `14` -> `15` | 0 B |
| apk | `com.android.angle` | updated | `100` -> `100` | -3.47 MiB |
| apk | `com.android.bluetooth.overlay` | updated | `14` -> `15` | 0 B |
| apk | `com.android.camera` | updated | `5.2.002570.0` -> `5.3.000690.0` | -10.00 MiB |
| apk | `com.android.camera.overlay` | updated | `5.2.000107.2` -> `5.3.000001.2` | +76.3 KiB |
| apk | `com.android.carrierconfig.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.deskclock` | updated | `15.36.0` -> `16.18.0` | +287.2 KiB |
| apk | `com.android.deskclocklib.res20190812` | updated | `2.0` -> `2.0` | 0 B |
| apk | `com.android.hotwordenrollment.okgoogle` | updated | `14` -> `15` | -1.8 KiB |
| apk | `com.android.hotwordenrollment.xgoogle` | updated | `14` -> `15` | -1.8 KiB |
| apk | `com.android.imsserviceentitlement` | updated | `14` -> `15` | -155.9 KiB |
| apk | `com.android.inputsettings.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.corner` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.double` | updated | `1.0` -> `1.0` | -4.0 KiB |
| apk | `com.android.internal.display.cutout.emulation.hole` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.tall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.display.cutout.emulation.waterfall` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.gestural` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.threebutton` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.internal.systemui.navbar.transparent` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.managedprovisioning.overlay` | updated | `14` -> `15` | 0 B |
| apk | `com.android.networkstack.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.nfc` | updated | `14` -> `15` | +807.0 KiB |
| apk | `com.android.overlay.circletosearch` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmscontactprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmssettingprovider` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.overlay.gmssettings` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.android.overlay.systemui` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.phone.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.providers.downloads.ui` | updated | `24.01.18.110` -> `24.09.06.104` | -1.09 MiB |
| apk | `com.android.providers.settings.overlay` | updated | `14` -> `15` | 0 B |
| apk | `com.android.providers.telephony.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.role.notes.enabled` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.server.telecom.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.settings.intelligence` | updated | `14` -> `15` | +133.8 KiB |
| apk | `com.android.settings.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.soundrecorder` | updated | `5.0.23.8` -> `6.1.2` | +1003.5 KiB |
| apk | `com.android.systemui.gesture.line.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.systemui.navigation.bar.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.systemui.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.android.theme.font.notoserifsource` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.thememanager` | updated | `2.6.2.10-global` -> `2.7.0.24-global` | +40.42 MiB |
| apk | `com.android.thememanager.customizethemeconfig.config.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.updater` | updated | `8.6.4` -> `8.8.0` | +706.5 KiB |
| apk | `com.android.vending` | updated | `41.1.19-31 [0] [PR] 636190750` -> `42.4.22-31 [0] [PR] 663941805` | +1.71 MiB |
| apk | `com.android.wifi.resources.xiaomi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.wifi.system.mainline.resources.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.android.wifi.system.resources.overlay` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.bsp.catchlog` | updated | `1.1.3-SNAPSHOT` -> `1.1.9` | +64.0 KiB |
| apk | `com.google.android.accessibility.switchaccess` | updated | `1.14.0.543553192` -> `1.15.0.647194712` | +807.7 KiB |
| apk | `com.google.android.aicore` | updated | `0.stub.586265764` -> `0.stub.618919160` | 0 B |
| apk | `com.google.android.apps.docs` | updated | `2.24.167.0.all.alldpi` -> `2.24.337.1.all.alldpi` | +1.99 MiB |
| apk | `com.google.android.apps.maps` | updated | `11.88.0303` -> `11.131.0102` | +5.98 MiB |
| apk | `com.google.android.apps.photos` | updated | `6.85.0.637477501` -> `6.96.0.664905419` | +3.77 MiB |
| apk | `com.google.android.apps.restore` | updated | `1.0.609446751` -> `1.0.655144737` | +890.9 KiB |
| apk | `com.google.android.apps.safetyhub` | updated | `2024.03.28.624964577.release_gms` -> `2024.06.27.647248839.release_gms` | -234.9 KiB |
| apk | `com.google.android.apps.tachyon` | updated | `242.0.626860317.duo.android_20240421.15_p0` -> `259.0.664552474.duo.android_20240818.16_p0` | +6.05 MiB |
| apk | `com.google.android.apps.wellbeing` | updated | `1.6.569650261 (550467)` -> `1.15.657317133 (643127)` | +1.06 MiB |
| apk | `com.google.android.apps.youtube.music` | updated | `6.49.53` -> `7.16.52` | -7.71 MiB |
| apk | `com.google.android.cellbroadcastreceiver.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.google.android.cellbroadcastservice.overlay.miui` | updated | `14` -> `15` | 0 B |
| apk | `com.google.android.configupdater` | updated | `14-11896256` -> `15-12154782` | +192.4 KiB |
| apk | `com.google.android.gm` | updated | `2024.04.14.625469418.Release` -> `2024.08.18.666993204.Release` | +6.75 MiB |
| apk | `com.google.android.gms` | updated | `24.28.35 (190400-657754416)` -> `24.33.33 (260400-666381490)` | -4.50 MiB |
| apk | `com.google.android.gms.location.history` | updated | `1.2` -> `1.2` | +2.55 MiB |
| apk | `com.google.android.gms.supervision` | updated | `0.1.453788429` -> `0.1.stub` | -4.1 KiB |
| apk | `com.google.android.inputmethod.latin` | updated | `14.0.11.612796517-release-arm64-v8a` -> `14.4.07.646482735-release-arm64-v8a` | -936.0 KiB |
| apk | `com.google.android.marvin.talkback` | updated | `14.1.0.595874199` -> `15.0.0.639625893` | -908.1 KiB |
| apk | `com.google.android.modulemetadata` | updated | `2024-07-01S+` -> `2024-07-01S+` | 0 B |
| apk | `com.google.android.onetimeinitializer` | updated | `14-10347885` -> `15-12154782` | -67.3 KiB |
| apk | `com.google.android.overlay.devicelockcontroller` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.common` | updated | `1.0` -> `1.0` | +4.0 KiB |
| apk | `com.google.android.overlay.gmsconfig.geotz` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.gsa` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.gmsconfig.personalsafety` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.captiveportallogin.forframework` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.documentsui` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.ext.services` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.modulemetadata.forframework` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.permissioncontroller` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.overlay.modules.permissioncontroller.forframework` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.android.projection.gearhead` | updated | `1.2.531830-stub` -> `1.2.541450-stub` | -35.2 KiB |
| apk | `com.google.android.tts` | updated | `googletts.google-speech-apk_20230807.02_p0.554630146` -> `googletts.google-speech-apk_20240805.01_p0.659565918` | -959.3 KiB |
| apk | `com.google.android.wifi.resources.xiaomi` | updated | `1.0` -> `1.0` | 0 B |
| apk | `com.google.mainline.adservices` | updated | `2024-07-01T+` -> `2024-07-01T+` | 0 B |
| apk | `com.google.mainline.telemetry` | updated | `2024-07-01S+` -> `2024-07-01S+` | 0 B |
| apk | `com.mi.android.globalFileexplorer` | updated | `V1-230648` -> `V1-240018` | +3.51 MiB |
| apk | `com.mi.globallayout` | updated | `3.1.0.21` -> `3.1.0.20` | -4.1 KiB |
| apk | `com.mi.healthglobal` | updated | `1.0.18.0` -> `1.0.20.0` | +28.3 KiB |
| apk | `com.microsoft.appmanager` | updated | `1.24044.55.0` -> `1.24064.31.0` | +700.7 KiB |
| apk | `com.microsoft.deviceintegrationservice` | updated | `2.24044.7.22.0` -> `2.24064.7.25.0` | +272.4 KiB |
| ... | `... and 211 more updated in diff JSON` | - | - | - |

</details>

<details>
<summary>Native ELF binaries & shared libraries (+1048 / -129 / 191 DT_NEEDED changed, 1120 rebuilt)</summary>

- Added `odm/bin/vendor.xiaomi.hardware.mikeybag-service` (aarch64)
- Added `odm/lib/vendor.xiaomi.hardware.mikeybag-impl.so` (arm)
- Added `odm/lib64/vendor.xiaomi.hardware.mikeybag-impl.so` (aarch64)
- Added `system/system/bin/aconfigd` (aarch64)
- Added `system/system/bin/aflags` (aarch64)
- Added `system/system/bin/app_process32` (arm)
- Added `system/system/bin/bootstrap/linker` (arm)
- Added `system/system/bin/boringssl_self_test32` (arm)
- Added `system/system/bin/drmserver32` (arm)
- Added `system/system/bin/gpu_counter_producer` (aarch64)
- Added `system/system/bin/kcmdlinectrl` (aarch64)
- Added `system/system/bin/mediaserver32` (arm)
- Added `system/system/bin/misctrl` (aarch64)
- Added `system/system/bin/pintool` (aarch64)
- Added `system/system/bin/printflags` (aarch64)
- Added `system/system/bin/sfdo` (aarch64)
- Added `system/system/bin/trace_redactor` (aarch64)
- Added `system/system/bin/uprobestats` (aarch64)
- Added `system/system/bin/vintf` (aarch64)
- Added `system/system/bin/virtual_camera` (aarch64)
- Added `system/system/lib/aaudio-aidl-cpp.so` (arm)
- Added `system/system/lib/aconfig_mediacodec_flags_c_lib.so` (arm)
- Added `system/system/lib/aconfig_text_flags_c_lib.so` (arm)
- Added `system/system/lib/android.companion.virtual.virtualdevice_aidl-cpp.so` (arm)
- Added `system/system/lib/android.companion.virtualdevice.flags-aconfig-cc.so` (arm)
- Added `system/system/lib/android.database.sqlite-aconfig-cc.so` (arm)
- Added `system/system/lib/android.frameworks.schedulerservice@1.0.so` (arm)
- Added `system/system/lib/android.frameworks.sensorservice-V1-ndk.so` (arm)
- Added `system/system/lib/android.frameworks.sensorservice@1.0.so` (arm)
- Added `system/system/lib/android.frameworks.stats-V2-ndk.so` (arm)
- Added `system/system/lib/android.frameworks.stats@1.0.so` (arm)
- Added `system/system/lib/android.hardware.atrace@1.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.common-V3-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.common-util.so` (arm)
- Added `system/system/lib/android.hardware.audio.common@2.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.common@5.0-util.so` (arm)
- Added `system/system/lib/android.hardware.audio.common@5.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.common@6.0-util.so` (arm)
- Added `system/system/lib/android.hardware.audio.common@6.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.common@7.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.core-V2-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.core.sounddose-V2-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect-V2-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect@5.0-util.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect@5.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect@6.0-util.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect@6.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.effect@7.0.so` (arm)
- Added `system/system/lib/android.hardware.audio.sounddose-V2-ndk.so` (arm)
- Added `system/system/lib/android.hardware.audio@5.0-util.so` (arm)
- ... and 998 more added binaries in diff JSON
- Removed `system/system/bin/badblocks` (aarch64)
- Removed `system/system/bin/btfloader` (aarch64)
- Removed `system/system/bin/hw/android.hidl.allocator@1.0-service` (aarch64)
- Removed `system/system/bin/hwservicemanager` (aarch64)
- Removed `system/system/bin/ip-up-vpn` (aarch64)
- Removed `system/system/bin/micd` (aarch64)
- Removed `system/system/bin/mtpd` (aarch64)
- Removed `system/system/bin/pppd` (aarch64)
- Removed `system/system/bin/racoon` (aarch64)
- Removed `system/system/bin/viewcompiler` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.common-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.common@2.0.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.device-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.device@2.0.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.device@2.1.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.service-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.service@2.0.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.service@2.1.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.cameraservice.service@2.2.so` (aarch64)
- Removed `system/system/lib64/android.frameworks.displayservice@1.0.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.common-V2-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.common@4.0-util.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.common@4.0.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.core-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.core.sounddose-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.effect-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.effect@4.0-util.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.effect@4.0.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio.sounddose-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio@4.0-util.so` (aarch64)
- Removed `system/system/lib64/android.hardware.audio@4.0.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.common-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.device-V2-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.metadata-V2-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.provider-V2-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.provider@2.4.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.provider@2.5.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.provider@2.6.so` (aarch64)
- Removed `system/system/lib64/android.hardware.camera.provider@2.7.so` (aarch64)
- Removed `system/system/lib64/android.hardware.graphics.common-V4-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.graphics.composer3-V2-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.graphics.composer@2.1.so` (aarch64)
- Removed `system/system/lib64/android.hardware.graphics.composer@2.2.so` (aarch64)
- Removed `system/system/lib64/android.hardware.graphics.composer@2.3.so` (aarch64)
- Removed `system/system/lib64/android.hardware.graphics.composer@2.4.so` (aarch64)
- Removed `system/system/lib64/android.hardware.health.storage-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.health.storage@1.0.so` (aarch64)
- Removed `system/system/lib64/android.hardware.identity-support-lib.so` (aarch64)
- Removed `system/system/lib64/android.hardware.media.bufferpool2-V1-ndk.so` (aarch64)
- Removed `system/system/lib64/android.hardware.net.nlinterceptor-V1-ndk.so` (aarch64)
- ... and 79 more removed binaries in diff JSON
- Dependencies changed `system/system/bin/apexd`: +libvintf.so
- Dependencies changed `system/system/bin/audioserver`: +aaudio-aidl-cpp.so,android.hardware.audio.core.sounddose-V2-ndk.so,android.media.audio.common.types-V5-cpp.so,android.media.audiopolicy-aconfig-cc.so,audioclient-types-aidl-cpp.so,audioflinger-aidl-cpp.so,audiopolicy-aidl-cpp.so,audiopolicy-types-aidl-cpp.so,av-types-aidl-cpp.so,capture_state_listener-aidl-cpp.so,com.android.media.aaudio-aconfig-cc.so,com.android.media.audio-aconfig-cc.so,effect-aidl-cpp.so,framework-permission-aidl-cpp.so,libPlatformProperties.so,libaaudio_internal.so,libactivitymanager_aidl.so,libaudioclient_aidl_conversion.so,libaudiocloudctrl.so,libaudiodumpextmtk.so,libaudioflinger_datapath.so,libaudioflinger_fastpath.so,libaudioflinger_timing.so,libaudioflinger_utils.so,libaudiofoundation.so,libaudiohal.so,libaudiomanager.so,libaudiopolicy.so,libaudiopolicycomponents.so,libaudiopolicycustomextensions.so,libaudiopolicymanagerdefault.so,libaudiousecasevalidation.so,libaudioutilmtk.so,libaudioutils.so,libbase.so,libbinder_ndk.so,libhardware_legacy.so,libheadtracking-binding.so,libheadtracking.so,libmedia_helper.so,libmediametrics.so,libmemunreachable.so,libmis_audioled.so,libmtkaudio_utils.so,libpermission.so,libprocessgroup.so,libsensor.so,libsensorprivacy.so,libshmemcompat.so,libsounddose.so,libstagefright_foundation.so,libvoicechange.so,libxlog.so,libxml2.so,spatializer-aidl-cpp.so,vendor.dolby_3_8_5.hardware.dms@2.0.so; -libaaudioservice.so,libaudioflinger.so,libaudiopolicyservice.so,libmedialogservice.so
- Dependencies changed `system/system/bin/bpfloader`: -libbpf_android.so,libbpf_bcc.so,libcutils.so,libnetdutils.so
- Dependencies changed `system/system/bin/cameraserver`: +android.companion.virtual.virtualdevice_aidl-cpp.so,android.companion.virtualdevice.flags-aconfig-cc.so,android.hardware.camera.device@3.3.so,android.hardware.camera.device@3.5.so,android.hardware.camera.device@3.6.so,android.hardware.camera.device@3.7.so,android.hardware.common-V2-ndk.so,android.hardware.common.fmq-V1-ndk.so,android.hardware.graphics.common-V5-ndk.so,camera_platform_flags_c_lib.so,com.android.window.flags.window-aconfig_flags_c_lib.so,libactivitymanager_aidl.so,libbase.so,libcamera_client.so,libcamera_metadata.so,libcutils.so,libexif.so,libfmq.so,libhardware.so,libimage_io.so,libjpeg.so,libmedia.so,libmedia_codeclist.so,libmedia_omx.so,libmediautils.so,libmemunreachable.so,libnativewindow.so,libpermission.so,libprocessgroup.so,libprocinfo.so,libsensorprivacy.so,libstagefright.so,libstagefright_foundation.so,libultrahdr.so,libutilscallstack.so,libvendorsupport.so,libxml2.so,libyuv.so,media_permission-aidl-cpp.so; -android.hardware.camera.provider-V2-ndk.so,android.hardware.camera.provider@2.4.so,android.hardware.camera.provider@2.5.so,android.hardware.camera.provider@2.6.so,android.hardware.camera.provider@2.7.so,libcameraservice.so
- Dependencies changed `system/system/bin/credstore`: +libcppcose_rkp.so,libhardware.so,libkeymaster_portable.so,liblog.so,libpuresoftkeymasterdevice.so,libsoft_attestation_cert.so; -android.hardware.identity-support-lib.so,libcredstore_aidl.so,libkeymaster4support.so,librkp_support.so,libvintf.so
- Dependencies changed `system/system/bin/dmabuf_dump`: +libmeminfo.so
- Dependencies changed `system/system/bin/dump.erofs`: +libbase.so,libcutils.so,libext2_uuid.so,liblog.so,liblz4.so,libselinux.so
- Dependencies changed `system/system/bin/dumpstate`: +device_policy_aconfig_flags_c_lib.so,libaconfig_storage_read_api_cc.so,server_configurable_flags.so
- Dependencies changed `system/system/bin/e2fsdroid`: +libc++.so
- Dependencies changed `system/system/bin/fsck.erofs`: +libbase.so,libcutils.so,libext2_uuid.so,liblog.so,liblz4.so,libselinux.so
- Dependencies changed `system/system/bin/gpuservice`: +libbase.so,libbpf_bcc.so,libgpuwork.so,libgraphicsenv.so,libjsoncpp.so,libprotoutil.so,libstatslog.so,libstatspull.so,libstatssocket.so,libvulkan.so; -libgpuservice.so
- Dependencies changed `system/system/bin/hw/android.system.suspend-service`: -android.system.suspend.control-V1-cpp.so,android.system.suspend.control.internal-cpp.so,android.system.suspend@1.0.so,libSuspendProperties.so
- Dependencies changed `system/system/bin/idmap2`: +libpng.so; -libidmap2_policies.so
- Dependencies changed `system/system/bin/idmap2d`: -libidmap2_policies.so
- Dependencies changed `system/system/bin/init`: +libPlatformProperties.so,libvendorsupport.so; -libcrypto.so,libkeyutils.so,libziparchive.so
- Dependencies changed `system/system/bin/keystore2`: +libhidlbase.so; -libvintf.so
- Dependencies changed `system/system/bin/keystore_cli_v2`: +android.system.keystore2-V4-ndk.so; -android.system.keystore2-V3-ndk.so
- Dependencies changed `system/system/bin/lmkd`: +libbase.so,libmemevents.so
- Dependencies changed `system/system/bin/logcat`: +libprotobuf-cpp-lite.so,libutils.so
- Dependencies changed `system/system/bin/lpdumpd`: +android.hardware.boot-V1-ndk.so,android.hardware.boot@1.0.so,android.hardware.boot@1.1.so,libboot_control_client.so,libfs_mgr_binder.so,libprotobuf-cpp-lite.so,libsnapshot.so
- Dependencies changed `system/system/bin/mkfs.erofs`: +libbase.so,libcutils.so,libext2_uuid.so,liblog.so,liblz4.so,libselinux.so
- Dependencies changed `system/system/bin/ndc`: +netd_aidl_interface-V15-cpp.so; -netd_aidl_interface-V13-cpp.so
- Dependencies changed `system/system/bin/netd`: +netd_aidl_interface-V15-cpp.so; -libmdnssd.so,netd_aidl_interface-V13-cpp.so
- Dependencies changed `system/system/bin/odsign`: +libstatspull.so,libstatssocket.so
- Dependencies changed `system/system/bin/otapreopt_chroot`: +libvintf.so
- Dependencies changed `system/system/bin/perfetto`: -libcutils.so,libz.so
- Dependencies changed `system/system/bin/simpleperf`: +libz.so; -libLLVM_android.so
- Dependencies changed `system/system/bin/sload_f2fs`: +libc++.so
- Dependencies changed `system/system/bin/snapshotctl`: +libsnapshot.so
- Dependencies changed `system/system/bin/storaged`: +android.hardware.health-V3-ndk.so; -android.hardware.health-V2-ndk.so
- Dependencies changed `system/system/bin/surfaceflinger`: +android.hardware.graphics.composer3-V3-ndk.so,android.hardware.power-V5-ndk.so,libaconfig_storage_read_api_cc.so,libfolme.so,libmstylus.so,libtimestats_atoms_proto.so,vendor.mediatek.framework.mtksf_ext-V4-ndk.so; -android.frameworks.displayservice@1.0.so,android.hardware.graphics.composer3-V2-ndk.so,android.hardware.power-V4-cpp.so,libdisplayservicehidl.so,libinput.so,liblayers_proto.so,libtimestats.so,vendor.mediatek.framework.mtksf_ext-V3-ndk.so
- Dependencies changed `system/system/bin/update_engine`: +libupdate_engine_stable-V2-cpp.so; -libupdate_engine_stable-V1-cpp.so
- Dependencies changed `system/system/bin/vold`: +android.system.keystore2-V4-ndk.so; -android.hardware.health.storage-V1-ndk.so,android.hardware.health.storage@1.0.so,android.security.maintenance-ndk.so,android.system.keystore2-V3-ndk.so,libdiskconfig.so,libkeyutils.so
- Dependencies changed `system/system/bin/wificond`: +android.system.keystore2-V4-ndk.so; -android.hardware.net.nlinterceptor-V1-ndk.so,android.security.legacykeystore-ndk.so,android.system.keystore2-V3-ndk.so,android.system.wifi.keystore@1.0.so
- Dependencies changed `system/system/lib64/aaudio-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/android.hardware.graphics.allocator-V2-ndk.so`: +android.hardware.graphics.common-V5-ndk.so; -android.hardware.graphics.common-V4-ndk.so
- Dependencies changed `system/system/lib64/audioclient-types-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/audioflinger-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/audiopolicy-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so,audio-permission-aidl-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/audiopolicy-types-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so,framework-permission-aidl-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/av-types-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/effect-aidl-cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaaudio_internal.so`: +android.media.audio.common.types-V5-cpp.so,com.android.media.aaudio-aconfig-cc.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libandroid.so`: +android.hardware.power-V5-ndk.so,android.os.flags-aconfig-cc.so,libbinder_ndk.so,libfmq.so; -android.hardware.power-V4-ndk.so
- Dependencies changed `system/system/lib64/libandroid_log_sys.dylib.so`: -libstd.dylib.so
- Dependencies changed `system/system/lib64/libandroid_runtime.so`: +android.database.sqlite-aconfig-cc.so,android.media.audio.common.types-V5-cpp.so,android.media.audiopolicy-aconfig-cc.so,libbinderdebug.so,libperfetto_c.so,libtracing_perfetto.so; -android.media.audio.common.types-V2-cpp.so,libunwindstack.so,libvintf.so
- Dependencies changed `system/system/lib64/libandroid_servers.so`: +android.hardware.graphics.common-V5-ndk.so,android.hardware.power-V5-ndk.so,android.hardware.thermal-V2-ndk.so,android.hardware.tv.input-V2-ndk.so,libmemevents.so,libtimeinstate.so; -android.hardware.graphics.common-V4-ndk.so,android.hardware.graphics.mapper@4.0.so,android.hardware.power-V4-cpp.so,android.hardware.thermal-V1-ndk.so,android.hardware.tv.input-V1-ndk.so
- Dependencies changed `system/system/lib64/libartpalette-system.so`: +libdebugstore_cxx.so
- Dependencies changed `system/system/lib64/libaudio_aidl_conversion_common_cpp.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudio_aidl_conversion_common_ndk.so`: +android.hardware.audio.common-V3-ndk.so,android.media.audio.common.types-V5-ndk.so; -android.hardware.audio.common-V2-ndk.so,android.media.audio.common.types-V2-ndk.so,framework-permission-aidl-cpp.so,libbinder.so,libshmemcompat.so,shared-file-region-aidl-cpp.so
- Dependencies changed `system/system/lib64/libaudio_aidl_conversion_common_ndk_cpp.so`: +android.media.audio.common.types-V5-cpp.so,android.media.audio.common.types-V5-ndk.so; -android.media.audio.common.types-V2-cpp.so,android.media.audio.common.types-V2-ndk.so
- Dependencies changed `system/system/lib64/libaudio_aidl_conversion_core_ndk.so`: +android.hardware.audio.common-V3-ndk.so,android.hardware.audio.core-V2-ndk.so,android.media.audio.common.types-V5-ndk.so; -android.hardware.audio.common-V2-ndk.so,android.hardware.audio.core-V1-ndk.so,android.media.audio.common.types-V2-ndk.so,framework-permission-aidl-cpp.so,libbinder.so,libshmemcompat.so,shared-file-region-aidl-cpp.so
- Dependencies changed `system/system/lib64/libaudio_aidl_conversion_effect_ndk.so`: +android.hardware.audio.common-V3-ndk.so,android.hardware.audio.effect-V2-ndk.so,android.media.audio.common.types-V5-ndk.so; -android.hardware.audio.common-V2-ndk.so,android.hardware.audio.effect-V1-ndk.so,android.media.audio.common.types-V2-ndk.so,framework-permission-aidl-cpp.so,libbinder.so,libshmemcompat.so,shared-file-region-aidl-cpp.so
- Dependencies changed `system/system/lib64/libaudioclient.so`: +android.media.audio.common.types-V5-cpp.so,android.media.audiopolicy-aconfig-cc.so,com.android.media.audioclient-aconfig-cc.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudioclient_aidl_conversion.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudioflinger.so`: +android.hardware.audio.core.sounddose-V2-ndk.so,android.media.audio.common.types-V5-cpp.so,com.android.media.audio-aconfig-cc.so,libaudioflinger_datapath.so,libaudioflinger_fastpath.so,libaudioflinger_utils.so,libmis_audioled.so,libmtkaudio_utils.so,libprocessgroup.so,vendor.dolby_3_8_5.hardware.dms@2.0.so; -android.hardware.audio.core.sounddose-V1-ndk.so,android.media.audio.common.types-V2-cpp.so,libaudiospdif.so,libmedialogservice.so,vendor.dolby.hardware.dms@2.0.so
- Dependencies changed `system/system/lib64/libaudiofoundation.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudiohal@5.0.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudiohal@6.0.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudiohal@7.0.so`: +android.media.audio.common.types-V5-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudiohal@7.1.so`: +android.hardware.audio.core.sounddose-V2-ndk.so,android.hardware.audio.sounddose-V2-ndk.so,android.media.audio.common.types-V5-cpp.so; -android.hardware.audio.core.sounddose-V1-ndk.so,android.hardware.audio.sounddose-V1-ndk.so,android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudiohal@aidl.so`: +android.hardware.audio.common-V3-ndk.so,android.hardware.audio.core-V2-ndk.so,android.hardware.audio.core.sounddose-V2-ndk.so,android.hardware.audio.effect-V2-ndk.so,android.hardware.common-V2-ndk.so,android.hardware.common.fmq-V1-ndk.so,android.media.audio.common.types-V5-cpp.so,android.media.audio.common.types-V5-ndk.so,av-audio-types-aidl-V1-ndk.so; -android.hardware.audio.common-V2-ndk.so,android.hardware.audio.core-V1-ndk.so,android.hardware.audio.core.sounddose-V1-ndk.so,android.hardware.audio.effect-V1-ndk.so,android.media.audio.common.types-V2-cpp.so,android.media.audio.common.types-V2-ndk.so
- Dependencies changed `system/system/lib64/libaudiopolicy.so`: +android.media.audio.common.types-V5-cpp.so,framework-permission-aidl-cpp.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudiopolicyengineconfigurable.so`: +libaconfig_storage_read_api_cc.so,libaudio_aidl_conversion_common_cpp.so,libaudiopolicycomponents.so
- Dependencies changed `system/system/lib64/libaudiopolicyenginedefault.so`: +com.android.media.audioserver-aconfig-cc.so,libaconfig_storage_read_api_cc.so,libaudio_aidl_conversion_common_cpp.so,libaudiopolicycomponents.so
- Dependencies changed `system/system/lib64/libaudiopolicymanagerdefault.so`: +android.media.audio.common.types-V5-cpp.so,android.media.audiopolicy-aconfig-cc.so,com.android.media.audio-aconfig-cc.so,com.android.media.audioserver-aconfig-cc.so,libaudiopolicycomponents.so,libaudiopolicyconfigxml_mtk.so; -android.media.audio.common.types-V2-cpp.so
- Dependencies changed `system/system/lib64/libaudioutils.so`: +libaconfig_storage_read_api_cc.so,server_configurable_flags.so
- Dependencies changed `system/system/lib64/libbinder.so`: +libapexsupport.so,libvndksupport.so
- Dependencies changed `system/system/lib64/libbinder_rpc_unstable.so`: -libcutils_sockets.so
- Dependencies changed `system/system/lib64/libbinderwrapper.so`: -libchrome.so
- Dependencies changed `system/system/lib64/libcamera2ndk.so`: +android.companion.virtual.virtualdevice_aidl-cpp.so,android.companion.virtualdevice.flags-aconfig-cc.so
- Dependencies changed `system/system/lib64/libcamera_client.so`: +camera_platform_flags_c_lib.so
- Dependencies changed `system/system/lib64/libcfg_if.dylib.so`: -libstd.dylib.so
- Dependencies changed `system/system/lib64/libcodec2_client.so`: +android.hardware.media.bufferpool2-V2-ndk.so,android.hardware.media.c2-V1-ndk.so,libaconfig_storage_read_api_cc.so,libcodec2_aidl_client.so,libcodec2_hal_common.so,libnativewindow.so,libstagefright_aidl_bufferpool2.so,server_configurable_flags.so
- Dependencies changed `system/system/lib64/libcodec2_hidl_client@1.0.so`: +libcodec2_hal_common.so
- Dependencies changed `system/system/lib64/libcodec2_vndk.so`: +android.hardware.media.bufferpool2-V2-ndk.so,android.hardware.media.c2-V1-ndk.so,libaconfig_storage_read_api_cc.so,server_configurable_flags.so; -android.hardware.media.bufferpool2-V1-ndk.so
- Dependencies changed `system/system/lib64/libcppcose_rkp.so`: +libcppbor.so; -libcppbor_external.so
- Dependencies changed `system/system/lib64/libgralloctypes.so`: +android.hardware.graphics.common-V5-ndk.so; -android.hardware.graphics.common-V4-ndk.so
- Dependencies changed `system/system/lib64/libgui.so`: +android.hardware.graphics.common-V5-ndk.so; -android.hardware.graphics.common-V4-ndk.so,libvndksupport.so
- Dependencies changed `system/system/lib64/libhwui.so`: +aconfig_text_flags_c_lib.so,android.hardware.graphics.common-V5-ndk.so,android.hardware.graphics.composer3-V3-ndk.so,libaconfig_storage_read_api_cc.so,libharfbuzz_subset.so,server_configurable_flags.so; -android.hardware.graphics.common-V4-ndk.so,android.hardware.graphics.composer3-V2-ndk.so
- ... and 111 more dependency changes in diff JSON

</details>

### Partition Filesystem Summary

| Partition | Added | Removed | Modified | Unchanged | Derived Folded |
|---|---:|---:|---:|---:|---:|
| `mi_ext` | 127 | 3 | 26 | 114 | 0 |
| `odm` | 10 | 0 | 165 | 888 | 0 |
| `odm_dlkm` | 0 | 0 | 1 | 4 | 0 |
| `product` | 178 | 287 | 351 | 1158 | 160 |
| `system` | 1234 | 282 | 1613 | 1163 | 1008 |
| `system_dlkm` | 0 | 0 | 1 | 70 | 0 |
| `system_ext` | 796 | 78 | 768 | 824 | 489 |
| `vendor` | 22 | 7 | 213 | 5804 | 0 |
| `vendor_dlkm` | 1 | 0 | 242 | 7 | 0 |

> Note: 29 diff hunk/table section(s) were truncated in Markdown/JSON (`boot_ramdisk:vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts, boot_ramdisk:vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts, kernel_modules:changed_md_list, vintf:hals_md_list, init_and_fstab:system/system/etc/init/atrace.rc, init_and_fstab:system/system/etc/init/hw/init.rc, init_and_fstab:system/system/etc/init/perfetto.rc, init_and_fstab:system_ext/etc/init/hypsys_system.rc`, ...).
