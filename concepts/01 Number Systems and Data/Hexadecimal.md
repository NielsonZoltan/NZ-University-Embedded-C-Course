---
tags: [concept, numbers, group-bases]
status: seed
---
# Hexadecimal

## The idea
Base 16 (0-9, A-F). One hex digit is exactly 4 bits, so hex is a compact way to write binary.

| Hex | Binary | | Hex | Binary |
|---|---|---|---|---|
| 0 | 0000 | | 8 | 1000 |
| 1 | 0001 | | 9 | 1001 |
| 2 | 0010 | | A | 1010 |
| 3 | 0011 | | B | 1011 |
| 4 | 0100 | | C | 1100 |
| 5 | 0101 | | D | 1101 |
| 6 | 0110 | | E | 1110 |
| 7 | 0111 | | F | 1111 |

To convert, split the binary into groups of four from the right and swap each group for its
digit: `1010 0111` → `0xA7`. Going back is the same table in reverse. In C, a hex literal starts
with `0x`.

## Why it matters
Addresses, register values and bit masks are all written in hex in datasheets, reference manuals,
the debugger and the [[Map File]]. A 32-bit register is exactly 8 hex digits, so you can read
which bits are set at a glance: `0x00000100` has bit 8 set, because the third digit from the
right covers bits 8-11.

## In our designs
- The STM32L412's flash starts at `0x08000000` and SRAM at `0x20000000`; peripherals live from
  `0x40000000` up (see [[Memory Map]]).
- In the debugger's register view you'll see values like `GPIOB->ODR = 0x00000008`: the LED bit
  (bit 3) is set.
- Module 1 prints `reg` with `printf("0x%02X\n", reg)`: two hex digits, zero-padded, uppercase.

## Related
- [[Nibble]]
- [[Binary]]
- [[Hex Literal]]
- [[Number Systems and Data - Index]]

## Check yourself
- Convert `0x3C` to binary without a calculator.
- Which bits are set in `0x8001`?
- Why does a 32-bit address always print as 8 hex digits?

## My notes


## Sources
- Hexadecimal constants: ISO/IEC 9899:2011 (C11) 6.4.4.1 Integer constants.
- STM32L412 memory addresses: RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual), memory map section.
