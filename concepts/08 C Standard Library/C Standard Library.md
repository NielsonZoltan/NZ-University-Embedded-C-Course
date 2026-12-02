---
tags: [concept, c-library, group-library]
status: seed
---
# C Standard Library

## The idea
The functions and headers every hosted C implementation provides: string.h, stdio.h, stdlib.h, math.h and more.

The C standard defines two kinds of implementation:
- **Hosted** (your PC): the whole library, and the program starts at `main` with an OS behind it.
- **Freestanding** (bare-metal firmware, in principle): only a handful of headers that need no
  run-time support: `<stddef.h>`, `<stdint.h>`, `<stdbool.h>`, `<limits.h>`, `<float.h>`,
  `<stdarg.h>`, `<iso646.h>`, `<stdalign.h>`, `<stdnoreturn.h>`.

In practice STM32 projects link [[newlib]], so most of the hosted library is available. Use it
with care:

| Header | Fine on an MCU | Think first |
|---|---|---|
| `string.h` | `memcpy`, `memset`, `memcmp`, `strlen`, `strncmp` | `strcpy`, `strcat` (no bounds) |
| `stdio.h` | `snprintf` | `printf` (size, speed, needs [[Retargeting printf]]), file I/O |
| `stdlib.h` | `abs`, `strtol`, `qsort` | `malloc`/`free` (fragmentation), `atoi` (no error check) |
| `math.h` | `sqrtf`, `sinf` (single-precision, uses the FPU) | `sin`, `sqrt` (double: software, slow on M4) |
| `assert.h` | `assert` in debug builds | leaving asserts in release without a plan |

## Why it matters
Reusing the library saves writing (and debugging) your own `memcpy` or `strtol`. But each
function costs flash, some cost a lot of stack, and some hide `malloc` calls. Knowing what's
cheap and what isn't is part of embedded C.

## In our designs
- Every function newlib provides has its own reference note in `reference/C Library/` (tagged
  `c-standard` or `newlib-extension`), grouped by header, e.g. [[stdio.h]].
- On the Cortex-M4F, use the `f`-suffixed float functions (`sqrtf`, `fabsf`) and `float`
  constants (`1.5f`) so the FPU does the work instead of software double maths.

## Related
- [[newlib]]
- [[Freestanding vs Hosted]]
- [[C Standard Library - Index]]

## Check yourself
- Which headers must a freestanding implementation provide?
- Why is `sqrtf(x)` much faster than `sqrt(x)` on the STM32L412?
- Name two standard functions you'd avoid in firmware, and what you'd use instead.

## My notes


## Sources
- Hosted vs freestanding and the freestanding header list: ISO/IEC 9899:2011 (C11) clause 4 paragraph 6, 5.1.2.1.
- Library clauses: C11 clause 7.
- Cortex-M4 FPU is single precision only: PM0214 (STM32 Cortex-M4 programming manual).
