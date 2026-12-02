"""Register-level reference notes: STM32L412 peripherals/registers/fields (SVD), Cortex-M4 core
registers (CMSIS core_cm4.h), and the interrupt list (CMSIS device header)."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

from vaultlib import Note, Vault, link, md_cell, one_line, reference_body

DEV = "STM32L412"
REF_ROOT = "reference/STM32L412 Registers"
CORE_ROOT = "reference/Cortex-M4 Core Registers"
IRQ_ROOT = "reference/Interrupts (STM32L412)"

# SVD peripheral group -> concept note that explains the idea behind it.
GROUP_CONCEPT = {
    "ADC": "ADC", "COMP": "Analog Comparator", "CRC": "CRC Peripheral", "CRS": "Clock Recovery System",
    "DBGMCU": "Debug MCU Configuration", "DMA": "DMA", "EXTI": "EXTI", "FIREWALL": "Firewall (STM32)",
    "Flash": "Flash Memory Interface", "FLASH": "Flash Memory Interface", "I2C": "I2C", "IWDG": "Independent Watchdog",
    "LPTIM": "Low-Power Timer", "LPUART": "LPUART", "OPAMP": "Op-Amp Peripheral", "PWR": "Power Control (PWR)",
    "RNG": "Random Number Generator", "RTC": "Real-Time Clock", "SPI": "SPI", "SYSCFG": "System Configuration Controller",
    "TIM": "Timer", "TSC": "Touch Sensing Controller", "USART": "UART", "WWDG": "Window Watchdog",
    "QUADSPI": "Quad-SPI", "GPIO": "GPIO", "RCC": "Reset and Clock Control", "USB": "USB",
}


def bits(off: int, width: int) -> str:
    return f"[{off}]" if width == 1 else f"[{off + width - 1}:{off}]"


@dataclass
class Field:
    name: str
    desc: str
    off: int
    width: int
    access: str
    enums: list[tuple[str, str, str]] = field(default_factory=list)


@dataclass
class Register:
    periph: str
    name: str
    desc: str
    offset: int
    size: int
    reset: int
    access: str
    fields: list[Field] = field(default_factory=list)

    @property
    def note(self) -> str:
        return f"{self.periph}_{self.name}"


@dataclass
class Peripheral:
    name: str
    desc: str
    group: str
    base: int
    derived: str | None
    regs: list[Register] = field(default_factory=list)
    irqs: list[str] = field(default_factory=list)

    @property
    def note(self) -> str:
        return f"{DEV} {self.name}"


@dataclass
class Model:
    periphs: dict[str, Peripheral]
    defines: set[str]
    structs: dict[str, list[str]]       # instance (e.g. GPIOA) -> struct member names
    irqs: list[tuple[str, int, str]]    # (enum name, number, comment)
    core_regs: dict[str, list[tuple[str, str, str, str]]] = field(default_factory=dict)
    core_fields: dict[str, list[tuple[str, int, int, str]]] = field(default_factory=dict)
    core_base: dict[str, str] = field(default_factory=dict)

    def reg_note(self, periph: str, reg: str) -> str | None:
        p = self.periphs.get(periph)
        if p is None:
            return None
        src = self.periphs[p.derived] if p.derived else p
        for r in src.regs:
            if r.name == reg:
                return r.note
        return None

    def field_note(self, periph: str, reg: str, fld: str) -> str | None:
        p = self.periphs.get(periph)
        if p is None:
            return None
        src = self.periphs[p.derived] if p.derived else p
        for r in src.regs:
            if r.name == reg:
                for f in r.fields:
                    if f.name == fld:
                        return f"{r.note}.{f.name}"
        return None


# ---------------------------------------------------------------- loading

def _int(s: str | None, default: int = 0) -> int:
    return int(s, 0) if s else default


def load(svd: Path, device_h: Path, core_h: Path) -> Model:
    root = ET.parse(svd).getroot()
    periphs: dict[str, Peripheral] = {}
    for p in root.find("peripherals"):
        pr = Peripheral(p.findtext("name"), one_line(p.findtext("description") or ""),
                        p.findtext("groupName") or "", _int(p.findtext("baseAddress")), p.get("derivedFrom"))
        pr.irqs = [i.findtext("name") for i in p.findall("interrupt")]
        for r in p.findall("registers/register"):
            rg = Register(pr.name, r.findtext("name"), one_line(r.findtext("description") or ""),
                          _int(r.findtext("addressOffset")), _int(r.findtext("size"), 32),
                          _int(r.findtext("resetValue")), r.findtext("access") or "")
            for f in r.findall("fields/field"):
                enums = [(e.findtext("name") or "", e.findtext("value") or "", one_line(e.findtext("description") or ""))
                         for e in f.findall("enumeratedValues/enumeratedValue")]
                rg.fields.append(Field(f.findtext("name"), one_line(f.findtext("description") or ""),
                                       _int(f.findtext("bitOffset")), _int(f.findtext("bitWidth"), 1),
                                       f.findtext("access") or rg.access, enums))
            rg.fields.sort(key=lambda x: -x.off)
            pr.regs.append(rg)
        pr.regs.sort(key=lambda x: x.offset)
        periphs[pr.name] = pr
    for pr in periphs.values():  # derived peripherals inherit group/description
        if pr.derived:
            src = periphs[pr.derived]
            pr.group = pr.group or src.group
            pr.desc = pr.desc or src.desc

    dh = device_h.read_text(encoding="utf-8", errors="replace")
    defines = set(re.findall(r"^#define\s+(\w+)", dh, re.M))
    # struct typedefs and which instance uses which
    types: dict[str, list[str]] = {}
    for body, tname in re.findall(r"typedef struct\s*\{(.*?)\}\s*(\w+)\s*;", dh, re.S):
        types[tname] = re.findall(r"__IO[MO]?\s+uint\d+_t\s+(\w+)", body) + \
                       re.findall(r"__I\s+uint\d+_t\s+(\w+)", body)
    structs = {inst: types.get(t, []) for inst, t in
               re.findall(r"#define\s+(\w+)\s+\(\((\w+)\s*\*\)\s*\w+_BASE\)", dh)}
    enum = re.search(r"typedef enum\s*\{(.*?)\}\s*IRQn_Type", dh, re.S).group(1)
    irqs = [(n, int(v), one_line(c)) for n, v, c in
            re.findall(r"(\w+_IRQn)\s*=\s*(-?\d+)\s*,?\s*/\*!<\s*(.*?)\s*\*/", enum)]

    m = Model(periphs, defines, structs, irqs)
    _load_core(m, core_h.read_text(encoding="utf-8", errors="replace"))
    return m


CORE_BLOCKS = ["NVIC", "SCB", "SCnSCB", "SysTick", "ITM", "DWT", "TPI", "MPU", "FPU", "CoreDebug"]


def _load_core(m: Model, h: str) -> None:
    types = {t: body for body, t in re.findall(r"typedef struct\s*\{(.*?)\}\s*(\w+)\s*;", h, re.S)}
    inst = dict(re.findall(r"#define\s+(\w+)\s+\(\(\s*(\w+_Type)\s*\*\s*\)\s*\w+\s*\)", h))
    bases = dict(re.findall(r"#define\s+(\w+)_BASE\s+\(([^)]*\)?)\s*\)?\s*/\*!<", h))
    for name in CORE_BLOCKS:
        t = inst.get(name)
        if not t or t not in types:
            continue
        regs = []
        for mem, arr, off, acc, desc in re.findall(
                r"__I?O?M?\s+uint\d+_t\s+(\w+)(\[[^\]]*\])?\s*;\s*/\*!<\s*Offset:\s*(0x[0-9A-Fa-f]+)\s*\(([^)]*)\)\s*(.*?)\s*\*/",
                types[t]):
            regs.append((mem + (arr or ""), off, acc.strip(), one_line(desc)))
        m.core_regs[name] = regs
        m.core_base[name] = one_line(bases.get(name, ""))
        names = sorted({r[0].split("[")[0] for r in regs}, key=len, reverse=True)
        flds = []
        for full, pos in re.findall(rf"#define\s+({name}_\w+)_Pos\s+(\d+)U", h):
            rest = full[len(name) + 1:]
            reg = next((r for r in names if rest.startswith(r + "_")), None)
            if not reg:
                continue
            msk = re.search(rf"#define\s+{full}_Msk\s+\((0x[0-9A-Fa-f]+|\d+)UL?\s*(?:<<|/\*)", h)
            width = bin(int(msk.group(1), 0)).count("1") if msk else 1
            com = re.search(rf"#define\s+{full}_Pos\s+\d+U\s*/\*!<\s*(.*?)\s*\*/", h)
            flds.append((reg, int(pos), width, rest[len(reg) + 1:]))
        m.core_fields[name] = flds


# ---------------------------------------------------------------- notes

def _cmsis_prefixes(periph: str) -> list[str]:
    c = [periph, re.sub(r"\d+$", "", periph)]
    if periph.startswith("GPIO"):
        c.append("GPIO")
    if periph.startswith("LPUART"):
        c.append("USART")
    if periph.startswith("ADC"):
        c += ["ADC", "ADC12_COMMON"]
    if periph.startswith("USB"):
        c.append("USB")
    return list(dict.fromkeys(c))


def _cmsis_field_macro(m: Model, periph: str, reg: str, fld: str) -> str | None:
    for pre in _cmsis_prefixes(periph):
        name = f"{pre}_{reg}_{fld}"
        if f"{name}_Msk" in m.defines:
            return name
    return None


def _access_expr(m: Model, inst: str, reg: str) -> str | None:
    members = m.structs.get(inst)
    if members and reg in members:
        return f"{inst}->{reg}"
    return None


def concept_for(group: str) -> str | None:
    g = group.upper()
    for k, v in GROUP_CONCEPT.items():
        if g.startswith(k.upper()):
            return v
    return None


def add_notes(v: Vault, m: Model, touched_by: dict[str, list[str]], svd_name: str) -> None:
    src_svd = f"`{svd_name}` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)"
    src_dev = "CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)"

    # index
    rows = "\n".join(f"| {link(p.note, p.name)} | `0x{p.base:08X}` | {md_cell(p.desc)} | {md_cell(p.group)} |"
                     for p in sorted(m.periphs.values(), key=lambda x: x.base))
    v.add(Note(f"{DEV} Register Map", REF_ROOT, ["reference", "index", "stm32l412"], reference_body(
        f"Every peripheral on the {DEV} (the course's NUCLEO-L412KB), with its base address. Each peripheral note "
        "lists its registers; each register note lists its bit fields.",
        "| Peripheral | Base | Description | Group |\n|---|---|---|---|\n" + rows,
        ["Memory Map", "Memory-Mapped Register", "Reference Manual", "SVD File"], [src_svd])))

    for p in m.periphs.values():
        src = m.periphs[p.derived] if p.derived else p
        concept = concept_for(p.group)
        irq_links = ", ".join(link(i + "_IRQn") for i in p.irqs if any(n == i + "_IRQn" for n, _, _ in m.irqs))
        details = [f"| | |\n|---|---|\n| Base address | `0x{p.base:08X}` |\n| Group | {p.group} |"]
        if p.derived:
            details[0] += f"\n| Same registers as | {link(src.note, src.name)} |"
        if irq_links:
            details[0] += f"\n| Interrupts | {irq_links} |"
        if p.name in m.structs:
            details[0] += f"\n| In C (CMSIS) | `{p.name}->REG` |"
        regs = "\n".join(f"| `+0x{r.offset:03X}` | {link(r.note, r.name)} | {md_cell(r.desc)} | `0x{r.reset:08X}` |"
                         for r in src.regs)
        details.append("## Registers\n| Offset | Register | Description | Reset |\n|---|---|---|---|\n" + regs)
        related = [f"{DEV} Register Map"] + ([concept] if concept else [])
        v.add(Note(p.note, f"{REF_ROOT}/{p.name}", ["reference", "peripheral", "stm32l412", _tag(p.group)],
                   reference_body(f"**{p.desc}** ({p.name})", "\n\n".join(details), related, [src_svd])))

    for p in m.periphs.values():
        if p.derived:
            continue
        others = [q for q in m.periphs.values() if q.derived == p.name]
        for r in p.regs:
            addr = ", ".join([f"{p.name}: `0x{p.base + r.offset:08X}`"] +
                             [f"{q.name}: `0x{q.base + r.offset:08X}`" for q in others])
            acc = _access_expr(m, p.name, r.name)
            tbl = [f"| | |\n|---|---|\n| Peripheral | {link(p.note, p.name)} |\n| Offset | `0x{r.offset:03X}` |",
                   f"| Address | {addr} |", f"| Reset value | `0x{r.reset:08X}` |"]
            if r.access:
                tbl.append(f"| Access | {r.access} |")
            if acc:
                tbl.append(f"| In C (CMSIS) | `{acc}` |")
            fl = "\n".join(f"| {bits(f.off, f.width)} | {link(f'{r.note}.{f.name}', f.name)} | {f.access} | {md_cell(f.desc)} |"
                           for f in r.fields)
            parts = ["\n".join(tbl)]
            if fl:
                parts.append("## Bit fields\n| Bits | Field | Access | Description |\n|---|---|---|---|\n" + fl)
            ll = touched_by.get(r.note, [])
            if ll:
                parts.append("## Driver functions that use it\n" + ", ".join(link(x) for x in sorted(set(ll))))
            v.add(Note(r.note, f"{REF_ROOT}/{p.name}", ["reference", "register", "stm32l412", _tag(p.group)],
                       reference_body(f"**{r.desc}**", "\n\n".join(parts), [p.note], [src_svd])))

            for f in r.fields:
                rv = (r.reset >> f.off) & ((1 << f.width) - 1)
                tbl = [f"| | |\n|---|---|\n| Register | {link(r.note)} |", f"| Bits | `{bits(f.off, f.width)}` ({f.width} bit{'s' if f.width > 1 else ''}) |",
                       f"| Access | {f.access or '?'} |", f"| Reset value | `{rv}` (`0x{rv:X}`) |"]
                mac = _cmsis_field_macro(m, p.name, r.name, f.name)
                if mac:
                    tbl.append(f"| CMSIS macros | `{mac}`, `{mac}_Msk`, `{mac}_Pos` |")
                parts = ["\n".join(tbl)]
                if f.enums:
                    parts.append("## Values\n| Value | Name | Meaning |\n|---|---|---|\n" + "\n".join(
                        f"| `{val}` | {md_cell(n)} | {md_cell(d)} |" for n, val, d in f.enums))
                if acc and mac:
                    if f.width == 1:
                        parts.append(f"## In C\n```c\n{acc} |= {mac};    // set\n{acc} &= ~{mac};   // clear\n"
                                     f"if ({acc} & {mac}) {{ }}  // test\n```")
                    else:
                        parts.append(f"## In C\n```c\nuint32_t v = ({acc} & {mac}_Msk) >> {mac}_Pos;  // read\n"
                                     f"{acc} = ({acc} & ~{mac}_Msk) | (new_value << {mac}_Pos);  // write\n```")
                ll = touched_by.get(f"{r.note}.{f.name}", [])
                if ll:
                    parts.append("## Driver functions that use it\n" + ", ".join(link(x) for x in sorted(set(ll))))
                v.add(Note(f"{r.note}.{f.name}", f"{REF_ROOT}/{p.name}/{r.name}",
                           ["reference", "bitfield", "stm32l412", _tag(p.group)],
                           reference_body(f"**{f.desc or f.name}**", "\n\n".join(parts), [r.note],
                                          [src_svd] + ([src_dev] if mac else []))))

    # interrupts
    rows = []
    for name, num, com in m.irqs:
        handler = name.replace("_IRQn", "_IRQHandler") if num >= 0 else _core_handler(name)
        users = [p for p in m.periphs.values() if name.replace("_IRQn", "") in p.irqs]
        tbl = f"| | |\n|---|---|\n| IRQ number | `{num}` |\n| Vector table entry | {num + 16} |\n| Handler | `{handler}` |"
        if users:
            tbl += "\n| Peripherals | " + ", ".join(link(p.note, p.name) for p in users) + " |"
        code = (f"```c\nNVIC_SetPriority({name}, 5);\nNVIC_EnableIRQ({name});\n\nvoid {handler}(void)\n{{\n"
                f"    // check and clear the peripheral's flag first\n}}\n```") if num >= 0 else ""
        rel = ["Interrupt Service Routine", "NVIC", "Vector Table", f"{DEV} Interrupt List"]
        v.add(Note(name, IRQ_ROOT, ["reference", "interrupt", "stm32l412"],
                   reference_body(f"**{com}**", tbl + ("\n\n## Using it\n" + code if code else ""), rel, [src_dev])))
        rows.append(f"| `{num}` | {link(name)} | {md_cell(com)} |")
    v.add(Note(f"{DEV} Interrupt List", IRQ_ROOT, ["reference", "index", "interrupt", "stm32l412"], reference_body(
        f"All interrupt numbers (`IRQn_Type`) on the {DEV}. Negative numbers are Cortex-M core exceptions.",
        "| IRQn | Name | Description |\n|---|---|---|\n" + "\n".join(rows),
        ["NVIC", "Vector Table", "Exception (Cortex-M)"], [src_dev])))

    # Cortex-M4 core registers
    src_core = "CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)"
    idx = []
    for blk, regs in m.core_regs.items():
        bnote = f"Cortex-M4 {blk}"
        fl = m.core_fields.get(blk, [])
        rows = []
        for reg, off, acc, desc in regs:
            base = reg.split("[")[0]
            rn = f"{blk}_{base}"
            rows.append(f"| `{off}` | {link(rn, reg)} | {acc} | {md_cell(desc)} |")
            myf = [f for f in fl if f[0] == base]
            ftab = "\n".join(f"| {bits(pos, w)} | {link(f'{rn}.{fn}', fn)} |" for _, pos, w, fn in sorted(myf, key=lambda x: -x[1]))
            details = (f"| | |\n|---|---|\n| Block | {link(bnote, blk)} |\n| Offset | `{off}` |\n| Access | {acc} |\n"
                       f"| In C (CMSIS) | `{blk}->{reg}` |")
            if ftab:
                details += "\n\n## Bit fields\n| Bits | Field |\n|---|---|\n" + ftab
            v.add(Note(rn, f"{CORE_ROOT}/{blk}", ["reference", "register", "cortex-m4", _tag(blk)],
                       reference_body(f"**{desc}**", details, [bnote], [src_core])))
            for _, pos, w, fn in myf:
                mac = f"{blk}_{base}_{fn}"
                v.add(Note(f"{rn}.{fn}", f"{CORE_ROOT}/{blk}/{base}", ["reference", "bitfield", "cortex-m4", _tag(blk)],
                           reference_body(f"**{fn}** field of {link(rn)}.",
                                          f"| | |\n|---|---|\n| Bits | `{bits(pos, w)}` |\n| CMSIS macros | `{mac}_Msk`, `{mac}_Pos` |",
                                          [rn], [src_core])))
        concept = {"NVIC": "NVIC", "SCB": "System Control Block", "SysTick": "SysTick", "ITM": "ITM",
                   "DWT": "DWT", "TPI": "TPIU", "MPU": "Memory Protection Unit", "FPU": "Floating-Point Unit",
                   "CoreDebug": "Debug Halting Control", "SCnSCB": "System Control Block"}.get(blk)
        v.add(Note(bnote, f"{CORE_ROOT}/{blk}", ["reference", "core-peripheral", "cortex-m4", _tag(blk)], reference_body(
            f"The Cortex-M4 core's **{blk}** registers. Base: `{m.core_base.get(blk, '?')}`.",
            "| Offset | Register | Access | Description |\n|---|---|---|---|\n" + "\n".join(rows),
            ["Cortex-M4 Core Register Map"] + ([concept] if concept else []), [src_core])))
        idx.append(f"- {link(bnote)}")
    v.add(Note("Cortex-M4 Core Register Map", CORE_ROOT, ["reference", "index", "cortex-m4"], reference_body(
        "Registers that belong to the ARM Cortex-M4 core itself (not to ST's peripherals). Same on every Cortex-M4.",
        "\n".join(idx), ["ARM Cortex-M4", "Private Peripheral Bus"], [src_core])))


def _core_handler(irqn: str) -> str:
    base = irqn.replace("_IRQn", "")
    return {"NonMaskableInt": "NMI_Handler"}.get(base, base + "_Handler")


def _tag(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "misc"
