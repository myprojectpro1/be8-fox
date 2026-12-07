Device tree BE8 (TECNO POP 6 Pro, MT6761, Android 12, 32 bits) généré depuis ton boot.img.
Ce boot.img est la recovery STOCK (fastbootd inclus) patchée Magisk -> recovery-as-boot.
Build : OrangeFox (minimal manifest 12.1) ou TWRP 12.1 -> lunch twrp_BE8-eng ; mka bootimage
Flash : fastboot flash boot out/.../boot.img  (bootloader déverrouillé, vbmeta flashé avec --disable-verity --disable-verification)
Accès : recovery via Vol+ & Power, ou 'adb reboot fastboot' pour fastbootd.
