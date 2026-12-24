---
tags: [concept, c-library, group-library]
status: seed
---
# Syscalls

## The idea
Low-level functions newlib calls for I/O and memory (_write, _read, _sbrk). You implement them for your board.

## Why it matters
newlib is written for a system with an OS. On bare metal, the board code provides the low-level hooks it calls: `_write`/`_read` for stdio, `_sbrk` for the heap, plus stubs like `_close`, `_fstat`, `_isatty`, `_lseek`. Missing ones give link errors; wrong ones give silent output loss.

## In our designs
- STM32CubeIDE generates `Core/Src/syscalls.c` (I/O stubs; `_write` calls a weak `__io_putchar`) and `sysmem.c` (`_sbrk`). Implementing `__io_putchar` or `_write` to send over USART2 is the usual way to retarget `printf` to the ST-LINK virtual COM port (Module 3 covers UART printf retargeting).
- Use `--specs=nosys.specs` to link do-nothing stubs when you don't need I/O.

## Related
- [[Retargeting printf]]
- [[sbrk]]
- [[C Standard Library - Index]]

## Check yourself
- Which function do you implement to send `printf` output to a UART?
- What does `--specs=nosys.specs` change?

## My notes


## Sources
- newlib syscall stubs: newlib documentation, *System Calls* (libc manual, Syscalls section).
- STM32CubeIDE-generated `syscalls.c` / `sysmem.c` (any CubeIDE STM32 project).
