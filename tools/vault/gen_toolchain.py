"""Toolchain reference notes from the ARM GNU toolchain itself: gcc options, ld options,
gdb commands, and the C standard library (newlib headers)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

from vaultlib import Note, Vault, link, md_cell, one_line, reference_body

GCC_ROOT = "reference/GCC Options"
LD_ROOT = "reference/Linker Options"
GDB_ROOT = "reference/GDB Commands"
LIBC_ROOT = "reference/C Library"

SKIP_DESC = ("This option lacks documentation", "Does nothing", "Preserved for backward compatibility",
             "This switch lacks documentation", "Deprecated", "removed")


def _run(args: list[str]) -> str:
    return subprocess.run(args, capture_output=True, text=True, errors="replace").stdout


def _parse_help(text: str, col: int = 30) -> list[tuple[str, str]]:
    """Parse '  -opt   description' blocks with wrapped continuation lines."""
    out: list[list[str]] = []
    for line in text.splitlines():
        if re.match(r"^  \S", line):
            m = re.match(r"^  (\S.*?)(?:\s{2,}(.*)|$)", line)
            spec, desc = m.group(1), (m.group(2) or "")
            if not m.group(2):  # long option followed by one space then description
                parts = line.strip().split(" ", 1)
                if len(line) > col and len(parts) == 2 and not parts[1].startswith(("<", "[", "=")) \
                        and parts[1][:1].isupper():
                    spec, desc = parts
            out.append([spec.strip(), desc.strip()])
        elif out and re.match(r"^\s{10,}\S", line):
            if out[-1][1]:
                out[-1][1] += " " + line.strip()
            else:
                out[-1][1] = line.strip()
    return [(s, one_line(d)) for s, d in out]


# ---------------------------------------------------------------- gcc

GCC_CLASSES = [("warnings,c", "Warnings"), ("optimizers", "Optimisation"), ("target", "ARM Target"),
               ("c", "C Language"), ("common", "General")]


def add_gcc_notes(v: Vault, gcc: Path) -> int:
    ver = _run([str(gcc), "-dumpfullversion"]).strip()
    src = f"`arm-none-eabi-gcc {ver}` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC"
    seen: dict[str, tuple[str, str, str]] = {}
    for cls, folder in GCC_CLASSES:
        for spec, desc in _parse_help(_run([str(gcc), f"--help={cls}"])):
            opt = re.split(r"[<\[]", spec.split()[0])[0]
            if not opt.startswith("-") or opt.startswith("--param") or opt in seen:
                continue
            if not desc or any(s.lower() in desc.lower() for s in SKIP_DESC):
                continue
            if re.match(r"Same as -", desc):
                continue
            seen[opt] = (spec, desc, folder)
    rows: dict[str, list[str]] = {}
    for opt, (spec, desc, folder) in seen.items():
        name = f"gcc {opt.rstrip('=')}"
        if v.has(name):  # -Wabi and -Wabi= share a note
            continue
        neg = ""
        if opt.startswith(("-W", "-f")) and not opt.endswith("="):
            no = opt[:2] + "no-" + opt[2:] if not opt[2:].startswith("no-") else opt[:2] + opt[5:]
            neg = f"\n\nTurn it off with `{no}`." if not opt[2:].startswith("no-") else f"\n\nThe positive form is `{no}`."
        v.add(Note(name, f"{GCC_ROOT}/{folder}", ["reference", "gcc-option", folder.lower().replace(' ', '-')],
                   reference_body(f"**{desc}**", f"```\n{spec}\n```{neg}", [f"GCC Options - {folder}", "GCC"], [src])))
        rows.setdefault(folder, []).append(f"| {link(name, opt)} | {md_cell(desc)} |")
    for folder, r in rows.items():
        v.add(Note(f"GCC Options - {folder}", f"{GCC_ROOT}/{folder}", ["reference", "index", "gcc-option"],
                   reference_body(f"gcc options: {folder}. From `arm-none-eabi-gcc --help`.",
                                  "| Option | What it does |\n|---|---|\n" + "\n".join(sorted(r)),
                                  ["GCC", "Compiler Flags"], [src])))
    return len(seen)


# ---------------------------------------------------------------- ld

def add_ld_notes(v: Vault, ld: Path) -> int:
    src = "`arm-none-eabi-ld --help` output (GNU Binutils, GNU Tools for STM32); GNU ld manual"
    text = _run([str(ld), "--help"])
    text = text.split("Options:", 1)[-1].split("\n\n", 1)[0] if "Options:" in text else text
    rows, n = [], 0
    names = set()
    for spec, desc in _parse_help(text):
        if not desc or any(s.lower() in desc.lower() for s in SKIP_DESC):
            continue
        forms = [f.strip().split()[0].split("=")[0].rstrip(",") for f in spec.split(",") if f.strip().startswith("-")]
        if not forms:
            continue
        long = next((f for f in forms if f.startswith("--")), forms[0])
        if long == "-z":
            long = "-z " + spec.split()[1] if len(spec.split()) > 1 else long
        name = f"ld {long}"
        if name.lower() in names:
            continue
        names.add(name.lower())
        alts = [f for f in forms if f != long]
        extra = f"\n\nAlso written: {', '.join(f'`{a}`' for a in alts)}" if alts else ""
        extra += f"\n\nThrough gcc, pass it as `-Wl,{long.replace(' ', ',')}`."
        v.add(Note(name, LD_ROOT, ["reference", "ld-option"],
                   reference_body(f"**{desc}**", f"```\n{spec}\n```{extra}", ["Linker Options Index", "Linker"], [src])))
        rows.append(f"| {link(name, long)} | {md_cell(desc)} |")
        n += 1
    v.add(Note("Linker Options Index", LD_ROOT, ["reference", "index", "ld-option"], reference_body(
        "Options for the GNU linker `ld`. From gcc, pass them with `-Wl,`.",
        "| Option | What it does |\n|---|---|\n" + "\n".join(sorted(rows)), ["Linker", "Linker Script"], [src])))
    return n


# ---------------------------------------------------------------- gdb

GDB_SKIP_CLASSES = {"internals", "user-defined", "aliases"}
GDB_SKIP_NAME = re.compile(r"^(maintenance|maint|set debug|show debug|guile|gu |set guile|show guile)")
GDB_SKIP_DESC = re.compile(r"Fortran|\bAda\b|Objective-C|\bRust\b|\bGo\b|\bD language|Modula|OpenCL|Pascal|Guile|"
                           r"\bCUDA\b|\bOpenMP\b", re.I)


def add_gdb_notes(v: Vault, gdb: Path) -> int:
    src = "`arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual"
    text = _run([str(gdb), "-batch", "-ex", "help all"])
    cls = None
    rows: dict[str, list[str]] = {}
    n = 0
    for line in text.splitlines():
        m = re.match(r"^Command class: (.+)$", line)
        if m:
            cls = m.group(1).strip()
            continue
        m = re.match(r"^(.+?) -- (.+)$", line)
        if not m or cls is None or cls in GDB_SKIP_CLASSES:
            continue
        names = [x.strip() for x in m.group(1).split(",")]
        cmd, desc = names[0], m.group(2).strip()
        if GDB_SKIP_NAME.match(cmd) or GDB_SKIP_DESC.search(desc) or GDB_SKIP_DESC.search(cmd):
            continue
        name = f"gdb {cmd}"
        if v.has(name):
            continue
        alias = f"\n\nShort forms: {', '.join(f'`{a}`' for a in names[1:])}" if len(names) > 1 else ""
        folder = f"{GDB_ROOT}/{cls.title()}"
        v.add(Note(name, folder, ["reference", "gdb-command", f"gdb-{cls}"],
                   reference_body(f"**{desc}**", f"```\n(gdb) {cmd}\n```{alias}", [f"GDB Commands - {cls.title()}", "GDB"], [src])))
        rows.setdefault(cls.title(), []).append(f"| {link(name, cmd)} | {md_cell(desc)} |")
        n += 1
    for c, r in rows.items():
        v.add(Note(f"GDB Commands - {c}", f"{GDB_ROOT}/{c}", ["reference", "index", "gdb-command"], reference_body(
            f"gdb commands in the **{c}** class.", "| Command | What it does |\n|---|---|\n" + "\n".join(sorted(r)),
            ["GDB", "Debugger"], [src])))
    return n


# ---------------------------------------------------------------- C library

LIBC_HEADERS = ["assert.h", "ctype.h", "errno.h", "fenv.h", "inttypes.h", "locale.h", "math.h", "setjmp.h",
                "signal.h", "stdio.h", "stdlib.h", "string.h", "strings.h", "time.h", "wchar.h", "wctype.h",
                "uchar.h", "threads.h", "stdatomic.h", "complex.h"]
STD_HEADERS = {"assert.h", "ctype.h", "errno.h", "fenv.h", "inttypes.h", "locale.h", "math.h", "setjmp.h",
               "signal.h", "stdio.h", "stdlib.h", "string.h", "time.h", "wchar.h", "wctype.h", "uchar.h",
               "threads.h", "stdatomic.h", "complex.h"}


def _load_desc(path: Path) -> dict[str, str]:
    d = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "|" in line and not line.startswith("#"):
            k, val = line.split("|", 1)
            d[k.strip()] = val.strip()
    return d


def add_libc_notes(v: Vault, include: Path, desc_file: Path) -> int:
    desc = _load_desc(desc_file)
    src = "newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7"
    n = 0
    hdr_rows: dict[str, list[str]] = {}
    for h in LIBC_HEADERS:
        p = include / h
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        text = re.sub(r"\\\n", " ", text)
        text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
        flat = re.sub(r"\s+", " ", text)
        # drop attribute macros after a declaration, e.g. __alloc_size(1) or __attribute__((x))
        flat = re.sub(r"\)\s*((?:(?:__\w+|_[A-Z_]+)\s*(?:\(\([^;]*?\)\)|\([^();]*\))?\s*)+);", ");", flat)
        protos = {}
        for m in re.finditer(r"([A-Za-z_][\w\s\*]*?)\b([a-z][a-z0-9_]*)\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*;", flat):
            ret, name, args = m.groups()
            ret = one_line(re.sub(r"\b(extern|_EXFUN|__\w+|_[A-Z_]+)\b", "", ret))
            if not ret or name.startswith("_") or name in protos or len(name) < 2:
                continue
            if ret.split()[-1] in ("return", "if", "while", "sizeof", "typedef", "struct", "define"):
                continue
            args = one_line(re.sub(r"\b(__restrict|_RESTRICT|restrict|__\w+)\b", "", args))
            protos[name] = f"{ret} {name}({args});".replace(" *", " *").replace("( ", "(")
        base_names = {}
        for name, proto in protos.items():
            # fold float/long-double variants (sinf, sinl) into the base function where it exists
            if h == "math.h" and name[-1] in "fl" and name[:-1] in protos:
                base_names.setdefault(name[:-1], []).append(name)
                continue
            base_names.setdefault(name, [])
        for name, variants in base_names.items():
            std = h in STD_HEADERS and name in desc
            d = desc.get(name, "")
            if not d and not std:
                d = ""
            vtxt = ""
            if variants:
                vtxt = "\n\nVariants: " + ", ".join(f"`{x}` " for x in variants) + "(float `f` / long double `l`)." + \
                       "\n\n```c\n" + "\n".join(protos[x] for x in variants) + "\n```"
            note = f"{name}()"
            if v.has(note):
                continue
            tag = "c-standard" if std else "newlib-extension"
            summary = f"**{d}**" if d else f"Declared in `<{h}>`."
            extra = "" if std else "\n\nNot in the ISO C standard list used here: a POSIX/newlib extension, or not described yet."
            v.add(Note(note, f"{LIBC_ROOT}/{h}", ["reference", "c-library", tag, "header-" + h.replace(".h", "")],
                       reference_body(summary, f"```c\n#include <{h}>\n{protos[name]}\n```{vtxt}{extra}",
                                      [f"<{h}>", "C Standard Library"], [src])))
            hdr_rows.setdefault(h, []).append(f"| {link(note)} | {md_cell(d)} |")
            n += 1
    for h, rows in hdr_rows.items():
        v.add(Note(f"<{h}>", LIBC_ROOT, ["reference", "index", "c-library"], reference_body(
            f"The C library header `<{h}>` as provided by newlib (the C library in the ARM GNU toolchain).",
            "| Function | What it does |\n|---|---|\n" + "\n".join(sorted(rows)), ["C Standard Library", "newlib"], [src])))
    return n
