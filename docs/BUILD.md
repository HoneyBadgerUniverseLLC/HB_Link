# Native application builds

The build adapter is the shared local entry point for Time Warp Studio
and command-line developers. Use Python 3 and trusted source, SDK and
toolchain installations. No downloads, shell commands assembled from
input, device writes or automatic execution.

From the HB Link checkout, with appropriate compiler directories:

    python3 tools/hb_build.py pico sdks/pico/tools/sdk/hello.c --tool-bin /path/to/arm/bin --output build-pico-hello
    python3 tools/hb_build.py mellivora sdks/mellivora/examples/hello.asm --tool-bin /path/to/nasm-directory --output build-mellivora-hello
    python3 tools/hb_build.py gizmo sdk/examples/hello.s --tool-bin /path/to/llvm-mos/bin --output build-gizmo-hello

Each build requires a new output directory. It produces APP.MAPP,
APP.BIN, or APP.BIN and app.gpk, respectively, along with a versioned
build-result.json containing sizes and SHA-256 hashes. A failed build
does not emit a success manifest; inspect its partial output separately.
The application name/version are starter defaults, not a project system.

The SDK example builds passed locally on macOS using ARM GNU 14.3,
NASM and LLVM-MOS 23.4.0. The Pico linker reports an RWX segment in
the flat freestanding ELF; it is packed for the native loader, not a
host executable. Builds are not physical execution qualification.
Compiler paths are selected explicitly; build only source you trust.
Studio's graphical build front end is a separate development milestone.
