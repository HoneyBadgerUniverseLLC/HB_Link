# Gizmo/OS application SDK
Use LLVM-MOS 23.4.0 (or a compatible release), Python 3 and a POSIX shell.
Set LLVM_MOS_SDK to your installed toolchain directory.
From the repository root:
    sh sdk/build-example.sh
    python3 tools/gizmo_pkg.py inspect build/sdk/hello.gpk

The 65C02 ABI uses BRK plus signature byte, entry at 0x2000, balanced stack
and RTS with status in A. The linker rejects implicit data/BSS and images
beyond 0xFEFF. Native packages use GPK1; the shell loads raw BIN files.
Wireless staging accepts at most 8192 bytes. The package digest establishes
integrity, not publisher authenticity. Only execute trusted code.
See the Gizmo_OS repository for the kernel and peripheral ABI.
