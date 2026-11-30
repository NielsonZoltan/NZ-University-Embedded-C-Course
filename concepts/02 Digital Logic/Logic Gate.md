---
tags: [concept, logic, group-gates]
status: seed
---
# Logic Gate

## The idea
A circuit computing a boolean function of its inputs.

The basic gates and their truth tables (A, B in; Y out):

| A | B | AND | OR | XOR | NAND | NOR |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

NOT just flips its one input. NAND (or NOR) alone can build every other gate, which is why chips
are mostly made of them. Inside a CMOS chip each gate is a few MOSFETs pulling the output to the
supply or to ground.

## Why it matters
- C's bitwise operators are these gates applied to every bit of a word at once: `&` is AND, `|`
  is OR, `^` is XOR, `~` is NOT. A [[Bit Mask]] is a gate with one input held fixed.
- On a board you meet real gate chips (74-series logic, level shifters, buffers) for gluing
  signals together, inverting an [[Active Low]] signal, or combining fault lines.

## In our designs
- An interrupt line that should fire if *any* of several faults is active is an OR (often built
  with [[Open-Drain Output|open-drain]] outputs on one wire, a "wired-AND" of active-low signals).
- Hardware dead time and fault latches on motor-drive carriers are gate logic outside the MCU, so
  they work even if firmware has hung.

## Related
- [[AND Gate]]
- [[OR Gate]]
- [[NOT Gate]]
- [[Digital Logic - Index]]

## Check yourself
- Draw the truth table for A XOR B XOR C. What does it compute?
- How do you make a NOT gate from one NAND gate?
- Which C operator would you use to flip bit 5 of a register, and which gate is that?

## My notes


## Sources
- Truth tables and gate universality: general practice, not checked against a source.
- C bitwise operators: ISO/IEC 9899:2011 (C11) 6.5.10-6.5.12, 6.5.3.3.
