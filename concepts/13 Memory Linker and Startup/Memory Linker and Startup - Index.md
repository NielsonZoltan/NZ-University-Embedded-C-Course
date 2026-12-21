---
tags: [index, memory]
status: index
gen: 3049dc6fa5e7
---
# Memory Linker and Startup - Index

Where code and data end up, and everything that happens between reset and main(). Module 7 of the course.

## Sections
- [[Section]]: A named block of code or data in an object file (.text, .data, .bss), placed by the linker
- [[Segment]]: A group of sections loaded together, described in the ELF program headers
- [[Text Section (.text)]]: Machine code
- [[Read-Only Data (.rodata)]]: Read-only data such as const globals and string literals
- [[Data Section (.data)]]: Initialised globals and statics
- [[BSS Section (.bss)]]: Zero-initialised globals and statics
- [[Stack Section]]: The RAM reserved for the main stack, sized in the linker script
- [[Heap Section]]: The RAM between the end of .bss and the stack, used by malloc
- [[noinit Section]]: A RAM section the startup code doesn't zero, so values survive a soft reset
- [[Custom Section]]: A section you create with __attribute__((section(".name"))) and place in the linker script
- [[Load Address vs Run Address]]: LMA is where data is stored (flash); VMA is where it lives while running (RAM)

## Linker scripts
- [[Linker Script]]: The .ld file telling the linker where memory is and which sections go where
- [[MEMORY Command]]: Linker-script block naming memory regions with their origin and length, e.g
- [[SECTIONS Command]]: Linker-script block mapping input sections to output sections and regions
- [[KEEP]]: Linker-script keyword stopping garbage collection from dropping a section, e.g
- [[Location Counter]]: The dot (.) in a linker script: the current address
- [[Linker Symbol]]: A symbol defined in a linker script (like _sdata, _estack) that C code can use as an address
- [[ALIGN (linker)]]: Rounds the location counter up to an alignment
- [[Minimum Stack Size]]: _Min_Stack_Size: the stack space the linker script reserves and checks there is room for
- [[Minimum Heap Size]]: _Min_Heap_Size: the heap space the linker script reserves
- [[Region Overflow Error]]: A linker error: the code or data no longer fits in FLASH or RAM

## Startup
- [[Startup Code]]: Runs before main(): sets the stack pointer, calls SystemInit, copies .data, zeroes .bss, runs C++ constructors, then main
- [[Startup File]]: startup_stm32l412xx.s: the vector table and Reset_Handler in assembly
- [[Reset Handler]]: The first code to run after reset; it does the startup work and calls main
- [[SystemInit]]: CMSIS function called at startup, before main, to enable the FPU and optionally move the vector table
- [[Default Handler]]: A weak catch-all handler for every interrupt you didn't write a handler for
- [[Reset]]: Bringing the chip to a known starting state
- [[Power-On Reset]]: The reset generated when power is first applied
- [[Brown-Out Reset]]: A reset generated when the supply drops below a threshold
- [[Reset Cause]]: Flags (in RCC CSR on STM32) recording why the chip last reset: pin, power-on, watchdog, software
- [[Boot Mode]]: What runs after reset: main flash, system memory (bootloader) or SRAM, selected by BOOT0
- [[BOOT0 Pin]]: The pin (or option bit) choosing between user flash and the built-in bootloader at reset
- [[System Memory Bootloader]]: ST's ROM bootloader that can program flash over UART, USB or I2C
- [[Option Bytes]]: Non-volatile configuration bits in flash: read protection, watchdog defaults, BOR level, boot settings
- [[Read Protection]]: Option-byte setting that stops a debugger reading flash

## Memory use
- [[Memory Budget]]: Planning how much flash and RAM each part of the firmware may use
- [[Stack Usage Analysis]]: Working out worst-case stack depth with -fstack-usage or by measurement
- [[Stack Painting]]: Filling the stack with a pattern at startup and later checking how much was overwritten
- [[Memory Test]]: Writing and reading patterns to check RAM works
- [[Execute in Place]]: Running code directly from (external) flash without copying it to RAM
- [[RAM Function]]: Code copied into RAM and run from there, e.g
- [[CCM RAM]]: Core-coupled memory on some STM32s: RAM only the CPU can reach, fast and DMA-free
- [[SRAM2]]: A second RAM block on STM32L4, with parity and retention in Standby mode
- [[Memory Alignment of DMA Buffers]]: DMA buffers must be aligned to their transfer size

## Related
- [[Firmware - Map]]
