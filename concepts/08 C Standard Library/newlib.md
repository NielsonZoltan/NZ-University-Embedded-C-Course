---
tags: [concept, c-library, group-library]
status: seed
---
# newlib

## The idea
The C library in the ARM GNU toolchain, designed for embedded systems.

On your PC, `printf` and `malloc` come from the operating system's C library (UCRT on Windows,
glibc on Linux). A microcontroller has no operating system, so the ARM GNU toolchain ships
**newlib**: a full [[C Standard Library]] (`string.h`, `stdio.h`, `stdlib.h`, `math.h`, ...)
that runs on bare metal.

newlib can't know how to talk to *your* hardware, so anything that touches the outside world
ends in a small set of low-level hooks, the [[Syscalls]]: `_write`, `_read`, `_sbrk` (grow the
heap), `_close`, `_lseek`, `_fstat`, `_isatty`, `_exit`, `_kill`, `_getpid`. You (or CubeIDE's
generated `syscalls.c` and `sysmem.c`) provide them.

**newlib-nano** is a smaller build of the same library: much smaller `printf`/`scanf` and
`malloc`. It's selected with `--specs=nano.specs`. Its `printf` doesn't print floats unless you
also link with `-u _printf_float`.

## Why it matters
- Calling `printf` can pull in tens of kB of code; check the [[Map File]] to see what each library
  function costs.
- "undefined reference to `_write`" or `_sbrk` at link time means a syscall stub is missing.
- `printf("%f")` printing nothing (or blank) on the board is the nano float option, not your bug.
- newlib functions use some global state (`errno`, `_impure_ptr`); with an RTOS that needs
  care (FreeRTOS has an option for newlib reentrancy).

## In our designs
- CubeIDE projects for the STM32L412 link newlib-nano by default (Project → Properties → C/C++
  Build → Settings → MCU Settings → "Runtime library: Reduced C"); the float-printf tick-box
  there adds `-u _printf_float`.
- The generated `Core/Src/syscalls.c` provides `_write`, which calls `__io_putchar`; you supply
  that to send characters over USART2 ([[Retargeting printf]]).
- Every newlib function has a reference note in `reference/C Library/`.

## Related
- [[newlib-nano]]
- [[Syscalls]]
- [[C Standard Library - Index]]

## Check yourself
- What's the difference between newlib and newlib-nano, and how do you pick one?
- Your link fails with "undefined reference to `_sbrk`". What's missing and what does it do?
- Why might `printf("%.2f", v)` print nothing on the STM32?

## My notes


## Sources
- newlib project documentation (sourceware.org/newlib), "System Calls" section of the libc manual.
- `nano.specs`, `-u _printf_float`: Arm GNU Toolchain readme (general practice, not checked against a specific version's document).
- Generated `syscalls.c`/`sysmem.c`: STM32CubeIDE project template.
