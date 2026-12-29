---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Bit Twiddling Hacks

## The idea
Clever bitwise tricks like testing a power of two or counting bits.

## Why it matters
A few bitwise identities replace loops in hot code: `x & (x - 1)` clears the lowest set bit, `x & -x` isolates it, and `(x & (x - 1)) == 0` tests for a power of two. They are fast but cryptic, so name them in a helper with a comment.

## In our designs
- Use the compiler built-ins instead of hand-written tricks where they exist: `__builtin_popcount`, `__builtin_ctz`, `__builtin_clz` (the M4 has a single-cycle `CLZ` instruction).
- Power-of-two ring buffer sizes let `% size` become `& (size - 1)`.

## Related
- [[Power-of-Two Check]]
- [[Population Count]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What does `x & (x - 1)` do to `0b10110000`?
- Why does `(x & (x - 1)) == 0` also return true for 0, and does that matter?

## My notes


## Sources
- Warren, *Hacker's Delight*, 2nd ed., ch. 2 (basics) and ch. 5 (counting bits).
- Sean Eron Anderson, *Bit Twiddling Hacks*, graphics.stanford.edu/~seander/bithacks.html.
- `CLZ`: Armv7-M Architecture Reference Manual DDI0403E, A7.7.24.
