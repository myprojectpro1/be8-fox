LOCAL_PATH := device/tecno/BE8
PRODUCT_USE_DYNAMIC_PARTITIONS := true
PRODUCT_PACKAGES += fastbootd android.hardware.fastboot@1.0-impl-mock
PRODUCT_COPY_FILES += $(LOCAL_PATH)/prebuilt/kernel:kernel
