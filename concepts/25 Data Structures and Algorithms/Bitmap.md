---
tags: [concept, algorithms, group-structures]
status: seed
---
# Bitmap

## The idea
An array of bits, one per item, for flags or allocation.

## Why it matters
One bit per item packs 32 flags into one `uint32_t`: free/used blocks in a pool, which channels have new data, which faults are active. Tests and updates are single AND/OR operations, and a whole word can be checked for 'any set' at once.

## In our designs
- Set, clear and test with `map[i / 32] |= 1u << (i % 32)` and friends; when an ISR and the main loop both write the same word, the read-modify-write needs a critical section or an atomic.
- Find the first free block with `__builtin_ctz(~word)`.

## Related
- [[Bit Mask]]
- [[Population Count]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- How many bytes does a bitmap for 1,000 items need?
- Why can `flags |= BIT3;` in an ISR lose a bit set by `main`?

## My notes


## Sources
- Warren, *Hacker's Delight*, 2nd ed., ch. 5 (counting bits) for population count and find-first-set.
