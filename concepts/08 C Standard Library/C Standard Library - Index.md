---
tags: [index, c-library]
status: index
gen: 6a93f52ff446
---
# C Standard Library - Index

What the standard library gives you, which parts are safe on a microcontroller, and how it connects to your hardware. Individual functions are in reference/C Library.

## Library
- [[C Standard Library]]: The functions and headers every hosted C implementation provides: string.h, stdio.h, stdlib.h, math.h and more
- [[Freestanding vs Hosted]]: A hosted implementation has the full library and an OS; a freestanding one (typical firmware) guarantees only a few headers like stdint.h
- [[newlib]]: The C library in the ARM GNU toolchain, designed for embedded systems
- [[newlib-nano]]: A smaller newlib build (--specs=nano.specs) with a lighter printf and malloc
- [[Syscalls]]: Low-level functions newlib calls for I/O and memory (_write, _read, _sbrk)
- [[Retargeting printf]]: Implementing _write (or __io_putchar) so printf output goes to a UART or SWO
- [[sbrk]]: The function malloc calls to grow the heap; on an MCU it just moves a pointer into RAM
- [[Semihosting]]: A way for target code to use the debugger host's I/O (printf to the IDE console)
- [[Reentrancy]]: Code is reentrant if it can safely be interrupted and called again before finishing
- [[Thread Safety]]: Being safe to call from several threads at once
- [[errno]]: A global error code set by some library functions

## Headers
- [[stdint.h]]: Fixed-width integer types (uint8_t, int32_t) and their limits
- [[stdbool.h]]: bool, true and false (built in from C23)
- [[stddef.h]]: size_t, ptrdiff_t, NULL and offsetof
- [[offsetof]]: A macro giving a member's byte offset inside a struct
- [[limits.h]]: Limits of the integer types: INT_MAX, UINT8_MAX is in stdint.h
- [[stdarg.h]]: Macros for variadic functions: va_list, va_start, va_arg, va_end
- [[assert.h]]: The assert macro, disabled when NDEBUG is defined
- [[errno.h]]: errno and error codes like EINVAL
- [[stdatomic.h]]: C11 atomic types (_Atomic, atomic_int) and operations like atomic_fetch_add
- [[inttypes.h]]: printf/scanf format macros for fixed-width types, like PRIu32

## Formatted I/O
- [[printf Format Specifiers]]: %d signed, %u unsigned, %x hex, %c char, %s string, %p pointer, %f float, %% a percent sign
- [[Field Width and Padding]]: %02X: at least 2 characters, padded with zeros
- [[Float printf on newlib-nano]]: newlib-nano's printf leaves out %f unless you link with -u _printf_float
- [[snprintf Safety]]: snprintf takes the buffer size and never writes past it; sprintf can overflow
- [[Format String Bug]]: Passing user data as a format string (printf(s)) can crash or leak data

## Memory and strings
- [[Memory Copy Overlap]]: memcpy requires non-overlapping areas; use memmove if they may overlap
- [[String Copy Pitfalls]]: strcpy has no bounds check, and strncpy may not add a '\0'
- [[String to Number Conversion]]: strtol and strtoul report errors and where parsing stopped; atoi reports nothing
- [[Character Classification]]: ctype.h functions like isdigit and toupper
- [[Sorting and Searching]]: qsort and bsearch work on any array using a comparison function
- [[Pseudo-Random Number]]: rand() gives repeatable pseudo-random numbers; use the hardware RNG for anything security-related
- [[Math Library]]: math.h functions: sqrt, sin, atan2, fabs
- [[libm]]: The math library; linked with -lm
- [[Time Functions]]: time.h: time_t, struct tm, mktime, strftime

## Related
- [[Firmware - Map]]
