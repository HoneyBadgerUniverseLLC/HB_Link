#!/usr/bin/env python3
"""Local native SDK build adapter. No device access or program execution."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"pico": ".c", "mellivora": ".asm", "gizmo": ".s"}


def build(target, source, tool_bin, output):
    source = Path(source).resolve(strict=True)
    tool_bin = Path(tool_bin).resolve(strict=True)
    output = Path(output).absolute()
    if not source.is_file() or source.suffix.lower() != TARGETS[target]:
        raise ValueError(f"{target} requires a {TARGETS[target]} source file")
    if not tool_bin.is_dir():
        raise ValueError("select the toolchain bin directory")
    output.mkdir(mode=0o700, exist_ok=False)

    def run(program, *args):
        print("+", program, *map(str, args), flush=True)
        subprocess.run([str(program), *map(str, args)], cwd=output,
                       check=True, timeout=120, stdin=subprocess.DEVNULL)

    def tool(name):
        return tool_bin / name

    if target == "pico":
        sdk = ROOT / "sdks/pico/tools/sdk"
        elf, artifact = output / "app.elf", output / "APP.MAPP"
        run(tool("arm-none-eabi-gcc"), "-std=c11", "-Os", "-mcpu=cortex-m0plus",
            "-mthumb", "-mfloat-abi=soft", "-ffreestanding", "-fno-builtin",
            "-fno-common", "-fno-pic", "-fno-unwind-tables",
            "-fno-asynchronous-unwind-tables", "-Wall", "-Wextra", "-Werror",
            "-I", ROOT / "sdks/pico/picocalc/src", "-I", sdk,
            "-nostdlib", "-Wl,--build-id=none,--emit-relocs,--no-undefined",
            "-T", sdk / "app.ld", "-o", elf, source)
        run(sys.executable, sdk / "mapp_pack.py", "--name", "Studio application", elf, artifact)
        artifacts = [artifact]
    elif target == "mellivora":
        artifact = output / "APP.BIN"
        run(tool("nasm"), "-I", str(ROOT / "sdks/mellivora") + "/",
            "-f", "bin", "-o", artifact, source)
        artifacts = [artifact]
    else:
        obj, elf, raw, package = [output / n for n in
                                  ("app.o", "app.elf", "APP.BIN", "app.gpk")]
        run(tool("clang"), "--target=mos", "-mcpu=mos65c02", "-I", ROOT / "sdk",
            "-c", source, "-o", obj)
        run(tool("ld.lld"), "-T", ROOT / "sdk/app.ld", obj, "-o", elf)
        run(tool("llvm-objcopy"), "-O", "binary", elf, raw)
        run(sys.executable, ROOT / "tools/gizmo_pkg.py", "pack", "app", "0.1.0", raw, package)
        artifacts = [raw, package]
    records = []
    for path in artifacts:
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"empty artifact: {path.name}")
        records.append({"file": path.name, "bytes": path.stat().st_size,
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    result = {"schema": 1, "target": target, "artifacts": records}
    (output / "build-result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=TARGETS)
    parser.add_argument("source", type=Path)
    parser.add_argument("--tool-bin", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        build(args.target, args.source, args.tool_bin, args.output)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"build failed: {exc}\n")


if __name__ == "__main__":
    main()
