---
tags: [concept, c-library, group-headers]
status: seed
---
# limits.h

## The idea
Limits of the integer types: INT_MAX, UINT8_MAX is in stdint.h.

## Why it matters
`<limits.h>` gives the range of the basic integer types (`INT_MAX`, `LONG_MIN`, `CHAR_BIT`, `UCHAR_MAX`), which change between targets. The fixed-width limits like `UINT8_MAX` and `INT32_MAX` live in `<stdint.h>` instead.

## In our designs
- On the STM32 `int` and `long` are both 32 bits; on 64-bit Linux `long` is 64. Code that assumes `long` is 64 bits breaks on the target.
- Use these macros in range checks before converting: `if (v > UINT16_MAX) reject;`.

## Related
- [[Integer Range]]
- [[C Standard Library - Index]]

## Check yourself
- What are `INT_MAX` and `LONG_MAX` on arm-none-eabi-gcc?
- Which header has `UINT8_MAX`?

## My notes


## Sources
- Minimum magnitudes for `<limits.h>`: ISO/IEC 9899:2011 (C11) 5.2.4.2.1; `<stdint.h>` limit macros: 7.20.2.
