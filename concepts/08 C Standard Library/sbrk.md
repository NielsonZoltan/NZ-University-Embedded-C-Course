---
tags: [concept, c-library, group-library]
status: seed
---
# sbrk

## The idea
The function malloc calls to grow the heap; on an MCU it just moves a pointer into RAM.

## Why it matters
`malloc` asks `_sbrk` for more memory. On bare metal `_sbrk` just moves a pointer from the end of `.bss` (`_end`) up towards the stack; nothing stops the heap and stack from colliding unless `_sbrk` checks.

## In our designs
- CubeIDE's `sysmem.c` `_sbrk` refuses to grow past `_estack - _Min_Stack_Size` and sets `errno = ENOMEM`, so `malloc` returns NULL instead of overwriting the stack: check that return.
- Many firmware projects avoid `malloc` after startup entirely, so the heap can't fragment at runtime.

## Related
- [[Heap]]
- [[Syscalls]]
- [[C Standard Library - Index]]

## Check yourself
- Where does the heap start on an STM32 CubeIDE project?
- What does CubeIDE's `_sbrk` do when the heap would reach the reserved stack?

## My notes


## Sources
- STM32CubeIDE-generated `sysmem.c` and the linker script symbols `_end`, `_estack`, `_Min_Stack_Size` (any CubeIDE STM32 project).
- newlib `_sbrk` contract: newlib documentation, *System Calls*.
