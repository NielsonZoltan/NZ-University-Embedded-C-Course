---
tags: [concept, c-library, group-formatted-i-o]
status: seed
---
# Field Width and Padding

## The idea
%02X: at least 2 characters, padded with zeros.

## Why it matters
Fixed-width output lines up in logs and terminals and makes register dumps readable: `0x0A`, not `0xA`. The width is a minimum, never a limit: a value wider than the field is printed in full.

## In our designs
- Module 5's I2C scanner prints addresses with `0x%02X`, two uppercase hex digits zero-padded.
- For 32-bit registers use `0x%08lX` with a cast to `unsigned long` (see [[printf Format Specifiers]]).

## Related
- [[printf Format Specifiers]]
- [[C Standard Library - Index]]

## Check yourself
- What does `printf("[%4d][%-4d][%04d]", 7, 7, 7)` print?
- What does `%02X` print for the value 0x1AB?

## My notes


## Sources
- Flags, field width and precision: ISO/IEC 9899:2011 (C11) 7.21.6.1 paragraphs 4-6.
- Module 5 example `05_spi_i2c/examples/i2c_scanner.c`.
