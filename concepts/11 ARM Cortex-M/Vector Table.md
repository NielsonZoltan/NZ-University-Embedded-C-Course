---
tags: [concept, cortex-m, group-exception-handling]
status: seed
---
# Vector Table

## The idea
The table of initial SP and handler addresses at the start of flash (or wherever VTOR points).

It's an array of 32-bit words:

| Offset | Entry |
|---|---|
| `0x00` | Initial stack pointer (top of RAM, `_estack`) |
| `0x04` | Reset handler |
| `0x08` | NMI handler |
| `0x0C` | HardFault handler |
| `0x10`-`0x18` | MemManage, BusFault, UsageFault |
| `0x2C` | SVCall |
| `0x38` | PendSV |
| `0x3C` | SysTick |
| `0x40` + 4×n | IRQ n (peripherals) |

At reset the core reads word 0 into SP and word 1 into PC, so the very first thing your chip does
is look here. Handler addresses have bit 0 set (Thumb mode), so in a memory dump they look odd:
`0x08000a2d` means the function at `0x08000a2c`.

The table normally lives at the start of flash (`0x08000000`, aliased to `0x00000000` at boot).
The **VTOR** register (in the SCB) can move it, e.g. to RAM or to an application placed after a
[[Bootloader]].

## Why it matters
- It's how a function called `TIM2_IRQHandler` gets run on a TIM2 interrupt: the startup file's
  table has that name in TIM2's slot. Misspell the handler name and the slot falls back to
  `Default_Handler` (an infinite loop), with no compiler error.
- A bootloader + application setup has two tables, and the application must set VTOR to its own.

## In our designs
- In CubeIDE the table is `g_pfnVectors` in the startup assembly file (`startup_stm32l412*.s` under `Core/Startup`), placed by the linker in
  the `.isr_vector` section at the start of FLASH (Module 7).
- The handler names are declared "weak", so defining a function with the same name in your C
  code replaces the default.

## Related
- [[VTOR]]
- [[Reset Handler]]
- [[ARM Cortex-M - Index]]

## Check yourself
- What are the first two words of the vector table, and what does the core do with them at reset?
- You wrote `void TIM2_IRQhandler(void)` (lower-case h). What happens when TIM2 interrupts?
- Why would a bootloader's application need to change VTOR?

## My notes


## Sources
- Vector table layout and VTOR: PM0214, "Vector table" and SCB registers; ARMv7-M Architecture Reference Manual (ARM DDI 0403).
- `g_pfnVectors`, `.isr_vector`, weak handlers: STM32CubeIDE startup assembly file (`startup_stm32l412*.s` under `Core/Startup`) and linker script.
- Module 7: [07_linker_startup/README.md](../../07_linker_startup/README.md)
