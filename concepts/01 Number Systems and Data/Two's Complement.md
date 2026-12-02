---
tags: [concept, numbers, group-integers]
status: seed
---
# Two's Complement

## The idea
The standard way to store signed integers: negate by inverting all bits and adding 1. Addition works the same as for unsigned.

In 8 bits the top bit is worth −128 instead of +128. So `1111 1111` is −128 + 127 = −1, and
`1000 0000` is −128. The range of an n-bit signed value is −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 (int8_t: −128..127).

Example, −5 in 8 bits: 5 is `0000 0101`, invert → `1111 1010`, add 1 → `1111 1011` (`0xFB`).

The neat part: the adder in the CPU doesn't care. `0xFB + 0x05` = `0x100`, which in 8 bits is
`0x00`: −5 + 5 = 0. One adder handles signed and unsigned numbers.

## Why it matters
- The same bits mean different numbers depending on the type. `0xFF` is 255 as `uint8_t` and
  −1 as `int8_t`. Mixing signed and unsigned in a comparison gives surprises (Module 2 exercise
  4: `-1 < 1u` is false, because −1 becomes 4294967295).
- Sign-extending a 12-bit or 16-bit sensor reading into an `int32_t` needs the top bit copied
  upwards (see [[Sign Extension]]).
- Signed overflow is [[Undefined Behaviour]] in C, even though the hardware would just wrap.

## In our designs
- Many SPI/I2C sensors (IMUs, temperature sensors) send signed 16-bit values as two bytes. You
  rebuild them as `int16_t v = (int16_t)((hi << 8) | lo);`.
- Cortex-M4 (STM32L412) and Cortex-M55 (STM32N6 on the MONK module) both use two's complement for
  every signed integer instruction.

## Related
- [[Signed Integer]]
- [[Ones' Complement]]
- [[Sign Extension]]
- [[Number Systems and Data - Index]]

## Check yourself
- Write −1, −2 and −128 as 8-bit two's complement in hex.
- What is `(int8_t)0x80`? And `(uint8_t)-3`?
- Why does `-1 < 1u` evaluate to 0 in C?

## My notes


## Sources
- C11 (ISO/IEC 9899:2011) 6.2.6.2 allows sign-and-magnitude, ones' complement or two's complement; C23 requires two's complement.
- Signed/unsigned conversion rules: C11 6.3.1.3 and 6.3.1.8.
- Module 2 exercise 4: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
