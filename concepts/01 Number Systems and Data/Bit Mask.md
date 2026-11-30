---
tags: [concept, numbers, group-bit-manipulation]
status: seed
---
# Bit Mask

## The idea
A pattern with 1s in the bit positions you care about, used with AND/OR/XOR to read or change only those bits.

The four moves to know by heart:

```c
reg |=  MASK;          // set the masked bits, leave the rest
reg &= ~MASK;          // clear the masked bits
reg ^=  MASK;          // toggle the masked bits
if (reg & MASK) {...}  // test: non-zero if any masked bit is set
```

For a field wider than one bit (say bits 3:2), clear it first, then write the new value shifted
into place:

```c
#define MODE_POS  2u
#define MODE_MSK  (0x3u << MODE_POS)          // 0b1100
reg = (reg & ~MODE_MSK) | ((2u << MODE_POS) & MODE_MSK);
```

## Why it matters
A register controls many things at once. Writing a whole value (`reg = 0x08`) wipes every other
bit, which can switch off a pin or a peripheral someone else set up. Masks let you touch only your
bits. This "read-modify-write" is most of register-level firmware.

## In our designs
- ST's CMSIS header `stm32l412xx.h` defines `_Pos` and `_Msk` names for every field, e.g.
  `GPIO_MODER_MODE3_Msk`. Use those instead of magic numbers.
- Putting PB3 (the NUCLEO-L412KB LED) into output mode means writing `01` into MODER bits 7:6:
  `GPIOB->MODER = (GPIOB->MODER & ~GPIO_MODER_MODE3_Msk) | (1u << GPIO_MODER_MODE3_Pos);`
- Read-modify-write is **not** [[Atomic Operation|atomic]]: if an interrupt changes the same
  register in between, its change is lost. The GPIO BSRR register exists to avoid exactly that.

## Related
- [[Bitwise AND]]
- [[Set a Bit]]
- [[Clear a Bit]]
- [[Number Systems and Data - Index]]

## Check yourself
- Write the C to clear bits 4 and 5 of `x` and leave the rest.
- Why is `reg & ~MASK` written with `~`, and what would `reg & MASK` do instead?
- Why is `if (reg & MASK == MASK)` wrong? (Hint: [[Operator Precedence]].)

## My notes


## Sources
- Bitwise operators: ISO/IEC 9899:2011 (C11) 6.5.10-6.5.12 and 6.5.3.3 (`~`).
- `_Pos`/`_Msk` macros: ST `stm32l412xx.h` (CMSIS device header, see [[STM32L412 Register Map]]).
- GPIO MODER field encoding: RM0394, GPIO registers section.
