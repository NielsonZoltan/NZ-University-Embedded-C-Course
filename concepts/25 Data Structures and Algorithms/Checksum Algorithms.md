---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Checksum Algorithms

## The idea
Sum, XOR, Fletcher, Adler and CRC: increasing strength at increasing cost.

## Why it matters
A checksum catches corrupted data in flash, EEPROM or a packet. The cheap ones miss common errors: a plain sum can't see two bytes swapped, and XOR misses two flips in the same bit position. Fletcher and Adler catch more for little extra work, and a CRC catches all burst errors up to its width.

## In our designs
- Use a CRC for anything that crosses a wire or must be trusted after a power loss (firmware images, config blocks); the L412 has a hardware CRC unit.
- Store the checksum next to the data and check it before using the data, including at boot.

## Related
- [[Checksum]]
- [[CRC]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Which error does a simple byte sum always miss?
- Why pick a CRC over Fletcher for a firmware image?

## My notes


## Sources
- Maxino and Koopman, *The Effectiveness of Checksums for Embedded Control Networks*, IEEE Trans. Dependable and Secure Computing, 2009.
- Adler-32: RFC 1950, section 8 and 9.
- STM32L4 CRC calculation unit: ST RM0394, CRC chapter.
