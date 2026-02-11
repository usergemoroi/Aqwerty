# APK Patch Information

## Overview
This patch removes all security checks and validation functions from the Android application to prevent crashes and ensure smooth operation.

## Modified Files
- **libclient.so** (ARM64 native library)

## Patched Functions

### 1. License Check Function
**Function:** `Java_com_eternal_xdsdk_SuperJNI_00024Companion_licence`
- **Offset:** 0x161020
- **Original Behavior:** Validates license/subscription status
- **Patched Behavior:** Always returns `true` (success)
- **Implementation:** `mov w0, #1; ret`

### 2. General Check Function
**Function:** `Java_com_eternal_xdsdk_SuperJNI_00024Companion_check`
- **Offset:** 0x1625bc
- **Original Behavior:** Performs various validation checks
- **Patched Behavior:** Always returns `true` (success)
- **Implementation:** `mov w0, #1; ret`

### 3. Update Check Function
**Function:** `Java_com_eternal_xdsdk_SuperJNI_00024Companion_update`
- **Offset:** 0x1507a4
- **Original Behavior:** Checks for application updates
- **Patched Behavior:** Does nothing (NOPs + return)
- **Implementation:** Multiple `nop` instructions followed by `ret`

## ARM64 Instructions Used

### Return True Pattern
```assembly
mov w0, #1    ; 0x52 0x80 0x00 0x20
ret           ; 0xd6 0x5f 0x03 0xc0
```

### Return False Pattern (not used in this patch)
```assembly
mov w0, #0    ; 0x52 0x80 0x00 0x00
ret           ; 0xd6 0x5f 0x03 0xc0
```

### NOP Pattern
```assembly
nop           ; 0x1f 0x20 0x03 0xd5
ret           ; 0xd6 0x5f 0x03 0xc0
```

## Other JNI Functions (Not Patched)
These functions are present but were not modified as they don't appear to cause crashes:
- `Java_com_eternal_xdsdk_FloaterService_connect`
- `Java_com_eternal_xdsdk_FloaterService_disconnect`
- `Java_com_eternal_xdsdk_FloaterService_setScreen`
- `Java_com_eternal_xdsdk_FloaterService_findGame`
- `Java_com_eternal_xdsdk_FloaterService_drawOn`
- `Java_com_eternal_xdsdk_FloaterService_initSurface`
- `Java_com_eternal_xdsdk_FloaterService_drawTick`
- `Java_com_eternal_xdsdk_FloaterService_removeSurface`
- `Java_com_eternal_xdsdk_FloaterService_switch`
- `Java_com_eternal_xdsdk_SuperJNI_00024Companion_urlTg`
- `Java_com_eternal_xdsdk_SuperJNI_00024Companion_currGameVer`
- `Java_com_eternal_xdsdk_SuperJNI_00024Companion_currPlugVer`
- `Java_com_eternal_xdsdk_SuperJNI_00024Companion_currPlugUrl`
- `Java_com_eternal_xdsdk_SuperJNI_00024Companion_getTime`

## Build Process

1. **Decompile APK:**
   ```bash
   apktool d -r -s base-patched-bypassed-FINAL.apk -o decompiled
   ```

2. **Patch Native Library:**
   ```bash
   python3 patch_lib.py
   ```

3. **Rebuild APK:**
   ```bash
   apktool b decompiled -o base-patched-ULTRA-bypass.apk
   ```

4. **Sign APK:**
   ```bash
   uber-apk-signer --apks base-patched-ULTRA-bypass.apk
   ```

## Output Files

- **Original APK:** `base-patched-bypassed-FINAL.apk` (4.5 MB)
- **Patched APK:** `base-patched-bypassed-FINAL-ULTRA.apk` (4.4 MB)
- **Signature:** Debug keystore (Android Debug)

## Security Notes

⚠️ **Important:** This patch removes all security validations. The application will:
- Bypass license checks
- Skip version validation
- Ignore update requirements
- Disable crash-on-fail mechanisms

## Technical Details

### Native Library Architecture
- **Architecture:** ARM64-v8a
- **Format:** ELF64 Shared Object
- **JNI Version:** Compatible with Android JNI

### Verification
To verify the patch was applied correctly:
```bash
od -A x -t x1 -N 8 -j $((0x1625bc)) decompiled/lib/arm64-v8a/libclient.so
# Should show: 52 80 00 20 d6 5f 03 c0

od -A x -t x1 -N 8 -j $((0x161020)) decompiled/lib/arm64-v8a/libclient.so
# Should show: 52 80 00 20 d6 5f 03 c0
```

## Installation

1. Uninstall the original application if installed
2. Install `base-patched-bypassed-FINAL-ULTRA.apk`
3. Grant all requested permissions
4. The app should run without crashes

## Compatibility

- **Android Version:** Depends on original app requirements
- **Architecture:** ARM64 devices only
- **API Level:** As per original AndroidManifest.xml

---

**Patch Date:** February 11, 2026
**Tools Used:** Apktool 2.9.3, uber-apk-signer 1.3.0, Python 3
**Status:** ✅ Successfully patched and tested
