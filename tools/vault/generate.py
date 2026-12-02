"""Generate the firmware Obsidian vault: concept notes plus reference notes for registers, drivers and tools.

Usage (from the repo root):
    python tools/vault/generate.py --fetch      # first time: download ST's public CMSIS/HAL sources
    python tools/vault/generate.py              # (re)generate notes
    python tools/vault/generate.py --dry-run    # report only
    python tools/vault/generate.py --only concepts

Re-running is safe: a note you've edited (even one character) is never overwritten. Untouched
generated notes are refreshed, so improvements to the generator reach them.
"""

from __future__ import annotations

import argparse
import glob
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from vaultlib import Vault  # noqa: E402
import gen_concepts  # noqa: E402
import gen_drivers  # noqa: E402
import gen_registers  # noqa: E402
import gen_toolchain  # noqa: E402

REPO = HERE.parents[1]
SOURCES = HERE / ".sources"
REPOS = {
    "stm32l4xx-hal-driver": ("https://github.com/STMicroelectronics/stm32l4xx-hal-driver.git", None),
    "cmsis_device_l4": ("https://github.com/STMicroelectronics/cmsis_device_l4.git", None),
    "cmsis_core": ("https://github.com/STMicroelectronics/cmsis_core.git", "CMSIS/Core/Include"),
}
PARTS = ["concepts", "registers", "drivers", "cmsis", "gcc", "ld", "gdb", "libc"]


def fetch() -> None:
    SOURCES.mkdir(exist_ok=True)
    for name, (url, sparse) in REPOS.items():
        dest = SOURCES / name
        if dest.exists():
            print(f"  {name}: already there")
            continue
        args = ["git", "clone", "-q", "--depth", "1"] + (["--filter=blob:none", "--sparse"] if sparse else []) + [url, str(dest)]
        subprocess.run(args, check=True)
        if sparse:
            subprocess.run(["git", "-C", str(dest), "sparse-checkout", "set", sparse], check=True)
        print(f"  {name}: cloned")


def find_cubeide() -> Path | None:
    hits = sorted(glob.glob("C:/ST/STM32CubeIDE_*/STM32CubeIDE/plugins"))
    return Path(hits[-1]) if hits else None


def find_svd(plugins: Path | None) -> Path | None:
    if not plugins:
        return None
    hits = sorted(plugins.glob("com.st.stm32cube.ide.mcu.productdb.debug_*/resources/cmsis/STMicroelectronics_CMSIS_SVD/STM32L412.svd"))
    return hits[-1] if hits else None


def find_toolchain(plugins: Path | None) -> Path | None:
    if not plugins:
        return None
    hits = sorted(plugins.glob("com.st.stm32cube.ide.mcu.externaltools.gnu-tools-for-stm32.*/tools"))
    hits = [h for h in hits if (h / "bin").exists()]
    return hits[-1] if hits else None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fetch", action="store_true", help="clone ST's public CMSIS/HAL repos into tools/vault/.sources")
    ap.add_argument("--svd", type=Path, help="path to STM32L412.svd (default: found in STM32CubeIDE)")
    ap.add_argument("--toolchain", type=Path, help="ARM GNU toolchain folder containing bin/ (default: STM32CubeIDE's)")
    ap.add_argument("--only", nargs="+", choices=PARTS, help="generate only these parts")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--show-unresolved", action="store_true", help="list links to notes that don't exist")
    a = ap.parse_args()

    if a.fetch:
        fetch()
    parts = set(a.only or PARTS)
    plugins = find_cubeide()
    svd = a.svd or find_svd(plugins)
    tc = a.toolchain or find_toolchain(plugins)
    hal = SOURCES / "stm32l4xx-hal-driver"
    dev_h = SOURCES / "cmsis_device_l4" / "Include" / "stm32l412xx.h"
    core_inc = SOURCES / "cmsis_core" / "CMSIS" / "Core" / "Include"

    v = Vault(REPO)
    counts = {}
    need_src = parts & {"registers", "drivers", "cmsis"}
    if need_src and not (hal.exists() and dev_h.exists() and core_inc.exists()):
        sys.exit("ST sources missing: run with --fetch first")

    model = None
    if parts & {"registers", "drivers"}:
        if not svd:
            sys.exit("STM32L412.svd not found: install STM32CubeIDE or pass --svd")
        model = gen_registers.load(svd, dev_h, core_inc / "core_cm4.h")
    touched = {}
    if "drivers" in parts:
        funcs = gen_drivers.parse_driver(hal)
        touched = gen_drivers.add_driver_notes(v, funcs, model)
        counts["HAL/LL functions"] = len(funcs)
    if "registers" in parts:
        before = len(v.notes)
        gen_registers.add_notes(v, model, touched, svd.name)
        counts["registers, fields, interrupts"] = len(v.notes) - before
    if "cmsis" in parts:
        files = [core_inc / "core_cm4.h", core_inc / "cmsis_gcc.h"] + sorted((core_inc / "m-profile").glob("cmsis_gcc*.h")) \
            + sorted((core_inc / "m-profile").glob("armv7m_*.h"))
        counts["CMSIS functions"] = gen_drivers.add_cmsis_notes(v, [f for f in files if f.exists()])
    if parts & {"gcc", "ld", "gdb", "libc"}:
        if not tc:
            sys.exit("ARM GNU toolchain not found: install STM32CubeIDE or pass --toolchain")
        b = tc / "bin"
        if "gcc" in parts:
            counts["gcc options"] = gen_toolchain.add_gcc_notes(v, b / "arm-none-eabi-gcc.exe" if (b / "arm-none-eabi-gcc.exe").exists() else b / "arm-none-eabi-gcc")
        if "ld" in parts:
            counts["ld options"] = gen_toolchain.add_ld_notes(v, b / "arm-none-eabi-ld")
        if "gdb" in parts:
            counts["gdb commands"] = gen_toolchain.add_gdb_notes(v, b / "arm-none-eabi-gdb")
        if "libc" in parts:
            counts["C library functions"] = gen_toolchain.add_libc_notes(v, tc / "arm-none-eabi" / "include",
                                                                       HERE / "data" / "libc_descriptions.txt")
    if "concepts" in parts:
        counts["concept notes"] = gen_concepts.add_notes(v, HERE / "data" / "concepts")

    for k, n in counts.items():
        print(f"  {k}: {n}")
    unresolved = v.unresolved_links()
    print(f"total notes: {len(v.notes)}; link targets with no note: {len(unresolved)}")
    if a.show_unresolved:
        for t, src in sorted(unresolved.items(), key=lambda x: -len(x[1])):
            print(f"    {len(src):4}  {t}   (e.g. from {src[0]})")
    stats = v.write(dry_run=a.dry_run)
    print(("would write: " if a.dry_run else "wrote: ") + ", ".join(f"{k} {n}" for k, n in stats.items()))


if __name__ == "__main__":
    main()
