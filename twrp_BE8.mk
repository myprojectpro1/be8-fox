$(call inherit-product-if-exists, $(SRC_TARGET_DIR)/product/aosp_base_telephony.mk)
$(call inherit-product-if-exists, $(SRC_TARGET_DIR)/product/base.mk)
$(call inherit-product, vendor/twrp/config/common.mk)
$(call inherit-product, $(LOCAL_PATH)/device.mk)
PRODUCT_DEVICE := BE8
PRODUCT_NAME := twrp_BE8
PRODUCT_BRAND := TECNO
PRODUCT_MODEL := TECNO POP 6 Pro
PRODUCT_MANUFACTURER := TECNO
