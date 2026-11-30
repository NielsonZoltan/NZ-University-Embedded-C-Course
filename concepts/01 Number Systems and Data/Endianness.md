---
tags: [concept, numbers, group-representation]
status: seed
---
# Endianness

## The idea
The order bytes of a multi-byte value are stored in memory.

Take the 32-bit value `0x12345678` stored at address `0x20000000`:

| Address | Little-endian | Big-endian |
|---|---|---|
| 0x20000000 | 0x78 | 0x12 |
| 0x20000001 | 0x56 | 0x34 |
| 0x20000002 | 0x34 | 0x56 |
| 0x20000003 | 0x12 | 0x78 |

**Little-endian** puts the least significant byte at the lowest address ("little end first").
**Big-endian** puts the most significant byte first, which is the order you'd read it aloud.

## Why it matters
Inside one program on one chip you never notice. It bites at the edges:
- Data sent over a wire (SPI sensor, network packet, file) has its own byte order, often
  big-endian ("network byte order").
- Casting a `uint8_t` buffer to `uint32_t *` reads the bytes in the CPU's order, which may not be
  the wire's order (and may also be misaligned, see [[Alignment]]).

The portable fix is to build the value from bytes with shifts, which works the same on any CPU:

```c
uint32_t be32_to_u32(const uint8_t *b) {
    return ((uint32_t)b[0] << 24) | ((uint32_t)b[1] << 16) |
           ((uint32_t)b[2] << 8)  |  (uint32_t)b[3];
}
```

## In our designs
- The STM32L412 (Cortex-M4) and the STM32N6 on the MONK module (Cortex-M55) run little-endian.
- Many I2C/SPI sensors send the high byte first (big-endian); check the sensor datasheet.
- Module 2 exercise 5 asks you to write `be32_to_u32` yourself.

## Related
- [[Little-Endian]]
- [[Big-Endian]]
- [[Byte Swap]]
- [[Number Systems and Data - Index]]

## Check yourself
- On the STM32, what byte is at the lowest address of `uint16_t x = 0xBEEF`?
- Why is building a value with shifts safer than `*(uint32_t *)buf`?
- Which instruction does the Cortex-M4 have for swapping byte order? (Look for REV in [[Disassembly]].)

## My notes


## Sources
- Cortex-M endianness and the REV instruction: ARMv7-M Architecture Reference Manual (ARM DDI 0403); STM32 Cortex-M4 programming manual PM0214.
- Module 2 exercise 5: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
