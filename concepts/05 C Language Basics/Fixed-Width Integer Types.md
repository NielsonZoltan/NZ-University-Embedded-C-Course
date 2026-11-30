---
tags: [concept, c, group-types]
status: seed
---
# Fixed-Width Integer Types

## The idea
uint8_t, int16_t, uint32_t and friends from stdint.h: exact sizes on every platform.

C's plain types only have minimum sizes: `int` is at least 16 bits, `long` at least 32. On your
PC `int` is 32 bits, on an old 8-bit MCU it's 16, and `long` is 64 bits on 64-bit Linux but 32 on
Windows and on ARM. `<stdint.h>` fixes this:

| Type | Bits | Range |
|---|---|---|
| `uint8_t` / `int8_t` | 8 | 0..255 / −128..127 |
| `uint16_t` / `int16_t` | 16 | 0..65535 / −32768..32767 |
| `uint32_t` / `int32_t` | 32 | 0..4.29e9 / ±2.1e9 |
| `uint64_t` / `int64_t` | 64 | huge (slower on a 32-bit MCU) |

Also useful: `uintptr_t` (an integer big enough for a pointer), `size_t` (from `<stddef.h>`, for
sizes and indexes), and the `UINT32_MAX`-style limit macros.

## Why it matters
- Registers and protocol fields have exact widths. A 16-bit sensor value must go in a 16-bit type.
- Code moved between your PC (Modules 1-2) and the STM32 (Module 3+) behaves the same.
- The width tells the reader what range you expect, so overflow bugs are easier to spot.

Fixed width doesn't remove [[Integer Promotion]]: `uint8_t + uint8_t` is still computed as `int`.

## In our designs
- ST's headers declare every register as `volatile uint32_t` (wrapped in the `__IO` macro).
- Module 1 exercise 4 uses `uint8_t` for an 8-bit "register"; Module 2 uses `uint16_t` for ADC
  results and `uint32_t` for intermediate products.
- On the Cortex-M4, `int` and `long` are both 32 bits and pointers are 32 bits (on your 64-bit PC
  pointers are 64), which is why Module 2's `sizeof(buf)` answer differs between PC and board.

## Related
- [[stdint.h]]
- [[Integer Types]]
- [[C Language Basics - Index]]

## Check yourself
- Why is `int` a bad choice for a variable holding a 16-bit register value?
- What's the largest value a `uint16_t` holds? What does `(uint16_t)70000` become?
- What type would you use for an array index, and why?

## My notes


## Sources
- `<stdint.h>` exact-width types: ISO/IEC 9899:2011 (C11) 7.20.1.1 (7.18 in C99).
- Minimum ranges of plain types: C11 5.2.4.2.1.
- Type sizes on ARM: Procedure Call Standard for the Arm Architecture (AAPCS, ARM IHI 0042), fundamental data types.
