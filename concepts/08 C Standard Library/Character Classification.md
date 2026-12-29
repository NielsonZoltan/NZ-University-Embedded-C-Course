---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# Character Classification

## The idea
ctype.h functions like isdigit and toupper. Pass them unsigned char values.

## Why it matters
`isdigit`, `isalpha`, `isspace`, `toupper` and the rest take an `int` that must be `EOF` or a value representable as `unsigned char`. Passing a plain `char` that holds a byte above 0x7F is negative on targets where `char` is signed, which is undefined behaviour and can index outside the lookup table.

## In our designs
- When parsing a command typed over the UART, cast each byte: `isdigit((unsigned char)c)`.
- On ARM GCC plain `char` is unsigned, so the bug hides on the target and shows up when the same parser runs in a PC unit test, where `char` is usually signed.

## Related
- [[ctype.h]]
- [[C Standard Library - Index]]

## Check yourself
- Why is `isspace(buf[i])` risky when `buf` is `char[]`, and how do you fix it?
- Is plain `char` signed or unsigned on arm-none-eabi-gcc? On x86-64 Linux GCC?

## My notes


## Sources
- `<ctype.h>` argument rule: ISO/IEC 9899:2011 (C11) 7.4 paragraph 1.
- `char` signedness is implementation-defined: C11 6.2.5 paragraph 15. Unsigned by default on ARM AAPCS: Arm *Procedure Call Standard for the Arm Architecture* (AAPCS), data types section.
