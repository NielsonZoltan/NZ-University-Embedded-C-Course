---
tags: [concept, c-memory, group-structs-and-unions]
status: seed
---
# Struct Padding

## The idea
Bytes the compiler adds so members are aligned. Ordering members largest first reduces it.

Each type has an [[Alignment]]: on ARM, a `uint32_t` sits at an address divisible by 4, a
`uint16_t` by 2. The compiler inserts unused bytes to keep every member aligned, and adds bytes at
the end so arrays of the struct stay aligned too.

```c
struct Padded {      // offset
    uint8_t  a;      // 0
                     // 1..3 padding
    uint32_t b;      // 4
    uint8_t  c;      // 8
                     // 9..11 padding (so the next array element's b is aligned)
};                   // sizeof = 12

struct Ordered {
    uint32_t b;      // 0
    uint8_t  a;      // 4
    uint8_t  c;      // 5
                     // 6..7 padding
};                   // sizeof = 8
```

`__attribute__((packed))` removes padding, at the cost of slower (or, on some cores, faulting)
unaligned access.

## Why it matters
- RAM: on a chip with 40 KB of SRAM, arrays of badly ordered structs waste real space.
- Sending a struct over a wire or saving it to flash with `memcpy` sends the padding too, and the
  other side may lay it out differently. Serialise field by field instead (see [[Endianness]]).
- Comparing structs with `memcmp` compares the padding bytes, which may hold garbage.

## In our designs
- Module 2 exercise 5: predict the three `sizeof`s and draw the `Padded` struct byte by byte.
- ST's register structs (`GPIO_TypeDef`) are all `uint32_t` members, so there's no padding and
  each member lands exactly on its register's offset; reserved gaps are explicit `RESERVED` members.
- The Cortex-M4 handles unaligned 16/32-bit loads in hardware (slower), but `LDRD`/`LDM` and
  some peripherals still need alignment; a packed struct can cause a [[HardFault]].

## Related
- [[Alignment]]
- [[Packed Struct]]
- [[C Pointers Memory and Data - Index]]

## Check yourself
- What is `sizeof(struct { uint8_t a; uint16_t b; uint8_t c; })` on the STM32? Reorder it to shrink it.
- Why is `fwrite`/`memcpy` of a struct into a packet a bad protocol design?
- Why does a struct get padding at the *end*?

## My notes


## Sources
- Padding allowed within and at the end of a structure: ISO/IEC 9899:2011 (C11) 6.7.2.1 paragraphs 15 and 17.
- ARM type alignments: Procedure Call Standard for the Arm Architecture (AAPCS, ARM IHI 0042).
- Unaligned access support on Cortex-M4: PM0214 (STM32 Cortex-M4 programming manual).
- Module 2 exercise 5: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
