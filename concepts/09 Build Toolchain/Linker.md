---
tags: [concept, build, group-toolchain]
status: seed
---
# Linker

## The idea
Combines object files and libraries into one executable, assigning final addresses.

The linker (`ld`, called through `arm-none-eabi-gcc`) does two jobs:

1. **Symbol resolution.** Each object file lists the symbols it defines (`led_init`, `counter`)
   and the ones it uses but doesn't define. The linker matches every use to exactly one
   definition. None found: "undefined reference". Two found: "multiple definition".
   Libraries (`.a`) are searched only for symbols still missing, so link order can matter.
2. **Relocation.** It decides where every section goes in memory (following the
   [[Linker Script]] on an MCU), then patches every address in the code to the final value.

## Why it matters
On a PC the OS loader decides where a program lives. On an MCU there's no loader: the linker
decides, once, the exact flash and RAM address of every function and variable. That's why
embedded projects have a linker script, and why the linker is where you find out the program is
too big ("region `FLASH' overflowed").

Useful options: `-Map=out.map` (write a [[Map File]]), `--gc-sections` with
`-ffunction-sections -fdata-sections` (drop unused functions), `--print-memory-usage`.

## In our designs
- CubeIDE links with `STM32L412KBUx_FLASH.ld`: 128 KB flash at `0x08000000`, 40 KB RAM at
  `0x20000000` (Module 7 annotates this file).
- Linker-defined symbols such as `_sidata`, `_sdata`, `_ebss` and `_estack` are how the
  [[Startup Code]] knows what to copy and zero.
- Module 2 exercise 1: "gcc main.c -o blink → undefined reference to led_init": a linker error,
  because `led.c` was never compiled in.

## Related
- [[Linker Script]]
- [[Symbol Resolution]]
- [[Linker Options Index]]
- [[Build Toolchain - Index]]

## Check yourself
- What's the difference between "undeclared" and "undefined reference"?
- Why does `int count = 0;` in a header included by two `.c` files fail at link time?
- How does the startup code find out where `.data` lives?

## My notes


## Sources
- GNU ld manual (sourceware.org/binutils/docs/ld), "Overview" and "Options"; every option has a note under [[Linker Options Index]].
- External definitions (one definition rule in C): ISO/IEC 9899:2011 (C11) 6.9 paragraph 5.
- Module 7 linker script: [07_linker_startup/examples/annotated_flash_ld.txt](../../07_linker_startup/examples/annotated_flash_ld.txt)
