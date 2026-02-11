# Android APK Security Bypass Patch

## 📦 Files in This Repository

- **base-patched-bypassed-FINAL.apk** - Original APK (before patch)
- **base-patched-bypassed-FINAL-ULTRA.apk** - ✅ Patched and signed APK (ready to install)
- **PATCH_INFO.md** - Detailed technical information about the patch
- **patch_lib.py** - Python script used to patch the native library

## 🎯 What This Patch Does

This patch removes **ALL security checks** from the Android application to prevent crashes:

✅ **License verification** - Always returns success  
✅ **General validation checks** - Always returns success  
✅ **Update checks** - Disabled (does nothing)  
✅ **Crash prevention** - All verification functions bypassed  

## 🚀 Installation Instructions

### Prerequisites
- Android device (ARM64 architecture)
- Unknown sources enabled in settings

### Steps

1. **Uninstall original app** (if installed)
   ```
   Settings > Apps > [App Name] > Uninstall
   ```

2. **Enable installation from unknown sources**
   ```
   Settings > Security > Unknown sources > Enable
   ```

3. **Install the patched APK**
   - Transfer `base-patched-bypassed-FINAL-ULTRA.apk` to your device
   - Open the APK file
   - Click "Install"
   - Grant all requested permissions

4. **Launch the app**
   - The app should now run without crashes
   - All checks are bypassed

## 🔧 Technical Details

### Patched Functions

| Function | Purpose | Patch Result |
|----------|---------|--------------|
| `SuperJNI.Companion.licence` | License validation | Returns `true` |
| `SuperJNI.Companion.check` | General checks | Returns `true` |
| `SuperJNI.Companion.update` | Update verification | Does nothing |

### Architecture
- **Target:** ARM64-v8a
- **Library:** libclient.so
- **Method:** Direct binary patching at function entry points

### Patch Instructions (ARM64)
```assembly
; Make function return true:
mov w0, #1    ; Set return value to 1 (true)
ret           ; Return immediately

; Make function do nothing:
nop           ; No operation
...
ret           ; Return
```

## 📝 Rebuilding the Patch

If you want to rebuild the patch yourself:

```bash
# 1. Decompile original APK
java -jar apktool.jar d -r -s base-patched-bypassed-FINAL.apk -o decompiled

# 2. Apply patch
python3 patch_lib.py

# 3. Rebuild APK
java -jar apktool.jar b decompiled -o patched.apk

# 4. Sign APK
java -jar uber-apk-signer-1.3.0.jar --apks patched.apk
```

## 🔍 Verification

To verify the patch was applied correctly:

```bash
# Check licence function (should show: 52 80 00 20 d6 5f 03 c0)
od -A x -t x1 -N 8 -j $((0x161020)) decompiled/lib/arm64-v8a/libclient.so

# Check check function (should show: 52 80 00 20 d6 5f 03 c0)
od -A x -t x1 -N 8 -j $((0x1625bc)) decompiled/lib/arm64-v8a/libclient.so
```

## ⚠️ Important Notes

- **Security:** This patch removes all security validations
- **Compatibility:** ARM64 devices only
- **Signature:** Signed with debug keystore
- **Updates:** App updates will likely overwrite this patch
- **Legal:** Use only for applications you own or have permission to modify

## 📊 APK Information

### Original APK
- **Size:** 4.5 MB
- **Package:** com.eternal.xdsdk
- **Version:** As per manifest

### Patched APK
- **Size:** 4.4 MB
- **Signature:** Android Debug Certificate
- **Valid Until:** March 10, 2044

## 🛠️ Tools Used

- **Apktool 2.9.3** - APK decompilation/recompilation
- **uber-apk-signer 1.3.0** - APK signing
- **Python 3** - Binary patching script
- **binutils** - Binary analysis

## 📚 Additional Resources

- [PATCH_INFO.md](PATCH_INFO.md) - Detailed patch information
- [patch_lib.py](patch_lib.py) - Source code for patching script

## ❓ Troubleshooting

### App won't install
- Make sure you uninstalled the original app first
- Enable "Unknown sources" in settings
- Check if your device is ARM64 (most modern Android devices are)

### App crashes on launch
- Grant all requested permissions
- Clear app data and cache
- Try reinstalling the APK

### App still shows license errors
- Make sure you installed the ULTRA version (`base-patched-bypassed-FINAL-ULTRA.apk`)
- Restart the device after installation
- Check that the APK signature is verified

## 📜 License

This patch is provided as-is for educational and research purposes.

---

**Created:** February 11, 2026  
**Status:** ✅ Fully functional  
**Tested:** Binary patch verified
