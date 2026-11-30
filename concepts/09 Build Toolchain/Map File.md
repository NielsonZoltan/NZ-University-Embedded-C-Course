---
tags: [concept, build, group-outputs]
status: seed
---
# Map File

## The idea
The linker's report of where every symbol and section went, and how big each is.

Produced with `-Wl,-Map=app.map` (CubeIDE does this by default: `Debug/<project>.map`). Its main
parts:
- **Archive members included**: which library object was pulled in, and *which symbol caused
  it*. This is how you find out why `printf` dragged in 20 kB.
- **Discarded input sections**: what `--gc-sections` threw away.
- **Memory configuration**: the regions from the [[Linker Script]] (FLASH, RAM).
- **Linker script and memory map**: every output section (`.text`, `.data`, `.bss`...) with its
  address and size, and inside it every input section, object file and symbol.

A typical line reads:

```
 .text.HAL_GPIO_TogglePin
                0x08000a1c       0x1a ./Drivers/.../stm32l4xx_hal_gpio.o
                0x08000a1c                HAL_GPIO_TogglePin
```

Section name, address, size in bytes (hex), the object file it came from, then the symbol.

## Why it matters
When flash or RAM is nearly full, the map file tells you what's using it. It also answers "where
did my variable end up?" (did it land in the custom section, or in `.bss`?) and "which object file
does this symbol come from?".

## In our designs
- Module 7 task 2 places a variable in `.my_section` and checks it in the `.map` file.
- CubeIDE's **Build Analyzer** view is a graphical reading of the same map file: memory regions
  and the biggest symbols.
- Compare map files from before and after a change to see exactly what grew.

## Related
- [[Linker]]
- [[Flash Usage]]
- [[Build Toolchain - Index]]

## Check yourself
- In the map file, how do you find out why a library function got linked in?
- Your variable is meant to be in `.my_section`. How do you confirm it is?
- What does `--gc-sections` do, and where do you see its effect?

## My notes


## Sources
- `-Map`, `--gc-sections`, `--cref`: GNU ld manual, "Command-line Options"; see [[Linker Options Index]].
- Module 7 task 2: [07_linker_startup/README.md](../../07_linker_startup/README.md)
