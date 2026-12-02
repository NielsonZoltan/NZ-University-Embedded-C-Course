"""Function reference notes: ST HAL and LL drivers (STM32L4), and CMSIS-Core functions/intrinsics."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from vaultlib import Note, Vault, link, md_cell, one_line, reference_body

HAL_ROOT = "reference/HAL Drivers"
LL_ROOT = "reference/LL Drivers"
CMSIS_ROOT = "reference/CMSIS-Core Functions"

# driver module -> SVD peripherals its registers live in (first match wins). Modules for hardware
# the STM32L412 doesn't have are left out.
MODULE_PERIPHS = {
    "adc": ["ADC1", "ADC12_Common"], "comp": ["COMP"], "crc": ["CRC"], "crs": ["CRS"],
    "dma": ["DMA1"], "exti": ["EXTI"], "gpio": ["GPIOA"], "i2c": ["I2C1"], "smbus": ["I2C1"],
    "iwdg": ["IWDG"], "wwdg": ["WWDG"], "lptim": ["LPTIM1"], "lpuart": ["LPUART1"],
    "usart": ["USART1"], "uart": ["USART1"], "irda": ["USART1"], "smartcard": ["USART1"],
    "opamp": ["OPAMP"], "pwr": ["PWR"], "rcc": ["RCC"], "bus": ["RCC"], "rng": ["RNG"], "rtc": ["RTC"],
    "spi": ["SPI1"], "tim": ["TIM1", "TIM2", "TIM15", "TIM16", "TIM6"], "tsc": ["TSC"],
    "qspi": ["QUADSPI"], "system": ["SYSCFG", "FLASH", "DBGMCU"], "flash": ["FLASH"],
    "firewall": ["FIREWALL"], "pcd": ["USB_SRAM"], "usb": ["USB_SRAM"], "cortex": [], "utils": [], "": [],
}
MODULE_CONCEPT = {
    "adc": "ADC", "comp": "Analog Comparator", "crc": "CRC Peripheral", "crs": "Clock Recovery System",
    "dma": "DMA", "exti": "EXTI", "gpio": "GPIO", "i2c": "I2C", "smbus": "SMBus", "iwdg": "Independent Watchdog",
    "wwdg": "Window Watchdog", "lptim": "Low-Power Timer", "lpuart": "LPUART", "usart": "USART",
    "uart": "UART", "irda": "IrDA", "smartcard": "Smartcard Interface", "opamp": "Op-Amp Peripheral",
    "pwr": "Power Control (PWR)", "rcc": "Reset and Clock Control", "bus": "Peripheral Clock Enable",
    "rng": "Random Number Generator", "rtc": "Real-Time Clock", "spi": "SPI", "tim": "Timer",
    "tsc": "Touch Sensing Controller", "qspi": "Quad-SPI", "system": "System Configuration Controller",
    "flash": "Flash Memory Interface", "firewall": "Firewall (STM32)", "pcd": "USB Device", "usb": "USB",
    "cortex": "NVIC", "utils": "HAL Utilities", "": "HAL (Hardware Abstraction Layer)",
}


@dataclass
class Func:
    name: str
    kind: str           # HAL or LL
    module: str
    proto: str
    brief: str
    notes: list[str] = field(default_factory=list)
    params: list[tuple[str, str]] = field(default_factory=list)
    retval: str = ""
    rmtoll: list[tuple[str, str]] = field(default_factory=list)
    file: str = ""


_DOC_FN = re.compile(
    r"/\*\*((?:(?!\*/).)*?)\*/\s*\n((?:__STATIC_INLINE|__weak|static inline)?\s*[\w\s\*]*?\b((?:HAL|LL)_\w+)\s*\(([^)]*)\))",
    re.S)


def _parse_doc(doc: str) -> dict:
    lines = [re.sub(r"^\s*\*\s?", "", l) for l in doc.splitlines()]
    out = {"brief": [], "note": [], "param": [], "retval": [], "rmtoll": []}
    cur = None
    for l in lines:
        m = re.match(r"@(\w+)\s*(.*)", l.strip())
        if m and m.group(1) in ("brief", "note", "param", "retval", "rmtoll", "arg"):
            tag, rest = m.groups()
            if tag == "arg":
                if cur == "param" and out["param"]:
                    out["param"][-1] += " " + rest.replace("@ref", "").strip()
                continue
            cur = tag
            out[tag].append(rest)
        elif m:
            cur = None
        elif cur and l.strip():
            if cur == "rmtoll":
                out["rmtoll"].append(l.strip())
            else:
                out[cur][-1] += " " + l.strip()
    return out


def parse_driver(hal_dir: Path) -> list[Func]:
    funcs: dict[str, Func] = {}
    files = sorted((hal_dir / "Inc").glob("*.h")) + sorted((hal_dir / "Src").glob("*.c"))
    for f in files:
        m = re.match(r"stm32l4xx_(hal|ll)_?(\w*?)(_ex)?\.(h|c)$", f.name)
        if not m:
            continue
        module = m.group(2) or ""
        if module.endswith("_template"):
            continue
        if module not in MODULE_PERIPHS:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for doc, proto, name, args in _DOC_FN.findall(text):
            if name in funcs or name.endswith("_IRQHandler") and "LL_" in name:
                continue
            d = _parse_doc(doc)
            if not d["brief"]:
                continue
            kind = "LL" if name.startswith("LL_") else "HAL"
            params = []
            for p in d["param"]:
                pm = re.match(r"(\w+)\s*(.*)", p)
                if pm:
                    params.append((pm.group(1), one_line(pm.group(2))))
            rm = []
            for line in d["rmtoll"]:
                toks = line.split()
                if len(toks) >= 3 and toks[-1] == name:
                    rm.append((toks[0], toks[1]))
            proto = one_line(re.sub(r"__STATIC_INLINE\s*|__weak\s*|static inline\s*", "", proto))
            funcs[name] = Func(name, kind, module, proto, one_line(" ".join(d["brief"])),
                               [one_line(n) for n in d["note"]], params, one_line(" ".join(d["retval"])),
                               rm, f.name)
    return list(funcs.values())


def add_driver_notes(v: Vault, funcs: list[Func], model) -> dict[str, list[str]]:
    """Add HAL/LL notes. Returns register/field note -> functions touching it (for back-links)."""
    touched: dict[str, list[str]] = {}
    src = "ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)"
    by_mod: dict[tuple[str, str], list[Func]] = {}
    for fn in funcs:
        by_mod.setdefault((fn.kind, fn.module), []).append(fn)

    for (kind, mod), fl in sorted(by_mod.items()):
        modname = f"{kind} {mod.upper() or 'core'} Driver"
        root = HAL_ROOT if kind == "HAL" else LL_ROOT
        folder = f"{root}/{mod.upper() or 'core'}"
        concept = MODULE_CONCEPT.get(mod)
        rows = "\n".join(f"| {link(f.name)} | {md_cell(f.brief)} |" for f in sorted(fl, key=lambda x: x.name))
        intro = ("ST's high-level **HAL** driver" if kind == "HAL" else "ST's thin, register-level **LL** (low-layer) driver")
        v.add(Note(modname, folder, ["reference", "index", kind.lower(), f"module-{mod or 'core'}"], reference_body(
            f"{intro} for {mod.upper() or 'the HAL core'}. Source files: `stm32l4xx_{kind.lower()}_{mod}*.c/.h`.",
            "| Function | What it does |\n|---|---|\n" + rows,
            ([concept] if concept else []) + ["HAL vs LL vs CMSIS", f"{kind} Drivers Index"], [src])))

        for fn in fl:
            parts = [f"```c\n{fn.proto};\n```"]
            if fn.params:
                parts.append("## Parameters\n" + "\n".join(f"- `{n}`: {d}" for n, d in fn.params))
            if fn.retval:
                parts.append(f"## Returns\n{fn.retval}")
            if fn.notes:
                parts.append("## Notes from ST\n" + "\n".join(f"- {n}" for n in fn.notes))
            if fn.rmtoll:
                regs = []
                for reg, fld in fn.rmtoll:
                    target = None
                    for p in MODULE_PERIPHS.get(fn.module, []):
                        target = model.field_note(p, reg, fld) or model.reg_note(p, reg)
                        if target:
                            break
                    if target:
                        touched.setdefault(target, []).append(fn.name)
                        if "." in target:
                            touched.setdefault(target.split(".")[0], []).append(fn.name)
                        regs.append(f"- {link(target)} (`{reg}` `{fld}`)")
                    else:
                        regs.append(f"- `{reg}` `{fld}`")
                parts.append("## Registers it touches\n" + "\n".join(dict.fromkeys(regs)))
            v.add(Note(fn.name, folder, ["reference", "function", kind.lower(), f"module-{fn.module or 'core'}"],
                       reference_body(f"**{fn.brief}**", "\n\n".join(parts), [modname], [src + f"; `{fn.file}`"])))

    for kind in ("HAL", "LL"):
        mods = sorted({m for k, m in by_mod if k == kind})
        v.add(Note(f"{kind} Drivers Index", HAL_ROOT if kind == "HAL" else LL_ROOT, ["reference", "index", kind.lower()],
                   reference_body(f"All {kind} driver modules for the STM32L4 that apply to the STM32L412.",
                                  "\n".join("- " + link(f"{kind} {m.upper() or 'core'} Driver") for m in mods),
                                  ["HAL vs LL vs CMSIS"], [src])))
    return touched


# ---------------------------------------------------------------- CMSIS-Core functions

_CMSIS_FN = re.compile(
    r"/\*\*((?:(?!\*/).)*?)\*/\s*\n\s*(?:__STATIC_FORCEINLINE|__STATIC_INLINE|__NO_RETURN __STATIC_INLINE)\s+([\w\s\*]+?)\b(__?\w+|\w+)\s*\(([^)]*)\)",
    re.S)


def add_cmsis_notes(v: Vault, files: list[Path]) -> int:
    src = "CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments"
    seen: dict[str, tuple[str, str, str, str]] = {}
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        for doc, ret, name, args in _CMSIS_FN.findall(text):
            b = re.search(r"\\brief\s+(.*?)(?:\n\s*\*\s*\n|\\details|\\param|\\return|$)", doc, re.S)
            if not b or name in seen:
                continue
            det = re.search(r"\\details\s+(.*?)(?:\n\s*\*\s*\n|\\param|\\return|\\note|$)", doc, re.S)
            doc = doc.replace("\\note", "Note:")
            params = re.findall(r"\\param\s+\[?\w*\]?\s*(\w+)\s+(.*?)(?=\n\s*\*\s*\\|\n\s*\*\s*\n|$)", doc, re.S)
            ret_doc = re.search(r"\\return\s+(.*?)(?=\n\s*\*\s*\\|\n\s*\*\s*\n|$)", doc, re.S)
            body = f"```c\n{one_line(ret)} {name}({one_line(args)});\n```"
            if det:
                body += "\n\n" + one_line(re.sub(r"\n\s*\*", " ", det.group(1)))
            if params:
                body += "\n\n## Parameters\n" + "\n".join(f"- `{p}`: {one_line(re.sub(r'[*]', '', d))}" for p, d in params)
            if ret_doc:
                body += "\n\n## Returns\n" + one_line(re.sub(r"\n\s*\*", " ", ret_doc.group(1)))
            seen[name] = (one_line(re.sub(r"\n\s*\*", " ", b.group(1))), body, f.name, "")
    # plain-name wrappers (NVIC_EnableIRQ -> __NVIC_EnableIRQ)
    macros = {}
    for f in files:
        for alias, target in re.findall(r"#define\s+(NVIC_\w+|SysTick_\w+)\s+(__NVIC_\w+)\s*$",
                                        f.read_text(encoding="utf-8", errors="replace"), re.M):
            macros.setdefault(target, []).append(alias)
    rows = []
    for name, (brief, body, fname, _) in sorted(seen.items()):
        aliases = macros.get(name, [])
        if aliases:
            body += "\n\nUsually called through: " + ", ".join(f"`{a}`" for a in aliases)
        folder = CMSIS_ROOT + ("/Intrinsics" if fname.startswith("cmsis_gcc") else "/Core")
        v.add(Note(name, folder, ["reference", "function", "cmsis"], reference_body(
            f"**{brief}**", body, ["CMSIS-Core Functions Index"], [src + f"; `{fname}`"]), aliases=aliases))
        rows.append(f"| {link(name)} | {md_cell(brief)} |")
    v.add(Note("CMSIS-Core Functions Index", CMSIS_ROOT, ["reference", "index", "cmsis"], reference_body(
        "ARM's standard functions for the Cortex-M core: interrupts (NVIC), SysTick, barriers, and CPU instructions "
        "exposed as C functions (intrinsics).", "| Function | What it does |\n|---|---|\n" + "\n".join(rows),
        ["CMSIS", "NVIC", "Intrinsic Function", "Memory Barrier"], [src])))
    return len(seen)
