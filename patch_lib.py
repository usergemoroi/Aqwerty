#!/usr/bin/env python3
import struct
import sys

def patch_function_to_return_true(filepath, function_offset):
    """
    Patch an ARM64 function to immediately return true (1)
    ARM64 instructions:
    mov w0, #1    : 0x20008052
    ret           : 0xc0035fd6
    """
    with open(filepath, 'r+b') as f:
        f.seek(function_offset)
        
        # ARM64: mov w0, #1; ret
        f.write(struct.pack('<I', 0x20008052))  # mov w0, #1
        f.write(struct.pack('<I', 0xc0035fd6))  # ret
        
        print(f"Patched function at offset 0x{function_offset:x}")

def patch_function_to_return_zero(filepath, function_offset):
    """
    Patch an ARM64 function to immediately return 0
    ARM64 instructions:
    mov w0, #0    : 0x00008052
    ret           : 0xc0035fd6
    """
    with open(filepath, 'r+b') as f:
        f.seek(function_offset)
        
        # ARM64: mov w0, #0; ret
        f.write(struct.pack('<I', 0x00008052))  # mov w0, #0
        f.write(struct.pack('<I', 0xc0035fd6))  # ret
        
        print(f"Patched function at offset 0x{function_offset:x}")

def patch_function_to_nop(filepath, function_offset, num_instructions=10):
    """
    Patch a function with NOPs and return
    """
    with open(filepath, 'r+b') as f:
        f.seek(function_offset)
        
        # Fill with NOPs
        for _ in range(num_instructions - 1):
            f.write(struct.pack('<I', 0xd503201f))  # nop
        
        # End with ret
        f.write(struct.pack('<I', 0xc0035fd6))  # ret
        
        print(f"NOPed function at offset 0x{function_offset:x}")

if __name__ == "__main__":
    lib_path = "decompiled/lib/arm64-v8a/libclient.so"
    
    print("Patching libclient.so...")
    print("=" * 60)
    
    # Critical checks - make them return true/success
    # Java_com_eternal_xdsdk_SuperJNI_00024Companion_check
    patch_function_to_return_true(lib_path, 0x1625bc)
    
    # Java_com_eternal_xdsdk_SuperJNI_00024Companion_licence  
    patch_function_to_return_true(lib_path, 0x161020)
    
    # Optionally patch update check to do nothing
    # Java_com_eternal_xdsdk_SuperJNI_00024Companion_update
    patch_function_to_nop(lib_path, 0x1507a4)
    
    print("=" * 60)
    print("Patching complete!")
    print("Check and license functions now always return success.")

