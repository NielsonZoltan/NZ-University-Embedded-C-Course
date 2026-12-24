---
tags: [concept, c-library, group-headers]
status: seed
---
# stdint.h

## The idea
Fixed-width integer types (uint8_t, int32_t) and their limits.

## Why it matters
`<stdint.h>` gives exact-width types (`uint8_t`, `int32_t`) for registers and wire formats, and their limits (`UINT8_MAX`, `INT32_MIN`). `int` and `long` change size between targets; these don't.

## In our designs
- CMSIS register structs use `uint32_t` fields (`__IO uint32_t MODER`), and the course code uses fixed-width types for any value that maps to hardware.
- `uint32_t` is `unsigned long` on arm-none-eabi, so print it with `%lu` and a cast, or `PRIu32` (see [[printf Format Specifiers]]).

## Related
- [[Fixed-Width Integer Types]]
- [[C Standard Library - Index]]

## Check yourself
- Why is `uint32_t` better than `unsigned int` for a register value?
- Which header gives `PRIu32`?

## My notes


## Sources
- `<stdint.h>`: ISO/IEC 9899:2011 (C11) 7.20; format macros in `<inttypes.h>`: 7.8.1.
- CMSIS device header register types: Arm CMSIS-Core documentation, *Peripheral Access*.
