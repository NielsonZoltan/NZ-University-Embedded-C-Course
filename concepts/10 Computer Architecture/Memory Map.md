---
tags: [concept, architecture, group-memory]
status: seed
---
# Memory Map

## The idea
Which address ranges belong to flash, RAM and peripherals.

A Cortex-M has one flat 32-bit address space (4 GB). ARM fixes the broad regions; ST places its
memories and peripherals inside them. For the STM32L412KB:

| Address | What | Notes |
|---|---|---|
| `0x0000 0000` | Boot alias | Flash, system memory or SRAM mapped here at reset (see [[Boot Mode]]) |
| `0x0800 0000` | Main flash, 128 KB | Your code and constants |
| `0x1FFF 0000` | System memory | ST's built-in bootloader |
| `0x2000 0000` | SRAM, 40 KB | SRAM1 then SRAM2; variables, stack, heap |
| `0x4000 0000` | APB1 / APB2 / AHB1 peripherals | Timers, UART, SPI, I2C, RCC, DMA... |
| `0x4800 0000` | AHB2 peripherals | GPIO ports from `0x4800 0000`, ADC at `0x5004 0000` |
| `0xE000 0000` | Cortex-M4 private peripherals | NVIC, SysTick, SCB, debug |

(Check exact boundaries in RM0394's memory map table; the generated
[[STM32L412 Register Map]] lists every peripheral's base address.)

## Why it matters
- The [[Linker Script]] is written from the memory map: it puts code at `0x08000000` and data at
  `0x20000000`.
- Every register you program is just an address in the peripheral region
  ([[Memory-Mapped Register]]).
- A [[HardFault]] with a fault address of, say, `0x00000004` (a NULL struct pointer) or
  `0x20010000` (just past the end of RAM) tells you a lot once you know the map.

## In our designs
- In the debugger's Memory view, type `0x20000000` to look at RAM, or a peripheral address to
  see its registers.
- Module 7 starts from this map: flash, SRAM, stack, heap.
- The STM32N6 has a very different map: no internal flash, a large internal SRAM, and code is
  loaded from external (XSPI) flash; same idea, different numbers.

## Related
- [[Address Space]]
- [[STM32L412 Register Map]]
- [[Computer Architecture - Index]]

## Check yourself
- Where does the STM32L412's flash start, and how big is it?
- A pointer holds `0x48000414`. Is that RAM, flash or a peripheral?
- Why might a fault address near `0x00000000` point to a NULL-pointer bug?

## My notes


## Sources
- STM32L412 memory map and boundary addresses: RM0394, "Memory organization" / "Memory map and register boundary addresses"; sizes from the STM32L412xx datasheet.
- Cortex-M region layout: ARMv7-M Architecture Reference Manual (ARM DDI 0403), system address map.
- Module 7: [07_linker_startup/README.md](../../07_linker_startup/README.md)
