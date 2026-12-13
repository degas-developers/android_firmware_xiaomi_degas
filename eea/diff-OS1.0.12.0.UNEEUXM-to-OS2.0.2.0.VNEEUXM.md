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
- ... and 17 more modified init/fstab files in diff JSON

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
<summary>Native ELF binaries & shared libraries (+1048 / -129 / 191 DT_NEEDED changed, 948 symbol ABI changed, 361 rebuilt)</summary>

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
- Symbols changed `system_ext/lib64/libtflite_mtk.mtk.so`: -exports (3874): `Java_com_mediatek_neuropilot_1U_InterpreterFactoryImpl_nativeRuntimeVersion`, `Java_com_mediatek_neuropilot_1U_InterpreterFactoryImpl_nativeSchemaVersion`, `Java_com_mediatek_neuropilot_1U_NativeInterpreterWrapperExperimental_resetVariableTensors`, `Java_com_mediatek_neuropilot_1U_NativeInterpreterWrapper_allocateTensors`, `Java_com_mediatek_neuropilot_1U_NativeInterpreterWrapper_allowBufferHandleOutput`, `Java_com_mediatek_neuropilot_1U_NativeInterpreterWrapper_allowFp16PrecisionForFp32`, `Java_com_mediatek_neuropilot_1U_NativeInterpreterWrapper_createCancellationFlag`, `Java_com_mediatek_neuropilot_1U_NativeInterpreterWrapper_createErrorReporter` (+3866 more in diff JSON); +imports (161): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNKSt9exception4whatEv`, `_ZNSt11logic_errorC2EPKc` (+153 more in diff JSON); +exports (1403): `AbslInternalMutexYield_lts_20230125`, `AbslInternalPerThreadSemPost_lts_20230125`, `AbslInternalPerThreadSemWait_lts_20230125`, `AbslInternalSleepFor_lts_20230125`, `AbslInternalSpinLockDelay_lts_20230125`, `AbslInternalSpinLockWake_lts_20230125`, `AddGradientOps`, `AddPerceptionOps` (+1395 more in diff JSON); -imports (108): `_Unwind_DeleteException`, `_Unwind_GetIP`, `_Unwind_GetLanguageSpecificData`, `_Unwind_GetRegionStart`, `_Unwind_RaiseException`, `_Unwind_SetGR`, `_Unwind_SetIP`, `__assert2` (+100 more in diff JSON)
- Symbols changed `system_ext/lib64/libtflite_mtk.so`: -exports (3795): `_ZGVN3fmt2v76detail10basic_dataIvE32dragonbox_pow10_significands_128E`, `_ZN10MappedFile6FromFdEilmi`, `_ZN10__cxxabiv119__getExceptionClassEPK17_Unwind_Exception`, `_ZN10__cxxabiv119__setExceptionClassEP17_Unwind_Exceptionm`, `_ZN10__cxxabiv121__isOurExceptionClassEPK17_Unwind_Exception`, `_ZN11flatbuffers10CodeWriter11AppendIdentERNSt3__118basic_stringstreamIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN11flatbuffers10CodeWriterpLENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN11flatbuffers10CopyInlineERNS_17FlatBufferBuilderERKN10reflection5FieldERKNS_5TableEmm` (+3787 more in diff JSON); +imports (161): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__16locale9use_facetERNS0_2idE`, `_ZNKSt3__18ios_base6getlocEv`, `_ZNKSt9exception4whatEv`, `_ZNSt11logic_errorC2EPKc` (+153 more in diff JSON); +exports (1388): `AbslInternalMutexYield_lts_20230125`, `AbslInternalPerThreadSemPost_lts_20230125`, `AbslInternalPerThreadSemWait_lts_20230125`, `AbslInternalSleepFor_lts_20230125`, `AbslInternalSpinLockDelay_lts_20230125`, `AbslInternalSpinLockWake_lts_20230125`, `AddGradientOps`, `AddPerceptionOps` (+1380 more in diff JSON); -imports (108): `_Unwind_DeleteException`, `_Unwind_GetIP`, `_Unwind_GetLanguageSpecificData`, `_Unwind_GetRegionStart`, `_Unwind_RaiseException`, `_Unwind_SetGR`, `_Unwind_SetIP`, `__assert2` (+100 more in diff JSON)
- Symbols changed `system/system/lib64/libstd.dylib.so`: -exports (2230): `_RNvCsjhy8uZQdWLM_14rustc_demangle12try_demangle`, `_RNvCsjhy8uZQdWLM_14rustc_demangle8demangle`, `_RNvMCsjhy8uZQdWLM_14rustc_demangleNtB2_8Demangle6as_str`, `_RNvMNtCs8xvLbLjarzi_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCs8xvLbLjarzi_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtCse8HI3UYfCwz_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCse8HI3UYfCwz_5alloc6stringNtB2_6String11try_reserve`, `_RNvMNtCse8HI3UYfCwz_5alloc6stringNtB2_6String12insert_bytes` (+2222 more in diff JSON); +imports (3): `__stack_chk_fail`, `preadv`, `pwritev`; +exports (1290): `_RNvCs9TLMAgDqO47_14rustc_demangle12try_demangle`, `_RNvCs9TLMAgDqO47_14rustc_demangle8demangle`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String10from_utf16`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String11try_reserve`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12from_utf16be`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12from_utf16le`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12insert_bytes`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String14into_raw_parts` (+1282 more in diff JSON); -imports (2): `getuid`, `memchr`
- Symbols changed `system/system/lib64/libLLVM_android.so`: -exports (1893): `_ZN4llvm10WriteGraphINS_11EdgeBundlesEEENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEERKT_RKNS_5TwineEbSE_`, `_ZN4llvm10WriteGraphIPKNS_8FunctionEEENSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEERKT_RKNS_5TwineEbSG_`, `_ZN4llvm10WriteGraphIPKNS_8FunctionEEERNS_11raw_ostreamES5_RKT_bRKNS_5TwineE`, `_ZN4llvm10WriteGraphIPNS_10RegionInfoEEENSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEERKT_RKNS_5TwineEbSF_`, `_ZN4llvm10WriteGraphIPNS_13DominatorTreeEEENSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEERKT_RKNS_5TwineEbSF_`, `_ZN4llvm10WriteGraphIPNS_13DominatorTreeEEERNS_11raw_ostreamES4_RKT_bRKNS_5TwineE`, `_ZN4llvm10WriteGraphIPNS_17PostDominatorTreeEEENSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEERKT_RKNS_5TwineEbSF_`, `_ZN4llvm10WriteGraphIPNS_17PostDominatorTreeEEERNS_11raw_ostreamES4_RKT_bRKNS_5TwineE` (+1885 more in diff JSON); +imports (23): `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC2ERKS5_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC2ERKS5_mmRKS4_`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__122__libcpp_verbose_abortEPKcz` (+15 more in diff JSON); +exports (19): `_ZTVN4llvm12ConstantExprE`, `_ZTVN4llvm24RuntimeDyldMachOCRTPBaseINS_19RuntimeDyldMachOARMEEE`, `_ZTVN4llvm24RuntimeDyldMachOCRTPBaseINS_20RuntimeDyldMachOI386EEE`, `_ZTVN4llvm24RuntimeDyldMachOCRTPBaseINS_22RuntimeDyldMachOX86_64EEE`, `_ZTVN4llvm24RuntimeDyldMachOCRTPBaseINS_23RuntimeDyldMachOAArch64EEE`, `_ZTVN4llvm2cl15OptionValueCopyI14ReplaceExitValEE`, `_ZTVN4llvm2cl15OptionValueCopyI17LinkageNameOptionEE`, `_ZTVN4llvm2cl15OptionValueCopyI18AsmWriterVariantTyEE` (+11 more in diff JSON); -imports (32): `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_mmRKS4_`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEED0Ev`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEED1Ev` (+24 more in diff JSON)
- Symbols changed `system/system/bin/cameraserver`: -exports (14): `_ZGVN4aidl7android8hardware6camera6device13ICameraDevice4hashE`, `_ZGVN4aidl7android8hardware6camera6device20ICameraDeviceSession4hashE`, `_ZGVN4aidl7android8hardware6camera6device21ICameraDeviceCallback4hashE`, `_ZGVN4aidl7android8hardware6camera6device21ICameraOfflineSession4hashE`, `_ZGVN4aidl7android8hardware6camera6device23ICameraInjectionSession4hashE`, `_ZGVN4aidl7android8hardware6camera8provider15ICameraProvider4hashE`, `_ZGVN4aidl7android8hardware6camera8provider23ICameraProviderCallback4hashE`, `_ZN4aidl7android8hardware6camera6device13ICameraDevice4hashE` (+6 more in diff JSON); +imports (1352): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_DeathRecipient_delete`, `AIBinder_DeathRecipient_new`, `AIBinder_DeathRecipient_setOnUnlinked`, `AIBinder_Weak_delete` (+1344 more in diff JSON); +exports (55): `_ZN7android10makeToAidlEPK13native_handle`, `_ZN7android11dupFromAidlERKN4aidl7android8hardware6common12NativeHandleE`, `_ZN7android12makeFromAidlERKN4aidl7android8hardware6common12NativeHandleE`, `_ZN7android19IProcessInfoService10descriptorE`, `_ZN7android19IProcessInfoService11asInterfaceERKNS_2spINS_7IBinderEEE`, `_ZN7android19IProcessInfoService12default_implE`, `_ZN7android19IProcessInfoService14getDefaultImplEv`, `_ZN7android19IProcessInfoService14setDefaultImplENS_2spIS0_EE` (+47 more in diff JSON); -imports (1): `_ZN7android13CameraService11instantiateEv`
- Symbols changed `system/system/bin/audioserver`: -exports (1): `_ZN7android13IAudioFlinger20DEFAULT_SERVICE_NAMEE`; +imports (1208): `AIBinder_decStrong`, `_Z21AAudio_isFlushAllowedi`, `_Z25AAudio_isChannelIndexMaskj`, `_Z28AAudio_computeAudioFlagsMaskiib20audio_output_flags_t`, `_Z28AAudio_getChannelMaskForOpenjib`, `_Z29AAudioConvert_usageToInternali`, `_Z32AAudioConvert_channelMaskToCountj`, `_Z35AAudioConvert_androidToAAudioResulti` (+1200 more in diff JSON); +exports (252): `_ZN3com7android5media10permission27INativePermissionController11asInterfaceERKN7android2spINS4_7IBinderEEE`, `_ZN7android10NBAIO_Port9negotiateEPKNS_12NBAIO_FormatEmPS1_Rm`, `_ZN7android10NBAIO_Sink8writeViaEPFlPvS1_mEmS1_m`, `_ZN7android10PipeReader15availableToReadEv`, `_ZN7android10PipeReader4readEPvm`, `_ZN7android10PipeReader5flushEv`, `_ZN7android10PipeReaderC1ERNS_4PipeE`, `_ZN7android10PipeReaderC2ERNS_4PipeE` (+244 more in diff JSON); -imports (3): `_ZN7android12AudioFlingerC1Ev`, `_ZN7android13AAudioServiceC1Ev`, `_ZN7android18AudioPolicyServiceC1Ev`
- Symbols changed `system/system/lib64/libtokio.dylib.so`: -exports (900): `_RNvMNtNtCshemPDmSbnkF_5tokio2fs11dir_builderNtB2_10DirBuilder3new`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs11dir_builderNtB2_10DirBuilder9recursive`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs12open_optionsNtB2_11OpenOptions10create_new`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs12open_optionsNtB2_11OpenOptions3new`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs12open_optionsNtB2_11OpenOptions4read`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs12open_optionsNtB2_11OpenOptions5write`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs12open_optionsNtB2_11OpenOptions6append`, `_RNvMNtNtCshemPDmSbnkF_5tokio2fs12open_optionsNtB2_11OpenOptions6create` (+892 more in diff JSON); +imports (256): `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvCsklRlR6sUZDQ_8num_cpus12get_num_cpus`, `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll3new`, `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll4poll`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker3new`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker4wake`, `_RNvMNtCs45aivLgbOjg_3mio8interestNtB2_8Interest3add` (+248 more in diff JSON); +exports (598): `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs4fileNtB2_4File12try_into_std`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs4fileNtB2_4File8from_std`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs8read_dirNtB2_7ReadDir10next_chunk`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs8read_dirNtB2_7ReadDir15poll_next_entry`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready11is_priority`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready11is_readable`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready11is_writable`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2io5readyNtB2_5Ready14is_read_closed` (+590 more in diff JSON); -imports (339): `_RNvCs6zsY9CCPSBC_8num_cpus12get_num_cpus`, `_RNvCsETvxfMww66_3log17___private_api_log`, `_RNvCsETvxfMww66_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs8xvLbLjarzi_9hashbrown3rawNtB2_11Fallibility17capacity_overflow`, `_RNvMNtCs8xvLbLjarzi_9hashbrown3rawNtB2_11Fallibility9alloc_err`, `_RNvMNtCsgEvhZdlx7kS_3std4timeNtB2_7Instant11checked_add`, `_RNvMNtCsgEvhZdlx7kS_3std4timeNtB2_7Instant11checked_sub`, `_RNvMNtCsgEvhZdlx7kS_3std4timeNtB2_7Instant22checked_duration_since` (+331 more in diff JSON)
- Symbols changed `system/system/lib64/libnix.dylib.so`: -exports (978): `_RNvMNtCs2nmKNihwHz_3nix3dirNtB2_3Dir4iter`, `_RNvMNtCs2nmKNihwHz_3nix3dirNtB2_3Dir7from_fd`, `_RNvMNtCs2nmKNihwHz_3nix4pollNtB2_6PollFd10set_events`, `_RNvMNtCs2nmKNihwHz_3nix4pollNtB2_6PollFd3all`, `_RNvMNtCs2nmKNihwHz_3nix4pollNtB2_6PollFd3any`, `_RNvMNtCs2nmKNihwHz_3nix4pollNtB2_6PollFd3new`, `_RNvMNtCs2nmKNihwHz_3nix4pollNtB2_6PollFd6events`, `_RNvMNtCs2nmKNihwHz_3nix4pollNtB2_6PollFd7revents` (+970 more in diff JSON); +imports (84): `_RNvMNtCsbEj9qdI97k2_4core4charNtB2_13EscapeUnicode3new`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs3_NtCsbEj9qdI97k2_4core4charNtB5_13EscapeDefault9backslash`, `_RNvMs3_NtCsbEj9qdI97k2_4core4charNtB5_13EscapeDefault9printable`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish` (+76 more in diff JSON); +exports (687): `_RNvMNtCsk4rqgn18eM5_3nix12poll_timeoutNtB2_11PollTimeout8duration`, `_RNvMNtCsk4rqgn18eM5_3nix12poll_timeoutNtB2_11PollTimeout9as_millis`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd3all`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd3any`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd6events`, `_RNvMNtCsk4rqgn18eM5_3nix4pollNtB2_6PollFd7revents`, `_RNvMNtCsk4rqgn18eM5_3nix4timeNtB2_7ClockId16pid_cpu_clock_id`, `_RNvMNtCsk4rqgn18eM5_3nix4timeNtB2_7ClockId3now` (+679 more in diff JSON); -imports (181): `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV62ip`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV63new`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV64port`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV68flowinfo`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV68scope_id`, `_RNvMs1_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_9DebugList5entry` (+173 more in diff JSON)
- Symbols changed `system_ext/lib64/libmiinputflinger.so`: -exports (815): `_ZGVZNK7android21MultiTouchInputMapper29shouldSimulateStylusWithTouchEvE26SIMULATE_STYLUS_WITH_TOUCH`, `_ZN7android10dumpVectorIbEENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_6vectorIT_NS5_IS9_EEEE`, `_ZN7android10dumpVectorIdEENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_6vectorIT_NS5_IS9_EEEE`, `_ZN7android10dumpVectorIiEENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_6vectorIT_NS5_IS9_EEEE`, `_ZN7android11InputDevice10setEnabledEbl`, `_ZN7android11InputDevice17addEventHubDeviceEiRKNS_24InputReaderConfigurationE`, `_ZN7android11InputReader11ContextImpl11fadePointerEv`, `_ZN7android11InputReader11ContextImpl20getPointerControllerEi` (+807 more in diff JSON); +imports (104): `ABitmap_acquireRef`, `ABitmap_copy`, `ABitmap_releaseRef`, `AStatsManager_clearPullAtomCallback`, `AStatsManager_setPullAtomCallback`, `_ZN3com7android5input5flags9provider_E`, `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN4rust10cxxbridge13BoxIN7android5input18keyboardClassifier18KeyboardClassifierEE4dropEv` (+96 more in diff JSON); +exports (435): `_ZN7android11InputDevice15setKeyboardTypeENS_12KeyboardTypeE`, `_ZN7android11InputDevice17addEventHubDeviceEliRKNS_24InputReaderConfigurationE`, `_ZN7android11InputDevice17configureInternalElRKNS_24InputReaderConfigurationENS_3ftl5FlagsINS1_6ChangeEEEb`, `_ZN7android11InputDevice17updateEnableStateElRKNS_24InputReaderConfigurationEb`, `_ZN7android11InputReader11ContextImpl21getKeyboardClassifierEv`, `_ZN7android11InputReader11ContextImpl23getLastKeyDownTimestampEv`, `_ZN7android11InputReader11ContextImpl23setLastKeyDownTimestampEl`, `_ZN7android11InputReader11ContextImpl24isPreventingTouchpadTapsEv` (+427 more in diff JSON); -imports (136): `_ZN3fmt2v76detail7vformatENS0_17basic_string_viewIcEENS0_11format_argsE`, `_ZN7android11MotionEvent10initializeEiijiNSt3__15arrayIhLm32EEEiiiiiiNS_20MotionClassificationERKNS_2ui9TransformEffffS8_llmPKNS_17PointerPropertiesEPKNS_13PointerCoordsE`, `_ZN7android13NotifyKeyArgsC1Eillijijiiiiil`, `_ZN7android14transformAngleERKNS_2ui9TransformEf`, `_ZN7android15InputDeviceInfo10initializeEiiiRKNS_21InputDeviceIdentifierERKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEEbbi`, `_ZN7android15VelocityControl13getParametersEv`, `_ZN7android15VelocityControl13setParametersERKNS_25VelocityControlParametersE`, `_ZN7android15VelocityControlC1Ev` (+128 more in diff JSON)
- Symbols changed `system_ext/lib64/liboemnetdimpl.so`: -exports (810): `_ZN19BandwidthController14setSharedAlertEl`, `_ZN19BandwidthController17removeSharedAlertEv`, `_ZN19BandwidthController23disableBandwidthControlEv`, `_ZN20MiuiSlmBpfController16setMiuiSlmBpfUidEi`, `_ZN20MiuiSlmBpfController18writeMiuiSlmBpfUidEi`, `_ZN20MiuiSlmBpfController21getMiuiSlmVoipUdpPortEi`, `_ZN20MiuiSlmBpfController24getMiuiSlmVoipUdpAddressEi`, `_ZN20MiuiSlmBpfController31getMiuiSlmVoipUdpAddressAndPortEii` (+802 more in diff JSON); +imports (22): `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN7android4base23MakeResultErrorWithCodeEONSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS0_5ErrnoE`, `_ZN7android6binder2os11trace_beginEmPKc`, `_ZN7android6binder2os9trace_endEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__113random_deviceC2ERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZNSt3__122__libcpp_verbose_abortEPKcz` (+14 more in diff JSON); +exports (24): `_ZGVN7android3net29INetdUnsolicitedEventListener4HASHE`, `_ZGVN7android3net5INetd4HASHE`, `_ZGVN7android3net7metrics18INetdEventListener4HASHE`, `_ZN17TrafficControllerD1Ev`, `_ZN17TrafficControllerD2Ev`, `_ZN22MiuiBpfStatsController16bpfGetShareStatsEP10StatsValue`, `_ZN7android3net29INetdUnsolicitedEventListener4HASHE`, `_ZN7android3net5INetd4HASHE` (+16 more in diff JSON); -imports (80): `_ZN3fmt2v76detail7vformatENS0_17basic_string_viewIcEENS0_11format_argsE`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5rfindEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv` (+72 more in diff JSON)
- Symbols changed `system/system/lib64/libandroid_runtime.so`: -exports (611): `_Z10SkStrSplitPKcS0_14SkStrSplitModeP8SkTArrayI8SkStringLb1EE`, `_Z16getDngActiveSizeRKN7android14CameraMetadataERjS3_P7_JNIEnv`, `_Z16getMetadataEntryPKcS0_RKN7android14CameraMetadataE`, `_ZGVZNK11unwindstack12SharedStringcvRKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEvE5empty`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E14ResetIterationEv`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E4NextEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E8AddToMapENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E14ResetIterationEv` (+603 more in diff JSON); +imports (218): `AHardwareBuffer_isCompressTypeValid`, `AIBinder_decStrong`, `AIBinder_fromJavaBinder`, `AIBinder_toJavaBinder`, `PerfettoDsImplCreate`, `PerfettoDsImplGetCustomTls`, `PerfettoDsImplGetIncrementalState`, `PerfettoDsImplGetInstanceLocked` (+210 more in diff JSON); +exports (166): `AStatsEvent_writeStringArray`, `_Z10SkStrSplitPKcS0_14SkStrSplitModePN12skia_private6TArrayI8SkStringLb1EEE`, `_Z14sk_malloc_sizePvm`, `_Z34nativeAudioConfigToJavaAudioFormatP7_JNIEnvPK12audio_configPP8_jobjectb`, `_Z35android_os_Process_sendSignalThrowsP7_JNIEnvP8_jobjectii`, `_Z37android_os_Process_sendTgSignalThrowsP7_JNIEnvP8_jobjectiii`, `_Z40android_os_Process_getProcessCpusetGroupP7_JNIEnvP8_jobjecti`, `_ZN10SkRectPriv16QuadContainsRectERK5SkM44RK6SkRectS5_f` (+158 more in diff JSON); -imports (136): `_ZN7android10AudioTrackC1ERKNS_7content22AttributionSourceStateE`, `_ZN7android10CameraBaseINS_6CameraENS_12CameraTraitsIS1_EEE13getCameraInfoEibPNS_8hardware10CameraInfoE`, `_ZN7android10CameraBaseINS_6CameraENS_12CameraTraitsIS1_EEE18getNumberOfCamerasEv`, `_ZN7android11GraphicsEnv12setAngleInfoENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES7_S7_NS1_6vectorIS7_NS5_IS7_EEEE`, `_ZN7android11GraphicsEnv13setLayerPathsEPNS_21NativeLoaderNamespaceENSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE`, `_ZN7android11GraphicsEnv14setDebugLayersENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android11GraphicsEnv14shouldUseAngleENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android11GraphicsEnv18setDebugLayersGLESENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE` (+128 more in diff JSON)
- Symbols changed `system/system/lib64/liblayers_proto.so`: -exports (767): `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger10BlurRegionEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger10ColorProtoEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger10LayerProtoEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger11LayersProtoEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger11RegionProtoEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger12DisplayProtoEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger13PositionProtoEJEEEPT_PS1_DpOT0_`, `_ZN6google8protobuf5Arena18CreateMaybeMessageIN7android14surfaceflinger14FloatRectProtoEJEEEPT_PS1_DpOT0_` (+759 more in diff JSON); +imports (23): `_ZN6google8protobuf13RepeatedFieldIdE7ReserveEi`, `_ZN6google8protobuf13RepeatedFieldIdED1Ev`, `_ZN6google8protobuf13RepeatedFieldIlE7ReserveEi`, `_ZN6google8protobuf13RepeatedFieldIlED1Ev`, `_ZN6google8protobuf16RepeatedPtrFieldINSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEED1Ev`, `_ZN6google8protobuf8internal11WriteVarintEjmPNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN6google8protobuf8internal12ExtensionSet10ParseFieldEmPKcPKNS0_11MessageLiteEPNS1_16InternalMetadataEPNS1_12ParseContextE`, `_ZN6google8protobuf8internal12ExtensionSet17RegisterExtensionEPKNS0_11MessageLiteEihbbPFPKcS7_PNS1_12ParseContextEE` (+15 more in diff JSON); +exports (10): `_ZN7android14surfaceflinger16LayerProtoParser12generateRectERKN8perfetto6protos9RectProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser13generateLayerERKN8perfetto6protos10LayerProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser14generateRegionERKN8perfetto6protos11RegionProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser17generateFloatRectERKN8perfetto6protos14FloatRectProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser17generateLayerListERKN8perfetto6protos11LayersProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser17generateLayerTreeERKN8perfetto6protos11LayersProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser17generateTransformERKN8perfetto6protos14TransformProtoE`, `_ZN7android14surfaceflinger16LayerProtoParser20generateActiveBufferERKN8perfetto6protos17ActiveBufferProtoE` (+2 more in diff JSON); -imports (37): `_ZN6google8protobuf13RepeatedFieldIfE3AddERKf`, `_ZN6google8protobuf13RepeatedFieldIfE7ReserveEi`, `_ZN6google8protobuf13RepeatedFieldIfED1Ev`, `_ZN6google8protobuf13RepeatedFieldIiE3AddERKi`, `_ZN6google8protobuf13RepeatedFieldIjE3AddERKj`, `_ZN6google8protobuf13RepeatedFieldIjE7ReserveEi`, `_ZN6google8protobuf13RepeatedFieldIjED1Ev`, `_ZN6google8protobuf13RepeatedFieldImE3AddERKm` (+29 more in diff JSON)
- Symbols changed `system/system/lib64/libaudiopolicymanagerdefault.so`: -exports (547): `_ZN7android10AudioPatchC1EPK11audio_patchj`, `_ZN7android10AudioPatchC2EPK11audio_patchj`, `_ZN7android10checkExactERKNS_2spINS_12AudioProfileEEEj20audio_channel_mask_t14audio_format_t`, `_ZN7android12DeviceVector12refreshTypesEv`, `_ZN7android12DeviceVector20refreshAudioProfilesEv`, `_ZN7android12DeviceVector20replaceDevicesByTypeE15audio_devices_tRKS0_`, `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_` (+539 more in diff JSON); +imports (174): `_ZN3com7android5media11audioserver9provider_E`, `_ZN7android10AudioPatchC1EPK11audio_patchj`, `_ZN7android12DeviceVector12refreshTypesEv`, `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_`, `_ZN7android12DeviceVector6removeERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector6removeERKS0_`, `_ZN7android14AudioParameter13keyReconfigLeE` (+166 more in diff JSON); +exports (25): `_ZN7android13EngineLibrary26createEngineUsingHalConfigERKNS_5media5audio6common20AudioHalEngineConfigE`, `_ZN7android18AudioPolicyManager13computeVolumeERNS_13IVolumeCurvesENS_12VolumeSourceEiRKNSt3__13setI15audio_devices_tNS4_4lessIS6_EENS4_9allocatorIS6_EEEEb`, `_ZN7android18AudioPolicyManager14setVoiceVolumeEiRNS_13IVolumeCurvesEbi`, `_ZN7android18AudioPolicyManager15checkCloseInputERKNS_2spINS_20AudioInputDescriptorEEE`, `_ZN7android18AudioPolicyManager15getInputForAttrEPK18audio_attributes_tPii15audio_session_tRKNS_7content22AttributionSourceStateEP17audio_config_base19audio_input_flags_tS4_PNS_20AudioPolicyInterface12input_type_tES4_Pj`, `_ZN7android18AudioPolicyManager15getInputProfileERKNS_2spINS_16DeviceDescriptorEEERjR14audio_format_tR20audio_channel_mask_tR19audio_input_flags_t`, `_ZN7android18AudioPolicyManager15updatePolicyMixERKNS_8AudioMixERKNSt3__16vectorINS_22AudioMixMatchCriterionENS4_9allocatorIS6_EEEE`, `_ZN7android18AudioPolicyManager16setOutputDevicesEPKcRKNS_2spINS_23SwAudioOutputDescriptorEEERKNS_12DeviceVectorEbiPibbb` (+17 more in diff JSON); -imports (113): `_ZN22AudioPolicyManagerStub18setInputClientInfoEjRKN7android2spINS0_22RecordClientDescriptorEEERKNS1_INS0_20AudioInputDescriptorEEE`, `_ZN22AudioPolicyManagerStub20getAppMaskByNameImplERKN7android8String16E`, `_ZN22AudioPolicyManagerStub25checkDeviceTypesToBitMaskENSt3__13setI15audio_devices_tNS0_4lessIS2_EENS0_9allocatorIS2_EEEERN7android18DefaultKeyedVectorIjiEE`, `_ZN7android10VectorImplaSERKS0_`, `_ZN7android12AudioProfile11setChannelsERKNSt3__13setI20audio_channel_mask_tNS1_4lessIS3_EENS1_9allocatorIS3_EEEE`, `_ZN7android12AudioProfile14setSampleRatesERKNSt3__13setIjNS1_4lessIjEENS1_9allocatorIjEEEE`, `_ZN7android12AudioProfileC1E14audio_format_t20audio_channel_mask_tj`, `_ZN7android12AudioProfileC1E14audio_format_tRKNSt3__13setI20audio_channel_mask_tNS2_4lessIS4_EENS2_9allocatorIS4_EEEERKNS3_IjNS5_IjEENS7_IjEEEE` (+105 more in diff JSON)
- Symbols changed `system/system/lib64/libinputflinger.so`: -exports (464): `_ZN7android11BnInterfaceINS_2os13IInputFlingerEE10onAsBinderEv`, `_ZN7android12InputManager18createInputChannelERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPNS_12InputChannelE`, `_ZN7android12InputManagerC1ERKNS_2spINS_26InputReaderPolicyInterfaceEEERNS_30InputDispatcherPolicyInterfaceE`, `_ZN7android12InputManagerC2ERKNS_2spINS_26InputReaderPolicyInterfaceEEERNS_30InputDispatcherPolicyInterfaceE`, `_ZN7android15inputdispatcher10Connection18findWaitQueueEntryEj`, `_ZN7android15inputdispatcher10ConnectionC1ERKNSt3__110shared_ptrINS_12InputChannelEEEbRKNS_11IdGeneratorE`, `_ZN7android15inputdispatcher10ConnectionC2ERKNSt3__110shared_ptrINS_12InputChannelEEEbRKNS_11IdGeneratorE`, `_ZN7android15inputdispatcher10EventEntry21releaseInjectionStateEv` (+456 more in diff JSON); +imports (191): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Weak_delete`, `AIBinder_Weak_new`, `AIBinder_Weak_promote`, `AIBinder_associateClass` (+183 more in diff JSON); +exports (1442): `_RNvCsbutWYW5xZKi_14android_logger9init_once`, `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log10set_logger`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtCs5vakhOaUPTK_10env_logger6filterNtB2_6Filter7matches`, `_RNvMNtCs70uucsmAq0R_5input14input_verifierNtB2_13InputVerifier12reset_device`, `_RNvMNtCs70uucsmAq0R_5input14input_verifierNtB2_13InputVerifier16process_movement` (+1434 more in diff JSON); -imports (44): `_ZN7android11MotionEvent10initializeEiijiNSt3__15arrayIhLm32EEEiiiiiiNS_20MotionClassificationERKNS_2ui9TransformEffffS8_llmPKNS_17PointerPropertiesEPKNS_13PointerCoordsE`, `_ZN7android11MotionEvent26calculateTransformedCoordsEjRKNS_2ui9TransformERKNS_13PointerCoordsE`, `_ZN7android13PointerCoords9transformERKNS_2ui9TransformE`, `_ZN7android14InputPublisher15publishKeyEventEjiiiiNSt3__15arrayIhLm32EEEiiiiiill`, `_ZN7android14InputPublisher18publishMotionEventEjiiiiNSt3__15arrayIhLm32EEEiiiiiiNS_20MotionClassificationERKNS_2ui9TransformEffffS8_llllljPKNS_17PointerPropertiesEPKNS_13PointerCoordsE`, `_ZN7android16NotifyMotionArgsC1ERKS0_`, `_ZN7android17PointerProperties8copyFromERKS0_`, `_ZN7android8KeyEvent10initializeEiijiNSt3__15arrayIhLm32EEEiiiiiill` (+36 more in diff JSON)
- Symbols changed `system/system/lib64/libinputreader.so`: -exports (519): `_ZGVZNK7android21MultiTouchInputMapper29shouldSimulateStylusWithTouchEvE26SIMULATE_STYLUS_WITH_TOUCH`, `_ZN7android10dumpVectorIbEENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_6vectorIT_NS5_IS9_EEEE`, `_ZN7android10dumpVectorIdEENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_6vectorIT_NS5_IS9_EEEE`, `_ZN7android10dumpVectorIiEENSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_6vectorIT_NS5_IS9_EEEE`, `_ZN7android11InputDevice10setEnabledEbl`, `_ZN7android11InputDevice17addEventHubDeviceEiRKNS_24InputReaderConfigurationE`, `_ZN7android11InputReader11ContextImpl11fadePointerEv`, `_ZN7android11InputReader11ContextImpl20getPointerControllerEi` (+511 more in diff JSON); +imports (62): `AStatsManager_clearPullAtomCallback`, `AStatsManager_setPullAtomCallback`, `_ZN3com7android5input5flags9provider_E`, `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN4rust10cxxbridge13BoxIN7android5input18keyboardClassifier18KeyboardClassifierEE4dropEv`, `_ZN7android13NotifyKeyArgsC1EillijNS_2ui16LogicalDisplayIdEjiiiiil`, `_ZN7android14sp_report_raceEv`, `_ZN7android14transformAngleERKNS_2ui9TransformEfb` (+54 more in diff JSON); +exports (237): `_ZN7android11InputDevice15setKeyboardTypeENS_12KeyboardTypeE`, `_ZN7android11InputDevice17addEventHubDeviceEliRKNS_24InputReaderConfigurationE`, `_ZN7android11InputDevice17configureInternalElRKNS_24InputReaderConfigurationENS_3ftl5FlagsINS1_6ChangeEEEb`, `_ZN7android11InputDevice17updateEnableStateElRKNS_24InputReaderConfigurationEb`, `_ZN7android11InputReader11ContextImpl21getKeyboardClassifierEv`, `_ZN7android11InputReader11ContextImpl23getLastKeyDownTimestampEv`, `_ZN7android11InputReader11ContextImpl23setLastKeyDownTimestampEl`, `_ZN7android11InputReader11ContextImpl24isPreventingTouchpadTapsEv` (+229 more in diff JSON); -imports (103): `_ZN3fmt2v76detail7vformatENS0_17basic_string_viewIcEENS0_11format_argsE`, `_ZN7android13NotifyKeyArgsC1Eillijijiiiiil`, `_ZN7android14transformAngleERKNS_2ui9TransformEf`, `_ZN7android15InputDeviceInfo10initializeEiiiRKNS_21InputDeviceIdentifierERKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEEbbi`, `_ZN7android15VelocityControl13getParametersEv`, `_ZN7android15VelocityControl13setParametersERKNS_25VelocityControlParametersE`, `_ZN7android15VelocityControlC1Ev`, `_ZN7android15VelocityTrackerD1Ev` (+95 more in diff JSON)
- Symbols changed `system/system/lib64/libclap.dylib.so`: -exports (392): `_RNvMNtNtCsfNI99E4pgEX_4clap4util2idNtB2_2Id6as_str`, `_RNvMNtNtCsfNI99E4pgEX_4clap5error4kindNtB2_9ErrorKind6as_str`, `_RNvMNtNtCsfNI99E4pgEX_4clap5error7contextNtB2_11ContextKind6as_str`, `_RNvMNtNtCsfNI99E4pgEX_4clap6output3fmtNtB2_9Colorizer12with_content`, `_RNvMNtNtCsfNI99E4pgEX_4clap6output3fmtNtB2_9Colorizer3new`, `_RNvMNtNtCsfNI99E4pgEX_4clap6output5usageNtB2_5Usage23create_usage_with_title`, `_RNvMNtNtCsfNI99E4pgEX_4clap6output5usageNtB2_5Usage3new`, `_RNvMNtNtCsfNI99E4pgEX_4clap7builder10styled_strNtB2_9StyledStr3new` (+384 more in diff JSON); +imports (118): `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs4next`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs4peek`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs4seek`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs9remaining`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String12insert_bytes`, `_RNvMNtCs7ZMMNrpTxEu_5alloc6stringNtB2_6String15from_utf8_lossy`, `_RNvMNtNtNtNtCsgTLuu8FROG9_3std3sys4sync5mutex5futexNtB2_5Mutex4wake` (+110 more in diff JSON); +exports (231): `_RNvMNtNtCsiLbyA6VWjN1_4clap6output3fmtNtB2_9Colorizer12with_content`, `_RNvMNtNtCsiLbyA6VWjN1_4clap6output5usageNtB2_5Usage23create_usage_with_title`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder3argNtB2_3Arg16trailing_var_arg`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder6os_strNtB2_5OsStr12to_os_string`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command10print_help`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command11render_help`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command12arg_internal`, `_RNvMNtNtCsiLbyA6VWjN1_4clap7builder7commandNtB2_7Command12debug_assert` (+223 more in diff JSON); -imports (132): `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs4next`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs4peek`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs4seek`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs6cursor`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs9remaining`, `_RNvMNtCse8HI3UYfCwz_5alloc6stringNtB2_6String12insert_bytes`, `_RNvMNtCse8HI3UYfCwz_5alloc6stringNtB2_6String15from_utf8_lossy` (+124 more in diff JSON)
- Symbols changed `system/system/lib64/libaudiopolicyenginedefault.so`: -exports (363): `_ZN7android10checkExactERKNS_2spINS_12AudioProfileEEEj20audio_channel_mask_t14audio_format_t`, `_ZN7android12DeviceVector12refreshTypesEv`, `_ZN7android12DeviceVector20refreshAudioProfilesEv`, `_ZN7android12DeviceVector20replaceDevicesByTypeE15audio_devices_tRKS0_`, `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_`, `_ZN7android12DeviceVector6removeERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector6removeERKS0_` (+355 more in diff JSON); +imports (60): `_ZN22AudioPolicyManagerStub22btDisableInbandringingERN7android12DeviceVectorES2_PKNS0_12audio_policy6EngineE`, `_ZN3com7android5media11audioserver9provider_E`, `_ZN7android12DeviceVector20replaceDevicesByTypeE15audio_devices_tRKS0_`, `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_`, `_ZN7android12DeviceVector6removeERKS0_`, `_ZN7android13TypeConverterINS_13DefaultTraitsI15device_categoryEEE6mTableE`, `_ZN7android14statusToStringEi` (+52 more in diff JSON); +exports (8): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN25server_configurable_flags28ServerConfigurableFlagsResetENS_9ResetModeE`, `_ZN7android12audio_policy10EngineBase20processParsingResultEONS_12engineConfig13ParsingResultE`, `_ZN7android12audio_policy10EngineBase27loadAudioPolicyEngineConfigERKNS_5media5audio6common20AudioHalEngineConfigE`, `_ZN7android12engineConfig7convertERKNS_5media5audio6common20AudioHalEngineConfigE`, `_ZNSt3__119piecewise_constructE`, `__llvm_fs_discriminator__`, `server_configurable_flags_GetServerConfigurableFlag`; -imports (124): `_ZN7android10VectorImpl13editArrayImplEv`, `_ZN7android10VectorImpl13removeItemsAtEmm`, `_ZN7android10VectorImpl3addEPKv`, `_ZN7android12AudioProfile11setChannelsERKNSt3__13setI20audio_channel_mask_tNS1_4lessIS3_EENS1_9allocatorIS3_EEEE`, `_ZN7android12AudioProfile14setSampleRatesERKNSt3__13setIjNS1_4lessIjEENS1_9allocatorIjEEEE`, `_ZN7android12AudioProfileC1E14audio_format_tRKNSt3__13setI20audio_channel_mask_tNS2_4lessIS4_EENS2_9allocatorIS4_EEEERKNS3_IjNS5_IjEENS7_IjEEEE`, `_ZN7android14AudioParameter10keyClosingE`, `_ZN7android14AudioParameter10keyRoutingE` (+116 more in diff JSON)
- Symbols changed `system/system/lib64/libunwindstack.so`: -exports (397): `_RNvCs5OIsIcU3KsB_14rustc_demangle12try_demangle`, `_RNvCs5OIsIcU3KsB_14rustc_demangle8demangle`, `_RNvMNtNtCsgEvhZdlx7kS_3std10sys_common16thread_local_keyNtB2_9StaticKey9lazy_init`, `_RNvMNtNtCshYZxXgsOdMC_4core3str5lossyNtB2_9Utf8Chunk5valid`, `_RNvMNtNtCshYZxXgsOdMC_4core3str5lossyNtB2_9Utf8Chunk7invalid`, `_RNvMNtNtCshYZxXgsOdMC_4core5panic10panic_infoNtB2_9PanicInfo10can_unwind`, `_RNvMNtNtCshYZxXgsOdMC_4core5panic10panic_infoNtB2_9PanicInfo7message`, `_RNvMNtNtCshYZxXgsOdMC_4core5panic10panic_infoNtB2_9PanicInfo7payload` (+389 more in diff JSON); +imports (17): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `__cxa_begin_catch`, `closelog`, `fputc`, `fwrite`, `inflate` (+9 more in diff JSON); +exports (57): `_ZN11unwindstack10RegsX86_644ReadEPKv`, `_ZN11unwindstack11RegsRiscv6417GetVlenbFromLocalEv`, `_ZN11unwindstack11RegsRiscv6418GetVlenbFromRemoteEi`, `_ZN11unwindstack11RegsRiscv644ReadEPKvi`, `_ZN11unwindstack11RegsRiscv647ConvertEt`, `_ZN11unwindstack12DwarfEhFrameIjEC1ERNSt3__110shared_ptrINS_6MemoryEEE`, `_ZN11unwindstack12DwarfEhFrameIjEC2ERNSt3__110shared_ptrINS_6MemoryEEE`, `_ZN11unwindstack12DwarfEhFrameImEC1ERNSt3__110shared_ptrINS_6MemoryEEE` (+49 more in diff JSON); -imports (27): `_Unwind_Backtrace`, `_Unwind_GetDataRelBase`, `_Unwind_GetIP`, `_Unwind_GetIPInfo`, `_Unwind_GetLanguageSpecificData`, `_Unwind_GetRegionStart`, `_Unwind_GetTextRelBase`, `_Unwind_SetGR` (+19 more in diff JSON)
- Symbols changed `system/system/lib64/libprotobuf-cpp-full.so`: -exports (391): `_ZN6google8protobuf17DescriptorBuilder15AllocateOptionsINS0_15OneofDescriptorEEEvRKNT_11OptionsTypeEPS4_iRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEERNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder15AllocateOptionsINS0_17ServiceDescriptorEEEvRKNT_11OptionsTypeEPS4_iRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEERNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder15AllocateOptionsINS0_19EnumValueDescriptorEEEvRKNT_11OptionsTypeEPS4_iRKNSt3__112basic_stringIcNS9_11char_traitsIcEENS9_9allocatorIcEEEERNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder19AllocateOptionsImplINS0_10Descriptor14ExtensionRangeEEEvRKNSt3__112basic_stringIcNS5_11char_traitsIcEENS5_9allocatorIcEEEESD_RKNT_11OptionsTypeEPSE_RKNS5_6vectorIiNS9_IiEEEESD_RNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder19AllocateOptionsImplINS0_10DescriptorEEEvRKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEESC_RKNT_11OptionsTypeEPSD_RKNS4_6vectorIiNS8_IiEEEESC_RNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder19AllocateOptionsImplINS0_14EnumDescriptorEEEvRKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEESC_RKNT_11OptionsTypeEPSD_RKNS4_6vectorIiNS8_IiEEEESC_RNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder19AllocateOptionsImplINS0_14FileDescriptorEEEvRKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEESC_RKNT_11OptionsTypeEPSD_RKNS4_6vectorIiNS8_IiEEEESC_RNS0_8internal13FlatAllocatorE`, `_ZN6google8protobuf17DescriptorBuilder19AllocateOptionsImplINS0_15FieldDescriptorEEEvRKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEESC_RKNT_11OptionsTypeEPSD_RKNS4_6vectorIiNS8_IiEEEESC_RNS0_8internal13FlatAllocatorE` (+383 more in diff JSON); +imports (8): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7replaceEmmPKcm`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`; +exports (2): `_ZN6google8protobuf8internal21arena_destruct_objectINSt3__13mapINS3_17reference_wrapperIKNS3_12basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEEEEPvNS1_18TransparentSupportISB_E4lessENS1_12MapAllocatorINS3_4pairIKSD_SE_EEEEEEEEvSE_`, `_ZNSt3__119piecewise_constructE`; -imports (42): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEPKcmm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5rfindEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv` (+34 more in diff JSON)
- Symbols changed `system/system/lib64/libaudiopolicyengineconfigurable.so`: -exports (365): `_ZN7android10checkExactERKNS_2spINS_12AudioProfileEEEj20audio_channel_mask_t14audio_format_t`, `_ZN7android12DeviceVector12refreshTypesEv`, `_ZN7android12DeviceVector20refreshAudioProfilesEv`, `_ZN7android12DeviceVector20replaceDevicesByTypeE15audio_devices_tRKS0_`, `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_`, `_ZN7android12DeviceVector6removeERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector6removeERKS0_` (+357 more in diff JSON); +imports (29): `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_`, `_ZN7android12DeviceVector6removeERKS0_`, `_ZN7android13TypeConverterINS_13DefaultTraitsI15device_categoryEEE6mTableE`, `_ZN7android14statusToStringEi`, `_ZN7android46aidl2legacy_AudioAttributes_audio_attributes_tERKNS_5media5audio6common15AudioAttributesE`, `_ZN7android47aidl2legacy_AudioStreamType_audio_stream_type_tENS_5media5audio6common15AudioStreamTypeE`, `_ZNK7android12DeviceVector15getDeviceFromIdEi` (+21 more in diff JSON); +exports (5): `_ZN7android12audio_policy10EngineBase20processParsingResultEONS_12engineConfig13ParsingResultE`, `_ZN7android12audio_policy10EngineBase27loadAudioPolicyEngineConfigERKNS_5media5audio6common20AudioHalEngineConfigE`, `_ZN7android12audio_policy6Engine29loadFromHalConfigWithFallbackERKNS_5media5audio6common20AudioHalEngineConfigE`, `_ZN7android12engineConfig7convertERKNS_5media5audio6common20AudioHalEngineConfigE`, `_ZNSt3__119piecewise_constructE`; -imports (131): `_ZN7android10VectorImpl13editArrayImplEv`, `_ZN7android10VectorImpl13removeItemsAtEmm`, `_ZN7android10VectorImpl3addEPKv`, `_ZN7android10VectorImplC2Emj`, `_ZN7android10VectorImplD2Ev`, `_ZN7android12AudioProfile11setChannelsERKNSt3__13setI20audio_channel_mask_tNS1_4lessIS3_EENS1_9allocatorIS3_EEEE`, `_ZN7android12AudioProfile14setSampleRatesERKNSt3__13setIjNS1_4lessIjEENS1_9allocatorIjEEEE`, `_ZN7android12AudioProfileC1E14audio_format_tRKNSt3__13setI20audio_channel_mask_tNS2_4lessIS4_EENS2_9allocatorIS4_EEEERKNS3_IjNS5_IjEENS7_IjEEEE` (+123 more in diff JSON)
- Symbols changed `system_ext/lib64/libmagt.so`: -exports (363): `_ZN11MagtAppImpl4dumpEP7__sFILE`, `_ZN14HalinfoCatcher15get_current_avgEi`, `_ZN14HalinfoCatcher15get_current_nowEi`, `_ZN14HalinfoCatcher15get_voltage_nowEi`, `_ZN14HalinfoCatcher17get_battery_levelEi`, `_ZN14HalinfoCatcher18get_battery_statusEi`, `_ZN16MagtAppImpl_CODM4dumpEP7__sFILE`, `_ZN16MagtAppInterface4dumpEP7__sFILE` (+355 more in diff JSON); +imports (22): `_ZN4aidl6vendor8mediatek9framework9mtksf_ext10IMtkSF_ext10descriptorE`, `_ZN4aidl6vendor8mediatek9framework9mtksf_ext10IMtkSF_ext10fromBinderERKN3ndk10SpAIBinderE`, `_ZN7android11AudioSystem13setParametersEiRKNS_7String8E`, `_ZN7android4base13StringAppendFEPNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPKcz`, `_ZN7android5vintf11VintfObject23GetFrameworkHalManifestEv`, `_ZN7android6binder2os11trace_beginEmPKc`, `_ZN7android6binder2os9trace_endEm`, `_ZN7android7String85setToERKS0_` (+14 more in diff JSON); +exports (157): `_ZGVN4aidl6vendor8mediatek9framework9mtksf_ext10IMtkSF_ext4hashE`, `_ZN11MagtAppImpl4dumpEi`, `_ZN14HalinfoCatcher17get_battery_levelEv`, `_ZN14HalinfoCatcher17get_power_avg_rawEi`, `_ZN14HalinfoCatcher18get_battery_statusEv`, `_ZN14HalinfoCatcher27reset_battery_avg_power_rawEv`, `_ZN16MagtAppImpl_CODM4dumpEi`, `_ZN16MagtAppInterface4dumpEi` (+149 more in diff JSON); -imports (24): `_ZN7android4base10LogMessage6streamEv`, `_ZN7android4base10LogMessageC1EPKcjNS0_11LogSeverityES3_i`, `_ZN7android4base10LogMessageD1Ev`, `_ZN7android4base9ShouldLogENS0_11LogSeverityEPKc`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv` (+16 more in diff JSON)
- Symbols changed `system/system/lib64/libbinder.so`: -exports (359): `_ZN7android11BnInterfaceINS_11IMemoryHeapEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_14IShellCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_15IResultReceiverEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_21IPermissionControllerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os15IClientCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os15IServiceManagerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os16IServiceCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_7IMemoryEE10onAsBinderEv` (+351 more in diff JSON); +imports (18): `AApexSupport_loadLibrary`, `_ZN7android8String166appendERKS0_`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC2ERKS5_mmRKS4_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEl` (+10 more in diff JSON); +exports (43): `_ZN7android26openDeclaredPassthroughHalERKNS_8String16ES2_i`, `_ZN7android4base14CachedProperty13WaitForChangeENSt3__16chrono8durationIxNS2_5ratioILl1ELl1000EEEEE`, `_ZN7android4base14CachedPropertyC1ENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android4base14CachedPropertyC2ENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android4base18CachedBoolProperty11GetOptionalEv`, `_ZN7android4base18CachedBoolProperty3GetEb`, `_ZN7android4base18CachedBoolPropertyC1ENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZN7android4base18CachedBoolPropertyC2ENSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE` (+35 more in diff JSON); -imports (38): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKc` (+30 more in diff JSON)
- Symbols changed `system/system/lib64/libvintf.so`: -exports (359): `_ZN7android4base4JoinINSt3__13setINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS2_4lessIS9_EENS7_IS9_EEEEPKcEES9_RKT_T0_`, `_ZN7android4base4JoinINSt3__16vectorINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS7_IS9_EEEEPKcEES9_RKT_T0_`, `_ZN7android4base9ParseUintImEEbPKcPT_S4_b`, `_ZN7android5vintf11VintfObject11isApexReadyEv`, `_ZN7android5vintf11VintfObject15IsHalDeprecatedERKNS0_9MatrixHalERKNS0_19CompatibilityMatrixERKNSt3__18functionIFNS8_6vectorINS8_4pairINS8_12basic_stringIcNS8_11char_traitsIcEENS8_9allocatorIcEEEENS0_7VersionEEENSF_ISJ_EEEERKSH_SI_SN_RKNSA_ISH_NSF_ISH_EEEEEEERKNS8_8multimapISH_SH_NS8_4lessISH_EENSF_INSB_ISM_SH_EEEEEEPSH_`, `_ZN7android5vintf11VintfObject16IsInstanceListedERKNSt3__18functionIFNS2_6vectorINS2_4pairINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS0_7VersionEEENS9_ISD_EEEERKSB_SC_SH_RKNS4_ISB_NS9_ISB_EEEEEEERKNS0_10FqInstanceE`, `_ZN7android5vintf11VintfObject16checkDeprecationERKNSt3__18functionIFNS2_6vectorINS2_4pairINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS0_7VersionEEENS9_ISD_EEEERKSB_SC_SH_RKNS4_ISB_NS9_ISB_EEEEEEERKNS4_INS_21HidlInterfaceMetadataENS9_ISQ_EEEEPSB_`, `_ZN7android5vintf11VintfObject20IsInstanceDeprecatedERKNS0_14MatrixInstanceERKNS0_19CompatibilityMatrixERKNSt3__18functionIFNS8_6vectorINS8_4pairINS8_12basic_stringIcNS8_11char_traitsIcEENS8_9allocatorIcEEEENS0_7VersionEEENSF_ISJ_EEEERKSH_SI_SN_RKNSA_ISH_NSF_ISH_EEEEEEERKNS8_8multimapISH_SH_NS8_4lessISH_EENSF_INSB_ISM_SH_EEEEEEPSH_` (+351 more in diff JSON); +imports (15): `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN7android4base17GetExecutablePathEv`, `_ZN7android4base8EndsWithENSt3__117basic_string_viewIcNS1_11char_traitsIcEEEEc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7reserveEm`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__122__libcpp_verbose_abortEPKcz` (+7 more in diff JSON); +exports (40): `_ZN7android13kernelconfigs17LoadKernelConfigsEPNSt3__13mapINS1_12basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES8_NS1_4lessIS8_EENS6_INS1_4pairIKS8_S8_EEEEEE`, `_ZN7android5vintf11VintfObject15IsHalDeprecatedERKNS0_9MatrixHalERKNSt3__112basic_stringIcNS5_11char_traitsIcEENS5_9allocatorIcEEEERKNS0_19CompatibilityMatrixERKNS5_10shared_ptrIKNS0_11HalManifestEEERKNS5_8multimapISB_SB_NS5_4lessISB_EENS9_INS5_4pairISC_SB_EEEEEEPSB_`, `_ZN7android5vintf11VintfObject16IsInstanceListedERKNSt3__110shared_ptrIKNS0_11HalManifestEEENS0_9HalFormatERKNS0_10FqInstanceE`, `_ZN7android5vintf11VintfObject20IsInstanceDeprecatedERKNS0_14MatrixInstanceERKNSt3__112basic_stringIcNS5_11char_traitsIcEENS5_9allocatorIcEEEERKNS0_19CompatibilityMatrixERKNS5_10shared_ptrIKNS0_11HalManifestEEERKNS5_8multimapISB_SB_NS5_4lessISB_EENS9_INS5_4pairISC_SB_EEEEEEPSB_`, `_ZN7android5vintf11VintfObject22IsFqInstanceDeprecatedERKNS0_19CompatibilityMatrixENS0_9HalFormatERKNS0_10FqInstanceERKNSt3__110shared_ptrIKNS0_11HalManifestEEE`, `_ZN7android5vintf11VintfObject23addDirectoriesManifestsERKNSt3__16vectorINS2_12basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEENS7_IS9_EEEEPNS0_11HalManifestEbPS9_`, `_ZN7android5vintf11VintfObject24getCheckAidlCompatMatrixEv`, `_ZN7android5vintf11VintfObject26checkMissingHalsInMatricesERKNSt3__16vectorINS_21HidlInterfaceMetadataENS2_9allocatorIS4_EEEERKNS3_INS_21AidlInterfaceMetadataENS5_ISA_EEEENS2_8functionIFbRKNS2_12basic_stringIcNS2_11char_traitsIcEENS5_IcEEEEEEESO_` (+32 more in diff JSON); -imports (51): `_ZN3fmt2v76detail7vformatENS0_17basic_string_viewIcEENS0_11format_argsE`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE2atEm` (+43 more in diff JSON)
- Symbols changed `system_ext/lib64/libaudiopolicycustomextensions.so`: -exports (322): `_ZN7android10AudioPatchC1EPK11audio_patchj`, `_ZN7android10AudioPatchC2EPK11audio_patchj`, `_ZN7android10checkExactERKNS_2spINS_12AudioProfileEEEj20audio_channel_mask_t14audio_format_t`, `_ZN7android12DeviceVector12refreshTypesEv`, `_ZN7android12DeviceVector20refreshAudioProfilesEv`, `_ZN7android12DeviceVector20replaceDevicesByTypeE15audio_devices_tRKS0_`, `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector3addERKS0_` (+314 more in diff JSON); +imports (38): `_ZN7android12DeviceVector3addERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector6removeERKNS_2spINS_16DeviceDescriptorEEE`, `_ZN7android12DeviceVector6removeERKS0_`, `_ZN7android15PolicyAudioPort15getNextUniqueIdEv`, `_ZN7android16DeviceDescriptorC1E15audio_devices_t`, `_ZN7android18AudioPolicyManager12selectOutputERKNS_12SortedVectorIiEE20audio_output_flags_t14audio_format_t20audio_channel_mask_tj15audio_session_t`, `_ZN7android18AudioPolicyManager16setOutputDevicesEPKcRKNS_2spINS_23SwAudioOutputDescriptorEEERKNS_12DeviceVectorEbiPibbb`, `_ZN7android18AudioPolicyManager19getNewOutputDevicesERKNS_2spINS_23SwAudioOutputDescriptorEEEb` (+30 more in diff JSON); +exports (11): `_ZN7android28AudioPolicyManagerCustomImpl28computeGainTableCustomVolumeE19audio_stream_type_tiNSt3__13setI15audio_devices_tNS2_4lessIS4_EENS2_9allocatorIS4_EEEEb`, `_ZN7android28AudioPolicyManagerCustomImpl38gainTable_getVolumeDbFromComputeVolumeENS_12VolumeSourceEiNSt3__13setI15audio_devices_tNS2_4lessIS4_EENS2_9allocatorIS4_EEEEfb`, `_ZN7android28AudioPolicyManagerCustomImpl38routingLatency_setPowerHalRoutingBoostEb`, `_ZN7android28AudioPolicyManagerCustomImpl39routingLatency_loadPowerHalRouringBoostEv`, `_ZN7android28AudioPolicyManagerCustomImpl44hifiAudio_isHifiOutputsActiveWithHiResClientERKNS_2spINS_23SwAudioOutputDescriptorEEE`, `_ZN7android28AudioPolicyManagerCustomImpl45aaudio_checkInvalidationWithoutOpenMMAPoutputERNS_2spINS_9IOProfileEEENSt3__13setI15audio_devices_tNS5_4lessIS7_EENS5_9allocatorIS7_EEEE`, `_ZN7android28AudioPolicyManagerCustomImpl58usbAudio_PrioritizeUSBOutputForMutichannelOverSpatialAudioERKNS_12DeviceVectorE20audio_output_flags_tPK12audio_config20audio_channel_mask_t15audio_session_t`, `_ZTISt20bad_array_new_length` (+3 more in diff JSON); -imports (108): `_ZN7android10VectorImpl13removeItemsAtEmm`, `_ZN7android10VectorImpl5clearEv`, `_ZN7android12AudioProfile11setChannelsERKNSt3__13setI20audio_channel_mask_tNS1_4lessIS3_EENS1_9allocatorIS3_EEEE`, `_ZN7android12AudioProfile14setSampleRatesERKNSt3__13setIjNS1_4lessIjEENS1_9allocatorIjEEEE`, `_ZN7android12AudioProfileC1E14audio_format_tRKNSt3__13setI20audio_channel_mask_tNS2_4lessIS4_EENS2_9allocatorIS4_EEEERKNS3_IjNS5_IjEENS7_IjEEEE`, `_ZN7android14AudioParameter10keyClosingE`, `_ZN7android14AudioParameter10keyRoutingE`, `_ZN7android14AudioParameter18valueListSeparatorE` (+100 more in diff JSON)
- Symbols changed `system/system/lib64/libandroid_servers.so`: -exports (285): `_ZN3ndk12BnCInterfaceIN4aidl7android10frameworks13sensorservice14ISensorManagerEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl7android10frameworks5stats6IStatsEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl7android8hardware2tv5input16ITvInputCallbackEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl7android8hardware8memtrack9IMemtrackEE8asBinderEv`, `_ZN7android11BnInterfaceINS_3gui12IFpsListenerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_6system7suspend16ISuspendCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss28IGnssPowerIndicationCallbackEE10onAsBinderEv`, `_ZN7android11JTvInputHal15ITvInputWrapper11setCallbackERKNSt3__110shared_ptrINS0_15TvInputCallbackEEE` (+277 more in diff JSON); +imports (74): `_Z18SetProcessProfilesjiSt16initializer_listINSt3__117basic_string_viewIcNS0_11char_traitsIcEEEEE`, `_ZN3com7android5input5flags9provider_E`, `_ZN4aidl7android5media5audio6common22AudioDeviceDescription15CONNECTION_HDMIE`, `_ZN4aidl7android5media5audio6common22AudioDeviceDescription16CONNECTION_IP_V4E`, `_ZN4aidl7android5media5audio6common22AudioDeviceDescription16CONNECTION_SPDIFE`, `_ZN4aidl7android5media5audio6common22AudioDeviceDescription17CONNECTION_ANALOGE`, `_ZN4aidl7android5media5audio6common22AudioDeviceDescription19CONNECTION_HDMI_ARCE`, `_ZN4aidl7android5media5audio6common22AudioDeviceDescription20CONNECTION_HDMI_EARCE` (+66 more in diff JSON); +exports (184): `_ZGVN4aidl7android8hardware5power17IPowerHintSession4hashE`, `_ZGVN4aidl7android8hardware5power6IPower4hashE`, `_ZGVN4aidl7android8hardware7thermal29ICoolingDeviceChangedCallback4hashE`, `_ZGVN7android6system7suspend16ISuspendCallback4HASHE`, `_ZGVN7android6system7suspend17IWakelockCallback4HASHE`, `_ZGVN7android6system7suspend22ISuspendControlService4HASHE`, `_ZGVN7android8hardware4gnss10IGnssDebug4HASHE`, `_ZGVN7android8hardware4gnss13IGnssBatching4HASHE` (+176 more in diff JSON); -imports (77): `_ZN7android12InputManagerC1ERKNS_2spINS_26InputReaderPolicyInterfaceEEERNS_30InputDispatcherPolicyInterfaceE`, `_ZN7android16SpriteControllerC1ERKNS_2spINS_6LooperEEEiNSt3__18functionIFNS1_INS_14SurfaceControlEEEiEEE`, `_ZN7android17PointerController17updatePointerIconENS_16PointerIconStyleE`, `_ZN7android17PointerController20setCustomPointerIconERKNS_10SpriteIconE`, `_ZN7android17PointerController20setInactivityTimeoutENS_17InactivityTimeoutE`, `_ZN7android17PointerController25onDisplayViewportsUpdatedERNSt3__16vectorINS_15DisplayViewportENS1_9allocatorIS3_EEEE`, `_ZN7android17PointerController4dumpERNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android17PointerController6createERKNS_2spINS_32PointerControllerPolicyInterfaceEEERKNS1_INS_6LooperEEERKNS1_INS_16SpriteControllerEEE` (+69 more in diff JSON)
- Symbols changed `system/system/lib64/libinput.so`: -exports (250): `_ZN7android10InputEvent10initializeEiijiNSt3__15arrayIhLm32EEE`, `_ZN7android11BnInterfaceINS_2os13IInputFlingerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os15IInputConstantsEE10onAsBinderEv`, `_ZN7android11MotionEvent10initializeEiijiNSt3__15arrayIhLm32EEEiiiiiiNS_20MotionClassificationERKNS_2ui9TransformEffffS8_llmPKNS_17PointerPropertiesEPKNS_13PointerCoordsE`, `_ZN7android11MotionEvent26calculateTransformedCoordsEjRKNS_2ui9TransformERKNS_13PointerCoordsE`, `_ZN7android11MotionEvent29calculateTransformedAxisValueEijRKNS_2ui9TransformERKNS_13PointerCoordsE`, `_ZN7android12InputChannel14readFromParcelEPKNS_6ParcelE`, `_ZN7android13InputConsumer18initializeKeyEventEPNS_8KeyEventEPKNS_12InputMessageE` (+242 more in diff JSON); +imports (93): `_Unwind_Backtrace`, `_Unwind_GetDataRelBase`, `_Unwind_GetIP`, `_Unwind_GetIPInfo`, `_Unwind_GetLanguageSpecificData`, `_Unwind_GetRegionStart`, `_Unwind_GetTextRelBase`, `_Unwind_SetGR` (+85 more in diff JSON); +exports (1278): `AStatsEvent_addBoolAnnotation`, `AStatsEvent_addInt32Annotation`, `AStatsEvent_build`, `AStatsEvent_obtain`, `AStatsEvent_release`, `AStatsEvent_setAtomId`, `AStatsEvent_write`, `AStatsEvent_writeAttributionChain` (+1270 more in diff JSON); -imports (40): `_ZN3fmt2v76detail7vformatENS0_17basic_string_viewIcEENS0_11format_argsE`, `_ZN7android5vintf11VintfObject11GetInstanceEv`, `_ZN7android5vintf11VintfObject14getRuntimeInfoEj`, `_ZN7android6Parcel25writeUniqueFileDescriptorERKNS_4base14unique_fd_implINS1_13DefaultCloserEEE`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZNK7android5vintf11RuntimeInfo13kernelConfigsEv`, `_ZNK7android6Parcel24readUniqueFileDescriptorEPNS_4base14unique_fd_implINS1_13DefaultCloserEEE` (+32 more in diff JSON)
- Symbols changed `system_ext/lib64/libmvpu_pattern_25.mtk.so`: -exports (269): `_ZN10mvpuPlayer10GetVersionEv`, `_ZN10mvpuPlayer10ProcessCmdEP11_PatternBini`, `_ZN10mvpuPlayer11GetDebugLogEjRPcRj`, `_ZN10mvpuPlayer11PlayPatternEP11_PatternBinRi`, `_ZN10mvpuPlayer13CompareGoldenEP11_PatternBinRi`, `_ZN10mvpuPlayer13DelPtnArgInfoEP13ptnHandleInfo`, `_ZN10mvpuPlayer13UpdatePatternEP11_PatternBin`, `_ZN10mvpuPlayer13runPatternCmdEP12DeviceEngineNSt3__16vectorI10PatternCmdNS2_9allocatorIS4_EEEERKNS3_INS2_4pairI21apusys_cmd_param_typemEENS5_ISA_EEEERKNS3_INS8_I24apusys_subcmd_param_typemEENS5_ISG_EEEE` (+261 more in diff JSON); +imports (73): `_Unwind_Resume`, `_ZN10MvpuEngine11setAlgoNameERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEP11_device_mem`, `_ZN10MvpuEngine14initRequestMemEP11_device_mem`, `_ZN10MvpuEngine6setMPUERNSt3__16vectorINS_7MpuDataENS0_9allocatorIS2_EEEEP11_device_mem`, `_ZN10MvpuEngine6setPMUERKNS_7PmuDataEP11_device_mem`, `_ZN10MvpuEngineC1Ev`, `_ZN12DeviceSubCmd10getRunInfoE26apusys_subcmd_runinfo_type`, `_ZN12DeviceSubCmd8setParamE24apusys_subcmd_param_typem` (+65 more in diff JSON); +exports (91): `_ZN12mvpu_pattern15PatternInstance11setArgumentEmPKvm`, `_ZN12mvpu_pattern15PatternInstance13resetArgumentEm`, `_ZN12mvpu_pattern15PatternInstance14updateArgumentEv`, `_ZN12mvpu_pattern15PatternInstanceC1EONSt3__110shared_ptrINS_12mvpu_decoder11PatternImplEEE`, `_ZN12mvpu_pattern15PatternInstanceC2EONSt3__110shared_ptrINS_12mvpu_decoder11PatternImplEEE`, `_ZN12mvpu_pattern15PatternInstanceD1Ev`, `_ZN12mvpu_pattern15PatternInstanceD2Ev`, `_ZN12mvpu_pattern15pattern_manager14PatternManager18addPatternTemplateEPNS0_15PatternTemplateE` (+83 more in diff JSON); -imports (89): `_ZN10MvpuEngine13queryDescSizeEv`, `_ZN10MvpuEngine8fillDescE8TASKTYPEPvS1_`, `_ZN12DeviceEngine10subMemFreeEP11_device_mem`, `_ZN12DeviceEngine11subMemAllocEP11_device_memjj`, `_ZN12DeviceEngine12getDeviceNumE18apusys_device_type`, `_ZN12DeviceEngine13checkCmdValidEP11_device_mem`, `_ZN12DeviceEngine14createInstanceEPKc`, `_ZN12DeviceEngine14deleteInstanceEPS_` (+81 more in diff JSON)
- Symbols changed `system_ext/lib64/libmvpu_pattern_25_pub.mtk.so`: -exports (269): `_ZN10mvpuPlayer10GetVersionEv`, `_ZN10mvpuPlayer10ProcessCmdEP11_PatternBini`, `_ZN10mvpuPlayer11GetDebugLogEjRPcRj`, `_ZN10mvpuPlayer11PlayPatternEP11_PatternBinRi`, `_ZN10mvpuPlayer13CompareGoldenEP11_PatternBinRi`, `_ZN10mvpuPlayer13DelPtnArgInfoEP13ptnHandleInfo`, `_ZN10mvpuPlayer13UpdatePatternEP11_PatternBin`, `_ZN10mvpuPlayer13runPatternCmdEP12DeviceEngineNSt3__16vectorI10PatternCmdNS2_9allocatorIS4_EEEERKNS3_INS2_4pairI21apusys_cmd_param_typemEENS5_ISA_EEEERKNS3_INS8_I24apusys_subcmd_param_typemEENS5_ISG_EEEE` (+261 more in diff JSON); +imports (73): `_Unwind_Resume`, `_ZN10MvpuEngine11setAlgoNameERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEEP11_device_mem`, `_ZN10MvpuEngine14initRequestMemEP11_device_mem`, `_ZN10MvpuEngine6setMPUERNSt3__16vectorINS_7MpuDataENS0_9allocatorIS2_EEEEP11_device_mem`, `_ZN10MvpuEngine6setPMUERKNS_7PmuDataEP11_device_mem`, `_ZN10MvpuEngineC1Ev`, `_ZN12DeviceSubCmd10getRunInfoE26apusys_subcmd_runinfo_type`, `_ZN12DeviceSubCmd8setParamE24apusys_subcmd_param_typem` (+65 more in diff JSON); +exports (91): `_ZN12mvpu_pattern15PatternInstance11setArgumentEmPKvm`, `_ZN12mvpu_pattern15PatternInstance13resetArgumentEm`, `_ZN12mvpu_pattern15PatternInstance14updateArgumentEv`, `_ZN12mvpu_pattern15PatternInstanceC1EONSt3__110shared_ptrINS_12mvpu_decoder11PatternImplEEE`, `_ZN12mvpu_pattern15PatternInstanceC2EONSt3__110shared_ptrINS_12mvpu_decoder11PatternImplEEE`, `_ZN12mvpu_pattern15PatternInstanceD1Ev`, `_ZN12mvpu_pattern15PatternInstanceD2Ev`, `_ZN12mvpu_pattern15pattern_manager14PatternManager18addPatternTemplateEPNS0_15PatternTemplateE` (+83 more in diff JSON); -imports (89): `_ZN10MvpuEngine13queryDescSizeEv`, `_ZN10MvpuEngine8fillDescE8TASKTYPEPvS1_`, `_ZN12DeviceEngine10subMemFreeEP11_device_mem`, `_ZN12DeviceEngine11subMemAllocEP11_device_memjj`, `_ZN12DeviceEngine12getDeviceNumE18apusys_device_type`, `_ZN12DeviceEngine13checkCmdValidEP11_device_mem`, `_ZN12DeviceEngine14createInstanceEPKc`, `_ZN12DeviceEngine14deleteInstanceEPS_` (+81 more in diff JSON)
- Symbols changed `system/system/lib64/liblibc.dylib.so`: -exports (298): `_RNvMNtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB2_9siginfo_t7si_addr`, `_RNvMNtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB2_9siginfo_t8si_value`, `_RNvMs7T_NtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB6_9af_alg_iv8as_slice`, `_RNvMs83_NtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB6_9siginfo_t6si_pid`, `_RNvMs83_NtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB6_9siginfo_t6si_uid`, `_RNvMs83_NtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB6_9siginfo_t8si_stime`, `_RNvMs83_NtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB6_9siginfo_t8si_utime`, `_RNvMs83_NtNtNtCsbhiaX46HIxn_4libc4unix10linux_like7androidNtB6_9siginfo_t9si_status` (+290 more in diff JSON); +imports (36): `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter26debug_struct_field1_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter26debug_struct_field2_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter26debug_struct_field4_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter26debug_struct_fields_finish` (+28 more in diff JSON); +exports (41): `_RNvMs7y_NtNtNtCspa39Zv89on_4libc4unix10linux_like7androidNtB6_9af_alg_iv8as_slice`, `_RNvXs1l_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_15pthread_mutex_tNtNtCsbEj9qdI97k2_4core3cmp9PartialEq2eq`, `_RNvXs1n_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_15pthread_mutex_tNtNtCsbEj9qdI97k2_4core3fmt5Debug3fmt`, `_RNvXs1p_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_14pthread_cond_tNtNtCsbEj9qdI97k2_4core3cmp9PartialEq2eq`, `_RNvXs1r_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_14pthread_cond_tNtNtCsbEj9qdI97k2_4core3fmt5Debug3fmt`, `_RNvXs1t_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_16pthread_rwlock_tNtNtCsbEj9qdI97k2_4core3cmp9PartialEq2eq`, `_RNvXs1v_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_16pthread_rwlock_tNtNtCsbEj9qdI97k2_4core3fmt5Debug3fmt`, `_RNvXs1x_NtNtNtNtCspa39Zv89on_4libc4unix10linux_like7android3b64NtB6_10sigset64_tNtNtCsbEj9qdI97k2_4core3fmt5Debug3fmt` (+33 more in diff JSON); -imports (54): `_RNvMs1_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_9DebugList5entry`, `_RNvMs5_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_9DebugList6finish`, `_RNvMs7_NtCshYZxXgsOdMC_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs7_NtCshYZxXgsOdMC_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs7_NtCshYZxXgsOdMC_4core3fmtNtB5_9Formatter15debug_lower_hex`, `_RNvMs7_NtCshYZxXgsOdMC_4core3fmtNtB5_9Formatter15debug_upper_hex` (+46 more in diff JSON)
- Symbols changed `system/system/lib64/libmio.dylib.so`: -exports (222): `_RNvMNtCsjuJ0bSFEVGP_3mio4pollNtB2_4Poll3new`, `_RNvMNtCsjuJ0bSFEVGP_3mio4pollNtB2_4Poll4poll`, `_RNvMNtCsjuJ0bSFEVGP_3mio4pollNtB2_4Poll8registry`, `_RNvMNtCsjuJ0bSFEVGP_3mio5wakerNtB2_5Waker3new`, `_RNvMNtCsjuJ0bSFEVGP_3mio5wakerNtB2_5Waker4wake`, `_RNvMNtCsjuJ0bSFEVGP_3mio8interestNtB2_8Interest11is_priority`, `_RNvMNtCsjuJ0bSFEVGP_3mio8interestNtB2_8Interest11is_readable`, `_RNvMNtCsjuJ0bSFEVGP_3mio8interestNtB2_8Interest11is_writable` (+214 more in diff JSON); +imports (101): `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream10local_addr`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream10take_error`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream11set_nodelay`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream3ttl`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream4peek`, `_RNvMNtNtCsgTLuu8FROG9_3std3net3tcpNtB2_9TcpStream7nodelay` (+93 more in diff JSON); +exports (160): `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll3new`, `_RNvMNtCs45aivLgbOjg_3mio4pollNtB2_4Poll4poll`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker3new`, `_RNvMNtCs45aivLgbOjg_3mio5wakerNtB2_5Waker4wake`, `_RNvMNtCs45aivLgbOjg_3mio8interestNtB2_8Interest3add`, `_RNvMNtCs45aivLgbOjg_3mio8interestNtB2_8Interest6remove`, `_RNvMNtNtCs45aivLgbOjg_3mio3net3udpNtB2_9UdpSocket10local_addr`, `_RNvMNtNtCs45aivLgbOjg_3mio3net3udpNtB2_9UdpSocket10take_error` (+152 more in diff JSON); -imports (159): `_RNvCsETvxfMww66_3log17___private_api_log`, `_RNvCsETvxfMww66_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMNtNtCsgEvhZdlx7kS_3std3net3tcpNtB2_9TcpStream10local_addr`, `_RNvMNtNtCsgEvhZdlx7kS_3std3net3tcpNtB2_9TcpStream10take_error`, `_RNvMNtNtCsgEvhZdlx7kS_3std3net3tcpNtB2_9TcpStream11set_nodelay`, `_RNvMNtNtCsgEvhZdlx7kS_3std3net3tcpNtB2_9TcpStream3ttl`, `_RNvMNtNtCsgEvhZdlx7kS_3std3net3tcpNtB2_9TcpStream4peek`, `_RNvMNtNtCsgEvhZdlx7kS_3std3net3tcpNtB2_9TcpStream7nodelay` (+151 more in diff JSON)
- Symbols changed `vendor/lib64/libmiface.so`: -exports (229): `_ZGVN4aidl6vendor6xiaomi8hardware6seccam17IMiSecCamCallback4hashE`, `_ZGVN4aidl6vendor6xiaomi8hardware6seccam9IMiSecCam4hashE`, `_ZN13MiSecCamUtils14light_cb_mutexE`, `_ZN13MiSecCamUtils18copy_previewbufferEPhjPN4aidl6vendor6xiaomi8hardware6miface6common17_ta_shared_memoryE`, `_ZN13MiSecCamUtils18get_ifaa_publickeyEPhjS0_`, `_ZN13MiSecCamUtils18init_previewbufferEPN4aidl6vendor6xiaomi8hardware6miface6common17_ta_shared_memoryE`, `_ZN13MiSecCamUtils19lightSecCamCallbackEii`, `_ZN13MiSecCamUtils21copy_to_previewbufferEPhjPN4aidl6vendor6xiaomi8hardware6miface6common17_ta_shared_memoryE` (+221 more in diff JSON); +imports (81): `AHardwareBuffer_describe`, `ANativeWindow_acquire`, `ANativeWindow_release`, `AServiceManager_addService`, `_ZN4aidl7android8hardware10biometrics4face16ISessionCallbackD2Ev`, `_ZN4aidl7android8hardware10biometrics4face5IFace10descriptorE`, `_ZN4aidl7android8hardware10biometrics4face6BnFaceC2Ev`, `_ZN7android10VectorImpl13finish_vectorEv` (+73 more in diff JSON); +exports (439): `_ZGVN4aidl7android8hardware10biometrics4face12face_service8instanceE`, `_ZN4aidl7android8hardware10biometrics4face12face_service13createSessionEiiRKNSt3__110shared_ptrINS3_16ISessionCallbackEEEPNS6_INS3_8ISessionEEE`, `_ZN4aidl7android8hardware10biometrics4face12face_service14getSensorPropsEPNSt3__16vectorINS3_11SensorPropsENS5_9allocatorIS7_EEEE`, `_ZN4aidl7android8hardware10biometrics4face12face_service8instanceE`, `_ZN4aidl7android8hardware10biometrics4face19cancellation_signal6cancelEv`, `_ZN4aidl7android8hardware10biometrics4face19cancellation_signalC1ENSt3__18functionIFvvEEE`, `_ZN4aidl7android8hardware10biometrics4face19cancellation_signalC2ENSt3__18functionIFvvEEE`, `_ZN4aidl7android8hardware10biometrics4face30create_camera_window_type_fromEP13ANativeWindow` (+431 more in diff JSON); -imports (33): `AImageReader_acquireNextImage`, `AImage_getFormat`, `AImage_getHeight`, `AImage_getWidth`, `_ZN4aidl6vendor6xiaomi8hardware6seccam10BnMiSecCam12createBinderEv`, `_ZN4aidl6vendor6xiaomi8hardware6seccam10BnMiSecCam16getInterfaceHashEPNSt3__112basic_stringIcNS5_11char_traitsIcEENS5_9allocatorIcEEEE`, `_ZN4aidl6vendor6xiaomi8hardware6seccam10BnMiSecCam19getInterfaceVersionEPi`, `_ZN4aidl6vendor6xiaomi8hardware6seccam10BnMiSecCamC2Ev` (+25 more in diff JSON)
- Symbols changed `system/system/lib64/service.incremental.so`: -exports (295): `_ZN15CdEntryMapZip32I17ZipStringOffset20E14ResetIterationEv`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E4NextEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E8AddToMapENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E14ResetIterationEv`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E4NextEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E8AddToMapENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEPKh`, `_ZN6google8protobuf17safe_int_internalIiEEbNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPT_`, `_ZN6google8protobuf17safe_int_internalIlEEbNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEPT_` (+287 more in diff JSON); +imports (14): `_ZN7android6binder2os11trace_beginEmPKc`, `_ZN7android6binder2os9trace_endEm`, `_ZNK7android6Parcel13markSensitiveEv`, `_ZNKSt3__14__fs10filesystem28recursive_directory_iterator13__dereferenceEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEPKcm`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZNSt3__14__fs10filesystem28recursive_directory_iterator11__incrementEPNS_10error_codeE`, `_ZNSt3__14__fs10filesystem28recursive_directory_iteratorC2ERKNS1_4pathENS1_17directory_optionsEPNS_10error_codeE` (+6 more in diff JSON); +exports (23): `_ZN5incfs13SignalHandler7mJmpBufE`, `_ZN7android11incremental18IncrementalService14idFromMetadataENSt3__14spanIKhLm18446744073709551615EEE`, `_ZN7android11incremental18IncrementalService8makeFileEiNSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEi11IncFsFileId18IncFsNewFileParamsNS2_4spanIKhLm18446744073709551615EEE`, `_ZN7android2os14BpVoldListener20onVolumeStateChangedERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEii`, `_ZN7android2os6BpVold10mountFstabERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEESA_bRKNS2_6vectorIS8_NS6_IS8_EEEE`, `_ZN7android2os6BpVold12encryptFstabERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEESA_bSA_bRKNS2_6vectorIS8_NS6_IS8_EEEE`, `_ZN7android2os6BpVold13lockCeStorageEi`, `_ZN7android2os6BpVold15unlockCeStorageEiRKNSt3__16vectorIhNS2_9allocatorIhEEEE` (+15 more in diff JSON); -imports (71): `_Unwind_Resume`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZNKSt13runtime_error4whatEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEPKcmm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5rfindEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv` (+63 more in diff JSON)
- Symbols changed `system_ext/lib64/libmigl.so`: -exports (260): `_ZN7android15SceneRecognizer14mLaunchPatternE`, `_ZN7android15SceneRecognizer16mTransferPatternE`, `_ZN7android2spINS_15IServiceManagerEED2Ev`, `_ZN7android2spINS_15SceneRecognizerEED2Ev`, `_ZN7android2spINS_7IBinder14DeathRecipientEED2Ev`, `_ZN7android2spINS_7IBinderEED2Ev`, `_ZNKSt3__110__back_refIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__110__l_anchorIcE6__execERNS_7__stateIcEE` (+252 more in diff JSON); +imports (29): `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev` (+21 more in diff JSON); +exports (95): `_ZGVZN7android7MiGLDFI11getInstanceEvE8instance`, `_ZN7android15GameInfoMonitor20notifyMonitorStartedEv`, `_ZN7android4migl11gContextTlsE`, `_ZN7android4migl29GlobalGlUseProgramHookFunctorINS0_3app21MiGLYuanshenProcessorEE12GlUseProgramEj`, `_ZN7android4migl30GlobalGlBindTextureHookFunctorINS0_3app21MiGLYuanshenProcessorEE13GlBindTextureEjj`, `_ZN7android4migl32GlobalGlActiveTextureHookFunctorINS0_3app21MiGLYuanshenProcessorEE15GlActiveTextureEj`, `_ZN7android4migl33GlobalGlDeleteTexturesHookFunctorINS0_3app21MiGLYuanshenProcessorEE16GlDeleteTexturesEiPKj`, `_ZN7android4migl33GlobalGlLabelObjectEXTHookFunctorINS0_3app21MiGLYuanshenProcessorEE16GlLabelObjectEXTEjjiPKc` (+87 more in diff JSON); -imports (44): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc` (+36 more in diff JSON)
- Symbols changed `system/system/bin/simpleperf`: -exports (228): `_RNvCs5OIsIcU3KsB_14rustc_demangle12try_demangle`, `_RNvCs5OIsIcU3KsB_14rustc_demangle8demangle`, `_RNvMNtNtCsgEvhZdlx7kS_3std10sys_common16thread_local_keyNtB2_9StaticKey9lazy_init`, `_RNvMNtNtCshYZxXgsOdMC_4core3str5lossyNtB2_9Utf8Chunk5valid`, `_RNvMNtNtCshYZxXgsOdMC_4core3str5lossyNtB2_9Utf8Chunk7invalid`, `_RNvMNtNtCshYZxXgsOdMC_4core5panic10panic_infoNtB2_9PanicInfo10can_unwind`, `_RNvMNtNtCshYZxXgsOdMC_4core5panic10panic_infoNtB2_9PanicInfo7message`, `_RNvMNtNtCshYZxXgsOdMC_4core5panic10panic_infoNtB2_9PanicInfo7payload` (+220 more in diff JSON); +imports (57): `_ZN11unwindstack10RegsX86_644ReadEPKv`, `_ZN11unwindstack11RegsRiscv644ReadEPKvi`, `_ZN11unwindstack7RegsArm4ReadEPKv`, `_ZN11unwindstack7RegsX864ReadEPKv`, `_ZN11unwindstack9RegsArm644ReadEPKv`, `_ZNKSt3__114error_category10equivalentERKNS_10error_codeEi`, `_ZNKSt3__114error_category10equivalentEiRKNS_15error_conditionE`, `_ZNKSt3__114error_category23default_error_conditionEi` (+49 more in diff JSON); +exports (8): `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTINSt3__117bad_function_callE`, `_ZTISt20bad_array_new_length`, `_ZTISt9bad_alloc`, `_ZTSNSt3__117bad_function_callE`, `_ZTSSt20bad_array_new_length`, `_ZTSSt9bad_alloc`, `_ZTVNSt3__117bad_function_callE`; -imports (57): `_Unwind_Backtrace`, `_Unwind_GetDataRelBase`, `_Unwind_GetIP`, `_Unwind_GetIPInfo`, `_Unwind_GetLanguageSpecificData`, `_Unwind_GetRegionStart`, `_Unwind_GetTextRelBase`, `_Unwind_SetGR` (+49 more in diff JSON)
- Symbols changed `system/system/bin/gpuservice`: -exports (4): `__FINI_ARRAY__`, `__INIT_ARRAY__`, `__PREINIT_ARRAY__`, `main`; +imports (273): `AStatsManager_clearPullAtomCallback`, `AStatsManager_setPullAtomCallback`, `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN4Json17CharReaderBuilderC1Ev`, `_ZN4Json17CharReaderBuilderD1Ev`, `_ZN4Json17CharReaderBuilderixERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN4Json5Value6appendEOS0_`, `_ZN4Json5ValueC1ENS_9ValueTypeE` (+265 more in diff JSON); +exports (125): `_Z15VkJsonGetDeviceP18VkPhysicalDevice_T`, `_Z17VkJsonGetInstancev`, `_Z18VkJsonDeviceToJsonRK12VkJsonDevice`, `_Z20VkJsonDeviceFromJsonRKNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEP12VkJsonDevicePS5_`, `_Z20VkJsonInstanceToJsonRK14VkJsonInstance`, `_Z22VkJsonInstanceFromJsonRKNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEP14VkJsonInstancePS5_`, `_Z33VkJsonImageFormatPropertiesToJsonRK23VkImageFormatProperties`, `_Z35VkJsonImageFormatPropertiesFromJsonRKNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEEP23VkImageFormatPropertiesPS5_` (+117 more in diff JSON); -imports (2): `_ZN7android10GpuService12SERVICE_NAMEE`, `_ZN7android10GpuServiceC1Ev`
- Symbols changed `system/system/lib64/libandroidfw.so`: -exports (248): `_ZGVN7android15ByteBucketArrayINS_13AssetManager219FilteredConfigGroupEE8default_E`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E14ResetIterationEv`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E4NextEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset20E8AddToMapENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E14ResetIterationEv`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E4NextEPKh`, `_ZN15CdEntryMapZip32I17ZipStringOffset32E8AddToMapENSt3__117basic_string_viewIcNS2_11char_traitsIcEEEEPKh`, `_ZN7android11LoadedIdmapC1EONSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPKNS_12Idmap_headerEPKNS_17Idmap_data_headerEPKNS_18Idmap_target_entryEPKNS_25Idmap_target_entry_inlineEPKNS_31Idmap_target_entry_inline_valueEPKNS_17ConfigDescriptionEPKNS_19Idmap_overlay_entryEONS1_10unique_ptrINS_13ResStringPoolENS1_14default_deleteISV_EEEENS1_17basic_string_viewIcS4_EES11_` (+240 more in diff JSON); +imports (28): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEE4readEPcl`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE3putEc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE5flushEv`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEf`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+20 more in diff JSON); +exports (479): `_ZN5incfs13SignalHandler7mJmpBufE`, `_ZN7android10appendPathERNS_7String8EPKc`, `_ZN7android10getPathDirERKNS_7String8E`, `_ZN7android11LoadedIdmapC1ERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPKNS_12Idmap_headerEPKNS_17Idmap_data_headerEPKNS_18Idmap_target_entryEPKNS_25Idmap_target_entry_inlineEPKNS_31Idmap_target_entry_inline_valueEPKNS_17ConfigDescriptionEPKNS_19Idmap_overlay_entryEONS1_10unique_ptrINS_13ResStringPoolENS1_14default_deleteISW_EEEENS1_17basic_string_viewIcS4_EES12_`, `_ZN7android11LoadedIdmapC2ERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEPKNS_12Idmap_headerEPKNS_17Idmap_data_headerEPKNS_18Idmap_target_entryEPKNS_25Idmap_target_entry_inlineEPKNS_31Idmap_target_entry_inline_valueEPKNS_17ConfigDescriptionEPKNS_19Idmap_overlay_entryEONS1_10unique_ptrINS_13ResStringPoolENS1_14default_deleteISW_EEEENS1_17basic_string_viewIcS4_EES12_`, `_ZN7android11getBasePathERKNS_7String8E`, `_ZN7android11getPathLeafERKNS_7String8E`, `_ZN7android13AssetManager212SetApkAssetsENSt3__14spanIKNS_2spIKNS_9ApkAssetsEEELm18446744073709551615EEEb` (+471 more in diff JSON); -imports (44): `_ZN7android7String810appendPathEPKc`, `_ZN7android8String165setToEPKDsm`, `_ZNK7android7String811getBasePathEv`, `_ZNK7android7String811getPathLeafEv`, `_ZNK7android7String816getPathExtensionEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv` (+36 more in diff JSON)
- Symbols changed `system_ext/lib64/libmisurfaceflinger.so`: -exports (213): `_ZN7android20MiSurfaceFlingerImpl10dumpLayersEv`, `_ZN7android20MiSurfaceFlingerImpl10isCastModeEv`, `_ZN7android20MiSurfaceFlingerImpl10onTransactEjRKNS_6ParcelEPS1_i`, `_ZN7android20MiSurfaceFlingerImpl11isLastFrameEv`, `_ZN7android20MiSurfaceFlingerImpl12checkLayerFEEPNS_17compositionengine4impl6OutputE`, `_ZN7android20MiSurfaceFlingerImpl13setIsCastModeEj`, `_ZN7android20MiSurfaceFlingerImpl14setIsLastFrameEj`, `_ZN7android20MiSurfaceFlingerImpl15printLayerStateERKNS_2spINS_5LayerEEEi` (+205 more in diff JSON); +imports (59): `_ZN7android13DisplayDevice19setLimitedFrameRateEf`, `_ZN7android14SurfaceFlinger21getDsiplayinfo2SFAnimERf`, `_ZN7android14SurfaceFlinger24getLatchUnsignaledConfigEv`, `_ZN7android14SurfaceFlinger24scheduleComposite2SFAnimEv`, `_ZN7android14surfaceflinger8frontend14LayerHierarchy13TraversalPath4ROOTE`, `_ZN7android14surfaceflinger8frontend20LayerSnapshotBuilder12getSnapshotsEv`, `_ZN7android14surfaceflinger8frontendlsERNSt3__113basic_ostreamIcNS2_11char_traitsIcEEEERKNS1_19RequestedLayerStateE`, `_ZN7android2ui9TransformC1ERKS1_` (+51 more in diff JSON); +exports (117): `_ZGVN4aidl7android8hardware5power17IPowerHintSession4hashE`, `_ZGVN4aidl7android8hardware5power6IPower4hashE`, `_ZN4aidl7android8hardware5power17IPowerHintSession4hashE`, `_ZN4aidl7android8hardware5power6IPower4hashE`, `_ZN7android11FrameWaiter10dumpStatusERNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEE`, `_ZN7android11FrameWaiter12removeVipPkgENS_7String8E`, `_ZN7android11FrameWaiter13resetVsyncReqEv`, `_ZN7android11FrameWaiter13traverseLayerEPNS_5LayerEPNS_7LayerFEE` (+109 more in diff JSON); -imports (79): `_ZN7android10VectorImplC2ERKS0_`, `_ZN7android13DisplayDevice13setProjectionENS_2ui8RotationENS_4RectES3_`, `_ZN7android14SurfaceFlinger14scheduleCommitENS0_9FrameHintE`, `_ZN7android14SurfaceFlinger19getMaxDisplayBoundsEv`, `_ZN7android14SurfaceFlinger24updatePhaseConfigurationENS_3FpsE`, `_ZN7android14surfaceflinger8frontend18TransactionHandler16getPendingQueuesEv`, `_ZN7android14surfaceflinger8frontend18TransactionHandler16queueTransactionEONS_16TransactionStateE`, `_ZN7android14surfaceflinger8frontend18TransactionHandler19applyFiltersForMiuiERNS2_21TransactionFlushStateE` (+71 more in diff JSON)
- Symbols changed `system/system/lib64/libsensorservice.so`: -exports (245): `_ZN19MiSensorServiceStub14setSensorStateEib`, `_ZN19MiSensorServiceStub19SaveSensorUsageItemEiRKN7android7String8ES3_b`, `_ZN3ndk12BnCInterfaceIN4aidl7android8hardware7sensors16ISensorsCallbackEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl7android8hardware7sensors8ISensorsEE8asBinderEv`, `_ZN3ndk12BpCInterfaceIN4aidl7android8hardware7sensors16ISensorsCallbackEE8asBinderEv`, `_ZN3ndk12BpCInterfaceIN4aidl7android8hardware7sensors8ISensorsEE8asBinderEv`, `_ZN4aidl7android8hardware6common3fmq12MQDescriptorINS1_7sensors5EventENS3_21SynchronizedReadWriteEE14readFromParcelEPK7AParcel`, `_ZN4aidl7android8hardware6common3fmq12MQDescriptorIiNS3_21SynchronizedReadWriteEE14readFromParcelEPK7AParcel` (+237 more in diff JSON); +imports (20): `AIBinder_Class_getDescriptor`, `AIBinder_getClass`, `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN7android4util17ProtoOutputStream5writeEmNSt3__117basic_string_viewIcNS2_11char_traitsIcEEEE`, `_ZNK7android8String168containsEPKDs`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm` (+12 more in diff JSON); +exports (34): `_ZN19MiSensorServiceStub14setSensorStateERKN7android6VectorINS0_8String16EEE`, `_ZN19MiSensorServiceStub19SaveSensorUsageItemEiRKN7android7String8ES3_bii`, `_ZN19MiSensorServiceStub20CleanSensorForMiSsruEPvi`, `_ZN19MiSensorServiceStub24CleanConnectionForMiSsruEPv`, `_ZN3com7android10frameworks13sensorservice5flags9provider_E`, `_ZN7android12SensorDevice23getDynamicSensorHandlesEv`, `_ZN7android12SensorDevice26getHalBypassInjectedEventsEP15sensors_event_tm`, `_ZN7android12SensorDevice32cleanupDisconnectedDynamicSensorEi` (+26 more in diff JSON); -imports (22): `_ZN7android4util17ProtoOutputStream5writeEmNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEE`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKc` (+14 more in diff JSON)
- Symbols changed `system_ext/lib64/libmiuibpfservice.so`: -exports (231): `_ZGVN4Miui3Bpf14MiuiBpfService11BPF_FS_PATHE`, `_ZGVN4Miui3Bpf14MiuiBpfService12PROC_FS_PATHE`, `_ZGVN4Miui3Bpf14MiuiBpfService14MIUI_BPF_READYE`, `_ZGVN4Miui3Bpf14MiuiBpfService16TASK_COMM_PREFIXE`, `_ZGVN4Miui3Bpf14MiuiBpfService16TASK_PPID_PREFIXE`, `_ZGVN4Miui3Bpf14MiuiBpfService18TASK_DMABUF_PREFIXE`, `_ZGVN4Miui3Bpf14MiuiBpfService18TASK_MAPS_TEMPLATEE`, `_ZGVN4Miui3Bpf14MiuiBpfService18TASK_STAT_TEMPLATEE` (+223 more in diff JSON); +imports (30): `_ZNKSt3__14__fs10filesystem18directory_iterator13__dereferenceEv`, `_ZNKSt3__14__fs10filesystem4path10__filenameEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE3putEc`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEE5flushEv` (+22 more in diff JSON); +exports (29): `_ZGVN4Miui3Bpf14MiuiBpfService33DMABUF_BPF_PROCESS_INODE_MAP_PATHE`, `_ZGVN4Miui3Bpf14MiuiBpfService34DMABUF_BPF_PROCESS_MMAP_INFOS_PATHE`, `_ZN17IpcPackageHandler22handleSecondIpcPackageEiPcl`, `_ZN17IpcPackageHandler27handleAllIpcPackageInBufferEiP11BufferState`, `_ZN17IpcPackageHandlerC1ERKNSt3__13mapIjNS0_8functionIFiiPclEEENS0_4lessIjEENS0_9allocatorINS0_4pairIKjS5_EEEEEE`, `_ZN17IpcPackageHandlerC2ERKNSt3__13mapIjNS0_8functionIFiiPclEEENS0_4lessIjEENS0_9allocatorINS0_4pairIKjS5_EEEEEE`, `_ZN21IpcReqCallBackManager9delIpcReqEj`, `_ZN4Miui3Bpf11ReadSymlinkEPKc` (+21 more in diff JSON); -imports (91): `_Unwind_Resume`, `_ZNKSt13runtime_error4whatEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt11logic_errorC2EPKc` (+83 more in diff JSON)
- Symbols changed `system/system/lib64/libchrome.so`: -exports (247): `_ZN4base11TrimStringTINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEENS_13TrimPositionsERKT_NS_16BasicStringPieceIS9_EES8_PS9_`, `_ZN4base11TrimStringTINSt3__112basic_stringItNS_18string16_internals20string16_char_traitsENS1_9allocatorItEEEEEENS_13TrimPositionsERKT_NS_16BasicStringPieceIS9_EES8_PS9_`, `_ZN4base19CollapseWhitespaceTINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEET_RKS8_b`, `_ZN4base19CollapseWhitespaceTINSt3__112basic_stringItNS_18string16_internals20string16_char_traitsENS1_9allocatorItEEEEEET_RKS8_b`, `_ZN4base27DoReplaceMatchesAfterOffsetINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS_16CharacterMatcherIS7_EEEEbPT_mT0_NS_16BasicStringPieceISA_EENS_11ReplaceTypeE`, `_ZN4base27DoReplaceMatchesAfterOffsetINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS_16SubstringMatcherIS7_EEEEbPT_mT0_NS_16BasicStringPieceISA_EENS_11ReplaceTypeE`, `_ZN4base27DoReplaceMatchesAfterOffsetINSt3__112basic_stringItNS_18string16_internals20string16_char_traitsENS1_9allocatorItEEEENS_16CharacterMatcherIS7_EEEEbPT_mT0_NS_16BasicStringPieceISA_EENS_11ReplaceTypeE`, `_ZN4base27DoReplaceMatchesAfterOffsetINSt3__112basic_stringItNS_18string16_internals20string16_char_traitsENS1_9allocatorItEEEENS_16SubstringMatcherIS7_EEEEbPT_mT0_NS_16BasicStringPieceISA_EENS_11ReplaceTypeE` (+239 more in diff JSON); +imports (14): `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEE`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTTNSt3__119basic_istringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+6 more in diff JSON); +exports (6): `_ZNSt3__112basic_stringItN4base18string16_internals20string16_char_traitsENS_9allocatorItEEE14__assign_shortEPKtm`, `_ZNSt3__112basic_stringItN4base18string16_internals20string16_char_traitsENS_9allocatorItEEE17__assign_externalEPKt`, `_ZNSt3__112basic_stringItN4base18string16_internals20string16_char_traitsENS_9allocatorItEEE17__assign_externalEPKtm`, `_ZNSt3__112basic_stringItN4base18string16_internals20string16_char_traitsENS_9allocatorItEEE25__init_copy_ctor_externalEPKtm`, `_ZNSt3__112basic_stringItN4base18string16_internals20string16_char_traitsENS_9allocatorItEEE26__erase_external_with_moveEmm`, `_ZNSt3__119piecewise_constructE`; -imports (50): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE12find_last_ofEPKcmm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE13find_first_ofEPKcmm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEPKcmm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5rfindEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv` (+42 more in diff JSON)
- Symbols changed `system_ext/lib64/miui_f2fs_io.so`: -exports (252): `__seg_info_from_raw_sit`, `addrs_per_block`, `addrs_per_inode`, `blocks_count`, `build_nat_area_bitmap`, `build_node_manager`, `build_sit_area_bitmap`, `build_sit_info` (+244 more in diff JSON); +imports (1): `strcat`; -imports (62): `__cxa_atexit`, `__errno`, `__memcpy_chk`, `__open_2`, `__read_chk`, `__readlink_chk`, `__strlen_chk`, `__strncpy_chk2` (+54 more in diff JSON)
- Symbols changed `system/system/lib64/libmediadrm.so`: -exports (207): `_ZN3ndk12BnCInterfaceIN4aidl7android5media22IResourceManagerClientEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl7android5media23IResourceManagerServiceEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl7android8hardware3drm18IDrmPluginListenerEE8asBinderEv`, `_ZN3ndk12BpCInterfaceIN4aidl7android5media22IResourceManagerClientEE8asBinderEv`, `_ZN3ndk12BpCInterfaceIN4aidl7android5media23IResourceManagerServiceEE8asBinderEv`, `_ZN7android2spINS_17DrmSessionManagerEED2Ev`, `_ZN7android4ListINS_6VectorIhEEEaSERKS3_`, `_ZN7android8DrmUtils11LogToBufferIJEEEv19android_LogPriorityPKcDpT_` (+199 more in diff JSON); +imports (33): `AIBinder_Class_getDescriptor`, `AIBinder_DeathRecipient_setOnUnlinked`, `AIBinder_getClass`, `_ZN7android7RefBase12weakref_type18incWeakRequireWeakEPKv`, `_ZNK7android7RefBase11getWeakRefsEv`, `_ZNSt13exception_ptrD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm` (+25 more in diff JSON); +exports (6): `_ZN7android17DrmSessionManager22BinderUnlinkedCallbackEPv`, `_ZN7android17DrmSessionManager24reRegisterAllResources_lEv`, `_ZN7android17DrmSessionManager26ResourceManagerServiceDiedEPv`, `_ZN7android17DrmSessionManager27getResourceManagerService_lEv`, `_ZNSt3__119piecewise_constructE`, `_ZTVNSt3__120__shared_ptr_pointerIPN3ndk13SharedRefBaseENS_10shared_ptrIS2_E27__shared_ptr_default_deleteIS2_S2_EENS_9allocatorIS2_EEEE`; -imports (37): `AServiceManager_getService`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_out_of_rangeEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5eraseEmm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc` (+29 more in diff JSON)
- Symbols changed `system_ext/lib64/libsurfaceflingerinsptr.so`: -exports (229): `_ZN7android16SurfaceInspector12sVsyncPeriodE`, `_ZN7android16SurfaceInspector14noRefreshStateEl`, `_ZN7android16SurfaceInspector17checkFrameDroppedEl`, `_ZN7android16SurfaceInspector17markBufferLatchedEv`, `_ZN7android16SurfaceInspector17updateFrameRecordEii`, `_ZN7android16SurfaceInspector18dropRecordToStringEv`, `_ZN7android16SurfaceInspector20checkConsumerDroppedEll`, `_ZN7android16SurfaceInspector20checkProducerDroppedEl` (+221 more in diff JSON); +imports (9): `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZTTNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEE`, `_ZTVNSt3__114basic_ifstreamIcNS_11char_traitsIcEEEE` (+1 more in diff JSON); +exports (7): `_ZNSt3__119piecewise_constructE`, `_ZTISt12out_of_range`, `_ZTISt20bad_array_new_length`, `_ZTISt9bad_alloc`, `_ZTSSt12out_of_range`, `_ZTSSt20bad_array_new_length`, `_ZTSSt9bad_alloc`; -imports (87): `_ZN4Json11writeStringERKNS_12StreamWriter7FactoryERKNS_5ValueE`, `_ZN4Json19StreamWriterBuilderC1Ev`, `_ZN4Json19StreamWriterBuilderD1Ev`, `_ZN4Json5ValueC1ENS_9ValueTypeE`, `_ZN4Json5ValueC1EPKc`, `_ZN4Json5ValueC1Ei`, `_ZN4Json5ValueC1El`, `_ZN4Json5ValueC1Em` (+79 more in diff JSON)
- Symbols changed `system/system/lib64/libsocket2.dylib.so`: -exports (190): `_RNvMCsgVGA9ild3FP_7socket2NtB2_6Domain11for_address`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket10accept_raw`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket10local_addr`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket13recv_vectored`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket13send_vectored`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket15connect_timeout`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket15recv_with_flags`, `_RNvMNtCsgVGA9ild3FP_7socket26socketNtB2_6Socket15send_with_flags` (+182 more in diff JSON); +imports (40): `_RNvMNtCsgTLuu8FROG9_3std4timeNtB2_7Instant3now`, `_RNvMNtCsgTLuu8FROG9_3std4timeNtB2_7Instant7elapsed`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct5field`, `_RNvMs1_NtNtCsbEj9qdI97k2_4core3fmt8buildersNtB5_11DebugStruct6finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter10debug_list`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter12debug_struct`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter25debug_tuple_field1_finish`, `_RNvMs5_NtCsbEj9qdI97k2_4core3fmtNtB5_9Formatter3pad` (+32 more in diff JSON); +exports (186): `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket10accept_raw`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket10local_addr`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket11nonblocking`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket11peek_sender`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket13recv_vectored`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket13send_vectored`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket15connect_timeout`, `_RNvMNtCs873kPRbPKyo_7socket26socketNtB2_6Socket15recv_with_flags` (+178 more in diff JSON); -imports (72): `_RNvMNtCsgEvhZdlx7kS_3std4timeNtB2_7Instant3now`, `_RNvMNtCsgEvhZdlx7kS_3std4timeNtB2_7Instant7elapsed`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV62ip`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV63new`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV64port`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV68flowinfo`, `_RNvMs0_NtNtCsgEvhZdlx7kS_3std3net11socket_addrNtB5_12SocketAddrV68scope_id`, `_RNvMs1_NtNtCshYZxXgsOdMC_4core3fmt8buildersNtB5_11DebugStruct5field` (+64 more in diff JSON)
- Symbols changed `system/system/bin/surfaceflinger`: -exports (26): `_ZN3ndk12BnCInterfaceIN4aidl6vendor8mediatek9framework9mtksf_ext10IMtkSF_extEE8asBinderEv`, `_ZN7android3gui17BpSurfaceComposer13createDisplayERKNSt3__112basic_stringIcNS2_11char_traitsIcEENS2_9allocatorIcEEEEbfPNS_2spINS_7IBinderEEE`, `_ZN7android3gui17BpSurfaceComposer14destroyDisplayERKNS_2spINS_7IBinderEEE`, `_ZN7android3gui17BpSurfaceComposer17getLayerDebugInfoEPNSt3__16vectorINS0_14LayerDebugInfoENS2_9allocatorIS4_EEEE`, `_ZN7android3gui17BpSurfaceComposer18captureDisplayByIdElRKNS_2spINS0_22IScreenCaptureListenerEEE`, `_ZN7android3gui17BpSurfaceComposer18getColorManagementEPb`, `_ZN7android3gui17BpSurfaceComposer20setOverrideFrameRateEif`, `_ZN7android3gui24BpDisplayEventConnection14setVsyncRateMiEi` (+18 more in diff JSON); +imports (200): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN7android14LooperCallbackD0Ev`, `_ZN7android14LooperCallbackD1Ev`, `_ZN7android14LooperCallbackD2Ev`, `_ZN7android20DisplayEventReceiver12setVsyncRateEj`, `_ZN7android20DisplayEventReceiver16requestNextVsyncEv`, `_ZN7android20DisplayEventReceiver9getEventsEPNS0_5EventEm`, `_ZN7android20DisplayEventReceiverC1ENS_3gui16ISurfaceComposer11VsyncSourceENS_3ftl5FlagsINS2_17EventRegistrationEEERKNS_2spINS_7IBinderEEE` (+192 more in diff JSON); +exports (490): `_ZGVN4aidl7android8hardware5power17IPowerHintSession4hashE`, `_ZGVN4aidl7android8hardware5power6IPower4hashE`, `_ZN3com7android8graphics14surfaceflinger5flags9provider_E`, `_ZN4aidl7android8hardware5power17IPowerHintSession4hashE`, `_ZN4aidl7android8hardware5power6IPower4hashE`, `_ZN7android10frameworks14displayservice4V1_014IEventCallback10descriptorE`, `_ZN7android10frameworks14displayservice4V1_014IEventCallback10getServiceERKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEEb`, `_ZN7android10frameworks14displayservice4V1_014IEventCallback11linkToDeathERKNS_2spINS_8hardware20hidl_death_recipientEEEm` (+482 more in diff JSON); -imports (31): `_ZN7android10frameworks14displayservice4V1_015IDisplayService17registerAsServiceERKNSt3__112basic_stringIcNS4_11char_traitsIcEENS4_9allocatorIcEEEE`, `_ZN7android18SfCpuPolicyAdapter17foregroundEnabledEv`, `_ZN7android18SfCpuPolicyAdapter9isEnabledEv`, `_ZN7android3gui20IWindowInfosListener11asInterfaceERKNS_2spINS_7IBinderEEE`, `_ZN7android3gui21IWindowInfosPublisher11asInterfaceERKNS_2spINS_7IBinderEEE`, `_ZN7android6Region14INVALID_REGIONE`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc` (+23 more in diff JSON)
- Symbols changed `system/system/lib64/libhidlbase.so`: -exports (200): `_ZN7android2spINS_4hidl4base4V1_05IBaseEEaSEOS5_`, `_ZN7android2spINS_4hidl7manager4V1_020IServiceNotificationEEaSEOS5_`, `_ZN7android2spINS_4hidl7manager4V1_215IClientCallbackEEaSEOS5_`, `_ZN7android2spINS_8hardware25PassthroughServiceManagerEED2Ev`, `_ZN7android8hardware10fromBinderINS_4hidl4base4V1_05IBaseENS4_8BpHwBaseENS4_8BnHwBaseEEENS_2spIT_EERKNS8_INS0_7IBinderEEE`, `_ZN7android8hardware10fromBinderINS_4hidl7manager4V1_020IServiceNotificationENS4_23BpHwServiceNotificationENS4_23BnHwServiceNotificationEEENS_2spIT_EERKNS8_INS0_7IBinderEEE`, `_ZN7android8hardware10fromBinderINS_4hidl7manager4V1_215IClientCallbackENS4_18BpHwClientCallbackENS4_18BnHwClientCallbackEEENS_2spIT_EERKNS8_INS0_7IBinderEEE`, `_ZN7android8hardware10fromBinderINS_4hidl7manager4V1_215IServiceManagerENS4_18BpHwServiceManagerENS4_18BnHwServiceManagerEEENS_2spIT_EERKNS8_INS0_7IBinderEEE` (+192 more in diff JSON); +imports (15): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE21__grow_by_and_replaceEmmmmmmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6__initEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC2ERKS5_mmRKS4_`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE4openEPKcj`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__122__libcpp_verbose_abortEPKcz` (+7 more in diff JSON); +exports (15): `_ZN7android8hardware15isHidlSupportedEv`, `_ZN7android8hardware27isHwbinderSupportedBlockingEv`, `_ZNSt3__119piecewise_constructE`, `_ZTCN7android4hidl7manager4V1_016BsServiceManagerE0_NS0_4base4V1_05IBaseE`, `_ZTCN7android4hidl7manager4V1_021BsServiceNotificationE0_NS0_4base4V1_05IBaseE`, `_ZTCN7android4hidl7manager4V1_116BsServiceManagerE0_NS0_4base4V1_05IBaseE`, `_ZTCN7android4hidl7manager4V1_116BsServiceManagerE0_NS1_4V1_015IServiceManagerE`, `_ZTCN7android4hidl7manager4V1_216BsClientCallbackE0_NS0_4base4V1_05IBaseE` (+7 more in diff JSON); -imports (26): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_` (+18 more in diff JSON)
- Symbols changed `system/system/lib64/libprocessgroup.so`: -exports (192): `_Z15SetTaskProfilesiNSt3__14spanIKNS_17basic_string_viewIcNS_11char_traitsIcEEEELln1EEEb`, `_Z18SetProcessProfilesjiNSt3__14spanIKNS_17basic_string_viewIcNS_11char_traitsIcEEEELln1EEE`, `_Z30removeAllProcessGroupsInternalb`, `_ZN12TaskProfiles15SetTaskProfilesINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbiNS1_4spanIKT_Lln1EEEb`, `_ZN12TaskProfiles15SetTaskProfilesINSt3__117basic_string_viewIcNS1_11char_traitsIcEEEEEEbiNS1_4spanIKT_Lln1EEEb`, `_ZN12TaskProfiles15SetUserProfilesINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbjNS1_4spanIKT_Lln1EEEb`, `_ZN12TaskProfiles18SetProcessProfilesINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbjiNS1_4spanIKT_Lln1EEEb`, `_ZN12TaskProfiles18SetProcessProfilesINSt3__117basic_string_viewIcNS1_11char_traitsIcEEEEEEbjiNS1_4spanIKT_Lln1EEEb` (+184 more in diff JSON); +imports (12): `_ZNSt3__111__call_onceERVmPvPFvS2_E`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEElsEx`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__119basic_istringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+4 more in diff JSON); +exports (15): `_Z15SetTaskProfilesiNSt3__14spanIKNS_17basic_string_viewIcNS_11char_traitsIcEEEELm18446744073709551615EEEb`, `_Z16ConvertUidToPathPKcj`, `_Z18SetProcessProfilesjiNSt3__14spanIKNS_17basic_string_viewIcNS_11char_traitsIcEEEELm18446744073709551615EEE`, `_Z19ConvertUidPidToPathPKcji`, `_ZN12TaskProfiles15SetTaskProfilesINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbiNS1_4spanIKT_Lm18446744073709551615EEEb`, `_ZN12TaskProfiles15SetTaskProfilesINSt3__117basic_string_viewIcNS1_11char_traitsIcEEEEEEbiNS1_4spanIKT_Lm18446744073709551615EEEb`, `_ZN12TaskProfiles15SetUserProfilesINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbjNS1_4spanIKT_Lm18446744073709551615EEEb`, `_ZN12TaskProfiles18SetProcessProfilesINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbjiNS1_4spanIKT_Lm18446744073709551615EEEb` (+7 more in diff JSON); -imports (41): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5eraseEmm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc` (+33 more in diff JSON)
- Symbols changed `system/system/lib64/android.hardware.gnss-V3-cpp.so`: -exports (193): `_ZN7android11BnInterfaceINS_8hardware4gnss10IGnssDebugEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss13IGnssBatchingEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss13IGnssCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss13IGnssGeofenceEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss14IAGnssCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss16IGnssAntennaInfoEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss17IAGnssRilCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_8hardware4gnss17IGnssPsdsCallbackEE10onAsBinderEv` (+185 more in diff JSON); +imports (4): `_ZN7android6binder2os11trace_beginEmPKc`, `_ZN7android6binder2os9trace_endEm`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `memmove`; +exports (156): `_ZGVN7android8hardware4gnss10IGnssDebug4HASHE`, `_ZGVN7android8hardware4gnss13IGnssBatching4HASHE`, `_ZGVN7android8hardware4gnss13IGnssCallback4HASHE`, `_ZGVN7android8hardware4gnss13IGnssGeofence4HASHE`, `_ZGVN7android8hardware4gnss14IAGnssCallback4HASHE`, `_ZGVN7android8hardware4gnss16IGnssAntennaInfo4HASHE`, `_ZGVN7android8hardware4gnss17IAGnssRilCallback4HASHE`, `_ZGVN7android8hardware4gnss17IGnssPsdsCallback4HASHE` (+148 more in diff JSON); -imports (9): `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_`, `abort`, `memcpy` (+1 more in diff JSON)
- Symbols changed `system_ext/lib64/libfsutils.so`: -exports (192): `_ZNKSt3__110__back_refIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__110__l_anchorIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__110__r_anchorIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__alternateIcE12__exec_splitEbRNS_7__stateIcEE`, `_ZNKSt3__111__alternateIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__end_stateIcE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__lookaheadIcNS_12regex_traitsIcEEE6__execERNS_7__stateIcEE`, `_ZNKSt3__111__match_anyIcE6__execERNS_7__stateIcEE` (+184 more in diff JSON); +imports (5): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZNSt3__14__fs10filesystem14__read_symlinkERKNS1_4pathEPNS_10error_codeE`, `_ZNSt3__14__fs10filesystem16__symlink_statusERKNS1_4pathEPNS_10error_codeE`, `memchr`; +exports (3): `_ZTVNSt3__120__l_anchor_multilineIcEE`, `_ZTVNSt3__120__r_anchor_multilineIcEE`, `_ZTVNSt3__120__shared_ptr_pointerIPNS_13__empty_stateIcEENS_10shared_ptrIS2_E27__shared_ptr_default_deleteIS2_S2_EENS_9allocatorIS2_EEEE`; -imports (67): `_Unwind_Resume`, `_ZNKSt13runtime_error4whatEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5rfindEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt11logic_errorC2EPKc` (+59 more in diff JSON)
- Symbols changed `system/system/lib64/libpowermanager.so`: -exports (122): `_ZN7android11BnInterfaceINS_2os12IHintManagerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os12IHintSessionEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os13IPowerManagerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os15IThermalServiceEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os17IWakeLockCallbackEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os21IThermalEventListenerEE10onAsBinderEv`, `_ZN7android11BnInterfaceINS_2os22IThermalStatusListenerEE10onAsBinderEv`, `_ZN7android22waitForDeclaredServiceINS_8hardware5power6IPowerEEENS_2spIT_EERKNS_8String16E` (+114 more in diff JSON); +imports (73): `AIBinder_Class_define`, `AIBinder_Class_getDescriptor`, `AIBinder_Class_setHandleShellCommand`, `AIBinder_Class_setOnDump`, `AIBinder_Weak_delete`, `AIBinder_Weak_new`, `AIBinder_Weak_promote`, `AIBinder_associateClass` (+65 more in diff JSON); +exports (133): `_ZGVN4aidl7android8hardware5power17IPowerHintSession4hashE`, `_ZGVN4aidl7android8hardware5power6IPower4hashE`, `_ZN3ndk38AParcel_readStdVectorParcelableElementIN4aidl7android8hardware5power12WorkDurationEEEiPK7AParcelPvm`, `_ZN3ndk39AParcel_writeStdVectorParcelableElementIN4aidl7android8hardware5power12WorkDurationEEEiP7AParcelPKvm`, `_ZN4aidl7android2os12IHintManager10descriptorE`, `_ZN4aidl7android2os12IHintManager10fromBinderERKN3ndk10SpAIBinderE`, `_ZN4aidl7android2os12IHintManager12default_implE`, `_ZN4aidl7android2os12IHintManager13writeToParcelEP7AParcelRKNSt3__110shared_ptrIS2_EE` (+125 more in diff JSON); -imports (14): `_ZN7android14statusToStringEi`, `_ZN7android21defaultServiceManagerEv`, `_ZN7android6Parcel16writeInt64VectorERKNSt3__16vectorIlNS1_9allocatorIlEEEE`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZN7android8String166appendERKS0_`, `_ZN7android8hardware5power6IPower10descriptorE`, `_ZN7android8hardware5power6IPower11asInterfaceERKNS_2spINS_7IBinderEEE` (+6 more in diff JSON)
- Symbols changed `system/system/bin/netd`: -exports (182): `_Z29MDnsSdListenerResolveCallbackP16_DNSServiceRef_tjjiPKcS2_ttPKhPv`, `_Z30MDnsSdListenerDiscoverCallbackP16_DNSServiceRef_tjjiPKcS2_S2_Pv`, `_Z30MDnsSdListenerRegisterCallbackP16_DNSServiceRef_tjiPKcS2_S2_Pv`, `_Z33MDnsSdListenerGetAddrInfoCallbackP16_DNSServiceRef_tjjiPKcPK8sockaddrjPv`, `_ZN14MDnsSdListener10stopDaemonEv`, `_ZN14MDnsSdListener11getAddrInfoEijjPKc`, `_ZN14MDnsSdListener11startDaemonEv`, `_ZN14MDnsSdListener14resolveServiceEijPKcS1_S1_` (+174 more in diff JSON); +imports (13): `_ZN3fmt3v107vformatENS0_17basic_string_viewIcEENS0_17basic_format_argsINS0_20basic_format_contextINS0_8appenderEcEEEE`, `_ZN7android4base15WaitForPropertyERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEES9_NS1_6chrono8durationIxNS1_5ratioILl1ELl1000EEEEE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__113random_deviceC2ERKNS_12basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__118basic_stringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE` (+5 more in diff JSON); +exports (28): `_ZGVN7android3net29INetdUnsolicitedEventListener4HASHE`, `_ZGVN7android3net4mdns4aidl18IMDnsEventListener4HASHE`, `_ZGVN7android3net4mdns4aidl5IMDns4HASHE`, `_ZGVN7android3net5INetd4HASHE`, `_ZGVN7android3net7metrics18INetdEventListener4HASHE`, `_ZN7android3net17NetdNativeService30networkAllowBypassVpnOnNetworkEbii`, `_ZN7android3net17NetworkController11denyProtectEjj`, `_ZN7android3net17NetworkController12allowProtectEjj` (+20 more in diff JSON); -imports (57): `DNSServiceBrowse`, `DNSServiceGetAddrInfo`, `DNSServiceProcessResult`, `DNSServiceRefDeallocate`, `DNSServiceRefSockFD`, `DNSServiceRegister`, `DNSServiceResolve`, `_ZN3fmt2v76detail7vformatENS0_17basic_string_viewIcEENS0_11format_argsE` (+49 more in diff JSON)
- Symbols changed `system_ext/bin/hypsys_system`: -exports (151): `_ZN3ndk12BnCInterfaceIN4aidl6xiaomi6system6hypsys6common10IHypSysSsiEE8asBinderEv`, `_ZN3ndk12BnCInterfaceIN4aidl6xiaomi6system6hypsys6common14IHypSysSsiIntlEE8asBinderEv`, `_ZN7android11BnInterfaceIN4miui5mqsas10IMQSNativeEE10onAsBinderEv`, `_ZN7android2spIN4miui5mqsas18ITcpStatusListenerEED2Ev`, `_ZN7android2spIN4miui5mqsas22ICnssStatisticListenerEED2Ev`, `_ZN7android2spINS_4hidl6memory4V1_07IMemoryEEaSEOS5_`, `_ZNK7android6VectorINS_8String16EE10do_destroyEPvm`, `_ZNK7android6VectorINS_8String16EE12do_constructEPvm` (+143 more in diff JSON); +imports (39): `SHA1_Final`, `SHA1_Init`, `SHA1_Update`, `_ZN4Json11writeStringERKNS_12StreamWriter7FactoryERKNS_5ValueE`, `_ZN4Json19StreamWriterBuilderC1Ev`, `_ZN4Json19StreamWriterBuilderD1Ev`, `_ZN4Json5ValueC1Ej`, `_ZN7android7MiEvent6putIntERKNSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEi` (+31 more in diff JSON); +exports (14): `_ZNSt3__119piecewise_constructE`, `_ZTINSt3__117bad_function_callE`, `_ZTISt12out_of_range`, `_ZTISt20bad_array_new_length`, `_ZTISt9bad_alloc`, `_ZTSNSt3__117bad_function_callE`, `_ZTSSt12out_of_range`, `_ZTSSt20bad_array_new_length` (+6 more in diff JSON); -imports (36): `_ZN7android14sp_report_raceEv`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4copyEPcmm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE5rfindEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE` (+28 more in diff JSON)
- Symbols changed `system/system/bin/prng_seeder`: +imports (186): `_RNvCsdwdzENPtSFC_6logger4init`, `_RNvCsjAMJlNX3Vu5_3log17___private_api_log`, `_RNvCsjAMJlNX3Vu5_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMCsfokiJt4va9L_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMNtCs4Lia0CjfQRv_6anyhow3fmtNtNtB4_5error9ErrorImpl5debug`, `_RNvMNtNtCs4n2JulaOD7q_5tokio2fs4fileNtB2_4File8from_std`, `_RNvMNtNtCs4n2JulaOD7q_5tokio4sync7oneshotNtB2_4Task9drop_task`, `_RNvMNtNtCs4n2JulaOD7q_5tokio7runtime7builderNtB2_7Builder18new_current_thread` (+178 more in diff JSON); -imports (242): `_RNvCs3bKEajJ5F5z_6logger4init`, `_RNvCsETvxfMww66_3log17___private_api_log`, `_RNvCsETvxfMww66_3log20MAX_LOG_LEVEL_FILTER`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs6cursor`, `_RNvMCs3ABAPsSjTUH_8clap_lexNtB2_7RawArgs7next_os`, `_RNvMCs3bKEajJ5F5z_6loggerNtB2_6Config14with_min_level`, `_RNvMNtCshSOJzqOj3VS_6anyhow3fmtNtNtB4_5error9ErrorImpl5debug`, `_RNvMNtNtCsfNI99E4pgEX_4clap4util2idNtB2_2Id6as_str` (+234 more in diff JSON)
- Symbols changed `system_ext/lib64/libmvpuop25_mtk_cv.mtk.so`: -exports (186): `FAST9_u8f32u16_l1_l1_bin`, `FAST9_u8f32u16_l1_l2_bin`, `FAST9_u8s32s32_l1_l1_bin`, `FAST9_u8s32s32_l1_l2_bin`, `_ZN10MvpuSchema17CreateCastOptionsERN11flatbuffers17FlatBufferBuilderENS_10TensorTypeES3_`, `_ZN10MvpuSchema19CreateConv2DOptionsERN11flatbuffers17FlatBufferBuilderENS0_6OffsetINS_7PaddingEEEiiNS_22ActivationFunctionTypeEii`, `_ZN10MvpuSchema19CreatePool2DOptionsERN11flatbuffers17FlatBufferBuilderENS0_6OffsetINS_7PaddingEEEiiiiNS_22ActivationFunctionTypeE`, `_ZN10MvpuSchema21CreateSkipGramOptionsERN11flatbuffers17FlatBufferBuilderEiib` (+178 more in diff JSON); +exports (242): `_Z39clSetProfilingBufferSizeMTKMEXT_SYS_PUBP13_cl_device_idj`, `_ZN10MvpuSchema15CreateIfOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEEii`, `_ZN10MvpuSchema17CreateCastOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEENS_10TensorTypeES4_`, `_ZN10MvpuSchema17CreateLSTMOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEENS_22ActivationFunctionTypeEffNS_14LSTMKernelTypeE`, `_ZN10MvpuSchema17CreatePackOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEEii`, `_ZN10MvpuSchema17CreateSVDFOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEEiNS_22ActivationFunctionTypeE`, `_ZN10MvpuSchema18CreateWhileOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEEii`, `_ZN10MvpuSchema19CreateConv2DOptionsERN11flatbuffers21FlatBufferBuilderImplILb0EEENS0_6OffsetINS_7PaddingEEEiiNS_22ActivationFunctionTypeEii` (+234 more in diff JSON)
- Symbols changed `system/system/bin/credstore`: -exports (118): `_ZN6cppbor11prettyPrintERKNSt3__16vectorIhNS0_9allocatorIhEEEEmRKNS1_INS0_12basic_stringIcNS0_11char_traitsIcEENS2_IcEEEENS2_ISB_EEEE`, `_ZN6cppbor14parseWithViewsEPKhS1_`, `_ZN6cppbor14parseWithViewsEPKhS1_PNS_11ParseClientE`, `_ZN6cppbor23recursivelyCanonicalizeERNSt3__110unique_ptrINS_4ItemENS0_14default_deleteIS2_EEEE`, `_ZN6cppbor4NintC2El`, `_ZN6cppbor5parseEPKhS1_PNS_11ParseClientE`, `_ZN6cppbor7details8makeItemIPKcEENSt3__110unique_ptrINS_4ItemENS4_14default_deleteIS6_EEEET_`, `_ZN7android8hardware8security7keymint10DeviceInfo14readFromParcelEPKNS_6ParcelE` (+110 more in diff JSON); +imports (68): `ASN1_BOOLEAN_it`, `ASN1_ENUMERATED_it`, `ASN1_INTEGER_it`, `ASN1_NULL_it`, `ASN1_OCTET_STRING_it`, `ASN1_STRING_free`, `ASN1_TIME_set`, `BN_dec2bn` (+60 more in diff JSON); +exports (2): `_ZNSt3__119piecewise_constructE`, `_ZTVN7android6VectorINS_8String16EEE`; -imports (71): `_ZN7android6Parcel16writeNoExceptionEv`, `_ZN7android6binder10atrace_endEm`, `_ZN7android6binder12atrace_beginEmPKc`, `_ZN7android8hardware8identity7support11chunkVectorERKNSt3__16vectorIhNS3_9allocatorIhEEEEm`, `_ZN7android8hardware8identity7support18ecKeyPairGetPkcs12ERKNSt3__16vectorIhNS3_9allocatorIhEEEERKNS3_12basic_stringIcNS3_11char_traitsIcEENS5_IcEEEESG_SG_SG_ll`, `_ZN7android8hardware8identity7support20certificateChainJoinERKNSt3__16vectorINS4_IhNS3_9allocatorIhEEEENS5_IS7_EEEE`, `_ZN7android8hardware8identity7support9encodeHexERKNSt3__112basic_stringIcNS3_11char_traitsIcEENS3_9allocatorIcEEEE`, `_ZN7android8internal9Stability9markVintfEPNS_7IBinderE` (+63 more in diff JSON)
- Symbols changed `system/system/lib64/libvibratorservice.so`: -exports (168): `_ZN7android11BnInterfaceINS_8hardware8vibrator17IVibratorCallbackEE10onAsBinderEv`, `_ZN7android17checkVintfServiceINS_8hardware8vibrator9IVibratorEEENS_2spIT_EERKNS_8String16E`, `_ZN7android20checkDeclaredServiceINS_8hardware8vibrator16IVibratorManagerEEENS_2spIT_EERKNS_8String16E`, `_ZN7android20checkDeclaredServiceINS_8hardware8vibrator9IVibratorEEENS_2spIT_EERKNS_8String16E`, `_ZN7android22waitForDeclaredServiceINS_8hardware8vibrator16IVibratorManagerEEENS_2spIT_EERKNS_8String16E`, `_ZN7android22waitForDeclaredServiceINS_8hardware8vibrator9IVibratorEEENS_2spIT_EERKNS_8String16E`, `_ZN7android8vibrator14HidlHalWrapperINS_8hardware8vibrator4V1_09IVibratorEE12setAmplitudeEf`, `_ZN7android8vibrator14HidlHalWrapperINS_8hardware8vibrator4V1_09IVibratorEE12tryReconnectEv` (+160 more in diff JSON); +imports (13): `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEED2Ev`, `_ZNSt3__122__libcpp_verbose_abortEPKcz`, `_ZTTNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZTVNSt3__119basic_ostringstreamIcNS_11char_traitsIcEENS_9allocatorIcEEEE`, `_ZThn8_N7android8hardware8vibrator18BnVibratorCallback10onTransactEjRKNS_6ParcelEPS3_j`, `__cxa_atexit` (+5 more in diff JSON); +exports (25): `_ZGVN7android8hardware8vibrator16IVibratorManager4HASHE`, `_ZGVN7android8hardware8vibrator17IVibratorCallback4HASHE`, `_ZGVN7android8hardware8vibrator9IVibrator4HASHE`, `_ZN7android8hardware8vibrator16IVibratorManager4HASHE`, `_ZN7android8hardware8vibrator17IVibratorCallback4HASHE`, `_ZN7android8hardware8vibrator9IVibrator4HASHE`, `_ZNK7android8vibrator15DelayedCallback28getWaitForExpirationDurationEv`, `_ZNSt3__119piecewise_constructE` (+17 more in diff JSON); -imports (21): `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEED0Ev`, `_ZNSt3__113basic_ostreamIcNS_11char_traitsIcEEED1Ev` (+13 more in diff JSON)
- Symbols changed `system/system/lib64/libultrahdr.so`: -exports (153): `_ZN7android8ultrahdr10DataStruct15getBytesWrittenEv`, `_ZN7android8ultrahdr10DataStruct5writeEPKvi`, `_ZN7android8ultrahdr10DataStruct6write8Eh`, `_ZN7android8ultrahdr10DataStruct7getDataEv`, `_ZN7android8ultrahdr10DataStruct7write16Et`, `_ZN7android8ultrahdr10DataStruct7write32Ej`, `_ZN7android8ultrahdr10DataStruct9getLengthEv`, `_ZN7android8ultrahdr10DataStructC1Ei` (+145 more in diff JSON); +imports (24): `_ZN22photos_editing_formats8image_io14MessageHandler16SetMessageWriterENSt3__110unique_ptrINS0_13MessageWriterENS2_14default_deleteIS4_EEEE`, `_ZN8ultrahdr17JpegDecoderHelper15decompressImageEPKviNS_13decode_mode_tE`, `_ZN8ultrahdr17JpegEncoderHelper13compressImageEPPKhPKmii12uhdr_img_fmtiPKvj`, `_ZNK22photos_editing_formats8image_io13MessageWriter15GetTypeCategoryENS0_7Message4TypeE`, `_ZNK22photos_editing_formats8image_io13MessageWriter18GetTypeDescriptionENS0_7Message4TypeEi`, `_ZNK22photos_editing_formats8image_io13MessageWriter19GetFormattedMessageERKNS0_7MessageE`, `_ZNKSt3__119__shared_weak_count13__get_deleterERKSt9type_info`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm` (+16 more in diff JSON); +exports (267): `_Z20uhdr_add_effect_cropP18uhdr_codec_privateiiii`, `_Z21map_cg_to_internal_cg16uhdr_color_gamut`, `_Z21map_ct_to_internal_ct19uhdr_color_transfer`, `_Z21map_internal_cg_to_cgN8ultrahdr20ultrahdr_color_gamutE`, `_Z22uhdr_add_effect_mirrorP18uhdr_codec_private21uhdr_mirror_direction`, `_Z22uhdr_add_effect_resizeP18uhdr_codec_privateii`, `_Z22uhdr_add_effect_rotateP18uhdr_codec_privatei`, `_Z33map_ct_fmt_to_internal_output_fmt19uhdr_color_transfer12uhdr_img_fmt` (+259 more in diff JSON); -imports (61): `_ZN7android14sp_report_raceEv`, `_ZN7android7RefBase10onFirstRefEv`, `_ZN7android7RefBase13onLastWeakRefEPKv`, `_ZN7android7RefBase15onLastStrongRefEPKv`, `_ZN7android7RefBase20onIncStrongAttemptedEjPKv`, `_ZN7android7RefBaseC2Ev`, `_ZN7android7RefBaseD2Ev`, `_ZN7android8ultrahdr17JpegDecoderHelper10getEXIFPtrEv` (+53 more in diff JSON)
- Symbols changed `system/system/lib64/libcodec2_client.so`: -exports (23): `_ZN7android12Codec2Client8ListenerD0Ev`, `_ZN7android12Codec2Client8ListenerD1Ev`, `_ZN7android12Codec2Client8ListenerD2Ev`, `_ZNK7android12Codec2Client10getBase1_0Ev`, `_ZNK7android12Codec2Client10getBase1_1Ev`, `_ZNK7android12Codec2Client10getBase1_2Ev`, `_ZNK7android12Codec2Client7getBaseEv`, `_ZNKSt3__115basic_stringbufIcNS_11char_traitsIcEENS_9allocatorIcEEE3strEv` (+15 more in diff JSON); +imports (154): `AHardwareBuffer_acquire`, `AHardwareBuffer_allocate`, `AHardwareBuffer_createFromHandle`, `AHardwareBuffer_describe`, `AHardwareBuffer_getId`, `AHardwareBuffer_getNativeHandle`, `AHardwareBuffer_release`, `AIBinder_DeathRecipient_new` (+146 more in diff JSON); +exports (124): `_ZGVN4aidl7android8hardware5media11bufferpool211IConnection4hashE`, `_ZGVN4aidl7android8hardware5media11bufferpool214IClientManager4hashE`, `_ZGVN4aidl7android8hardware5media11bufferpool29IAccessor4hashE`, `_ZGVN4aidl7android8hardware5media11bufferpool29IObserver4hashE`, `_ZGVN4aidl7android8hardware5media2c210IComponent4hashE`, `_ZGVN4aidl7android8hardware5media2c210IInputSink4hashE`, `_ZGVN4aidl7android8hardware5media2c213IConfigurable4hashE`, `_ZGVN4aidl7android8hardware5media2c213IInputSurface4hashE` (+116 more in diff JSON); -imports (33): `_ZN7android8hardware5media2c24V1_05utils6objcpyEPNS3_10WorkBundleERKNSt3__14listINS7_10unique_ptrI6C2WorkNS7_14default_deleteISA_EEEENS7_9allocatorISD_EEEEPNS4_16BufferPoolSenderE`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc` (+25 more in diff JSON)
- Symbols changed `system/system/lib64/libaudioutils.so`: -exports (155): `_Z20audio_utils_log_plotINSt3__111__wrap_iterIPNS0_4pairIfbEEEEENS0_12basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEET_SC_`, `_ZN7android11audio_utils12BiquadFilterIfLb1ENS0_7details25DefaultBiquadConstOptionsEE12mFilterFuncsE`, `_ZN7android11audio_utils7details18biquad_filter_funcINS1_25DefaultBiquadConstOptionsELm11ELb1EfEEvPT2_PKS4_mmmS5_S7_mNS1_13FILTER_OPTIONE`, `_ZN7android11audio_utils7details18biquad_filter_funcINS1_25DefaultBiquadConstOptionsELm1ELb1EfEEvPT2_PKS4_mmmS5_S7_mNS1_13FILTER_OPTIONE`, `_ZN7android11audio_utils7details18biquad_filter_funcINS1_25DefaultBiquadConstOptionsELm27ELb1EfEEvPT2_PKS4_mmmS5_S7_mNS1_13FILTER_OPTIONE`, `_ZN7android11audio_utils7details18biquad_filter_funcINS1_25DefaultBiquadConstOptionsELm31ELb1EfEEvPT2_PKS4_mmmS5_S7_mNS1_13FILTER_OPTIONE`, `_ZN7android11audio_utils7details18biquad_filter_funcINS1_25DefaultBiquadConstOptionsELm3ELb1EfEEvPT2_PKS4_mmmS5_S7_mNS1_13FILTER_OPTIONE`, `_ZN7android11audio_utils7details18biquad_filter_funcINS1_25DefaultBiquadConstOptionsELm7ELb1EfEEvPT2_PKS4_mmmS5_S7_mNS1_13FILTER_OPTIONE` (+147 more in diff JSON); +imports (20): `_ZN25server_configurable_flags25GetServerConfigurableFlagERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEES8_S8_`, `_ZN7android7RefBase15onLastStrongRefEPKv`, `_ZNSt3__112__next_primeEm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKcm`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKcm`, `_ZNSt3__119__shared_weak_count14__release_weakEv`, `_ZNSt3__122__libcpp_verbose_abortEPKcz` (+12 more in diff JSON); +exports (57): `_ZN3com7android5media11audioserver9provider_E`, `_ZN7android11audio_utils10mutex_implINS0_20AudioMutexAttributesEE12get_registryEv`, `_ZN7android11audio_utils10mutex_implINS0_20AudioMutexAttributesEE20get_mutex_stat_arrayEv`, `_ZN7android11audio_utils19get_thread_priorityEi`, `_ZN7android11audio_utils19set_thread_priorityEii`, `_ZN7android11audio_utils21mutex_get_enable_flagEv`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_51303999ELb0EEEbPKfPfm`, `_ZN7android11audio_utils8channels27sparseChannelMatrixMultiplyIL20audio_channel_mask_t1599ELS3_51303999ELb1EEEbPKfPfm` (+49 more in diff JSON); -imports (28): `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_out_of_rangeEv`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6insertEmPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6resizeEmc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE9push_backEc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEC1ERKS5_`, `_ZNSt3__113basic_istreamIcNS_11char_traitsIcEEED0Ev` (+20 more in diff JSON)
- Symbols changed `system/system/lib64/libparameter.so`: -exports (154): `_ZN22CXmlSerializingContext22structuredErrorHandlerEPvP9_xmlError`, `_ZN7utility4joinINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS1_21__list_const_iteratorIS7_PvEEZNS_8asStringINS1_4listIS7_NS5_IS7_EEEEEES7_RKT_RKS7_EUlS7_S7_E_EESF_T0_SL_T1_SF_`, `_ZN7utility8asStringINSt3__14listINS1_12basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEENS6_IS8_EEEEEES8_RKT_RKS8_`, `_ZNK10CParameter8doAccessIbEEbRT_bR23CParameterAccessContext`, `_ZNK10CParameter8doAccessIdEEbRT_bR23CParameterAccessContext`, `_ZNK10CParameter8doAccessIiEEbRT_bR23CParameterAccessContext`, `_ZNK10CParameter8doAccessIjEEbRT_bR23CParameterAccessContext`, `_ZNK13CBitParameter5doSetINSt3__112basic_stringIcNS1_11char_traitsIcEENS1_9allocatorIcEEEEEEbT_mR23CParameterAccessContext` (+146 more in diff JSON); +imports (21): `_ZNSt12out_of_rangeD1Ev`, `_ZNSt20bad_array_new_lengthC1Ev`, `_ZNSt20bad_array_new_lengthD1Ev`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEmc`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEE5closeEv`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEEC1Ev`, `_ZNSt3__113basic_filebufIcNS_11char_traitsIcEEED1Ev`, `_ZNSt3__114basic_ofstreamIcNS_11char_traitsIcEEE4openEPKcj` (+13 more in diff JSON); +exports (2): `_ZN22CXmlSerializingContext22structuredErrorHandlerEPvPK9_xmlError`, `_ZNSt3__119piecewise_constructE`; -imports (52): `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE4findEcm`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKc`, `_ZNKSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE7compareEmmPKcm`, `_ZNKSt3__120__vector_base_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__121__basic_string_commonILb1EE20__throw_length_errorEv`, `_ZNKSt3__16locale9has_facetERNS0_2idE`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6appendEPKc`, `_ZNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEE6assignEPKc` (+44 more in diff JSON)
- ... and 888 more symbol-changed binaries in diff JSON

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

> Note: 14 section(s) were bounded in Markdown previews (full file, property, context, and symbol lists are in diff JSON): `boot_ramdisk:vendor_boot/vendor_ramdisk00_type1:vendor_property_contexts, boot_ramdisk:vendor_boot/vendor_ramdisk01_recovery:vendor_property_contexts, kernel_modules:changed_md_list, vintf:hals_md_list, init_and_fstab:changed_md_list, init_and_fstab:system/system/etc/init/atrace.rc, init_and_fstab:system/system/etc/init/hw/init.rc, init_and_fstab:system/system/etc/init/perfetto.rc`, ....
