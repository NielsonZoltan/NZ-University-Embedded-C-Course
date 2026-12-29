---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Recursion vs Iteration

## The idea
Firmware usually prefers loops to recursion because stack depth must be bounded.

## Why it matters
Each recursive call uses stack, and on an MCU the stack is a few kilobytes with no guard. Depth that depends on input data can overflow silently into other memory, so firmware rules (like MISRA C) forbid recursion.

## In our designs
- Rewrite recursion as a loop, with an explicit fixed-size stack if needed; then the worst case is visible.
- GCC's `-fstack-usage` reports each function's frame; recursion makes the total unbounded.

## Related
- [[Recursion]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why is recursion riskier on an MCU than on a PC?
- What does MISRA C:2012 say about recursion?

## My notes


## Sources
- MISRA C:2012 Rule 17.2 (functions shall not call themselves, directly or indirectly).
- `-fstack-usage`: GCC manual, Developer Options.
