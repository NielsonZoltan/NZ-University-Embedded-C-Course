---
tags: [concept, numbers, group-bases]
status: seed
---
# Binary

## The idea
Base 2: every digit (bit) is 0 or 1. The native language of digital hardware.

Each place is worth twice the one to its right: 1, 2, 4, 8, 16, ... So `1011` in binary is
8 + 0 + 2 + 1 = 11 in decimal. With n bits you can count from 0 to 2ⁿ − 1 (8 bits: 0..255,
16 bits: 0..65535, 32 bits: 0..4294967295).

In C you usually write binary values in [[Hexadecimal]], because C (before C23) has no standard
binary literal. GCC accepts `0b1011` as an extension, and C23 makes it standard.

## Why it matters
A microcontroller register is just a row of bits, and each bit (or group of bits) switches
something on the chip: an output pin, an interrupt enable, a clock. To read the reference manual
and to write code that sets one bit without disturbing the others, you have to see numbers as bit
patterns, not as quantities.

## In our designs
- On the NUCLEO-L412KB the green LED is on pin PB3. Turning it on means setting **bit 3** of the
  GPIOB output data register: the value `1 << 3`, which is binary `0000 1000` (hex `0x08`).
- Module 1 exercise 4 (`set_bit`) is exactly this: `*reg |= (1 << bit);`
- When a register field in RM0394 says "bits 3:2", that's a 2-bit number living in bit positions
  3 and 2 of a 32-bit register.

```c
uint8_t reg = 0;          // 0000 0000
reg |= (1u << 3);         // 0000 1000  bit 3 set
reg |= (1u << 0);         // 0000 1001  bit 0 set as well -> value 9
```

## Related
- [[Bit]]
- [[Number Base]]
- [[Hexadecimal]]
- [[Number Systems and Data - Index]]

## Check yourself
- What is binary `1100 0011` in decimal and in hex?
- What is the largest value a 12-bit ADC result can hold, and why?
- Which bit positions are set in the value 40?

## My notes


## Sources
- Binary place values: general practice, not checked against a source.
- Binary constants: `0b` prefix is a GCC extension ("Binary constants" in the GCC manual); standard in C23 (ISO/IEC 9899:2024, 6.4.4.1).
- Module 1 exercise 4: [01_c_fundamentals/README.md](../../01_c_fundamentals/README.md)
