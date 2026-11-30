---
tags: [concept, build, group-outputs]
status: seed
---
# ELF File

## The idea
The linker's output: code, data, addresses and debug info. Debuggers load it.

ELF (Executable and Linkable Format) is a container. Inside:
- **Sections**: `.isr_vector`, `.text` (code), `.rodata` (constants), `.data` (initial values of
  initialised globals), `.bss` (size only, zero-filled at start-up), and others.
- **Program headers (segments)**: what to load where. For `.data` there are two addresses: where
  it lives at run time (VMA, in RAM) and where its initial values are stored (LMA, in flash).
- **Symbol table**: every function and global with its address and size.
- **Debug info (DWARF)**, if built with `-g`: maps addresses back to source lines, variable
  names and types. It isn't flashed to the chip.

Related outputs: a **.bin** is just the raw bytes to put in flash, with no addresses or symbols;
a **.hex** (Intel HEX) is the same bytes as text records, with addresses.

## Why it matters
The debugger needs the ELF (symbols + debug info) to show source lines and variables; a `.bin`
alone gives you only raw addresses. Tools that inspect the build all read the ELF:

```sh
arm-none-eabi-size   app.elf          # text / data / bss totals
arm-none-eabi-nm -S --size-sort app.elf   # biggest symbols
arm-none-eabi-objdump -h app.elf      # section headers
arm-none-eabi-objdump -d app.elf      # disassembly
arm-none-eabi-readelf -l app.elf      # segments: VMA vs LMA
```

## In our designs
- CubeIDE builds `Debug/<project>.elf` and flashes it through the ST-LINK. The size summary at
  the end of the build is `arm-none-eabi-size`.
- Flash used ≈ `text + data` (the initial values of `.data` live in flash); RAM used ≈
  `data + bss` plus stack and heap.
- Module 7 uses `nm` on the ELF to find linker symbols.

## Related
- [[Hex File]]
- [[Binary File]]
- [[Build Toolchain - Index]]

## Check yourself
- Why does `.data` count against both flash and RAM?
- What's lost when you convert an ELF to a `.bin`?
- Which tool would you use to list the ten biggest functions in your firmware?

## My notes


## Sources
- ELF format: System V ABI / Tool Interface Standard ELF specification; ARM-specific: ELF for the Arm Architecture (ARM IHI 0044).
- binutils manual (size, nm, objdump, readelf).
- Module 7: [07_linker_startup/README.md](../../07_linker_startup/README.md)
