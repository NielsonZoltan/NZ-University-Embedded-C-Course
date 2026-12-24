---
tags: [concept, algorithms, group-structures]
status: seed
---
# Stack (data structure)

## The idea
Last in, first out.

## Why it matters
Last in, first out: push and pop at one end in O(1). Undo histories, expression parsing and depth-first walks all use one. The CPU's call stack is the same idea in hardware.

## In our designs
- Implement as a fixed array plus a top index; check for overflow on push and underflow on pop.
- Replacing recursion with a loop usually means adding an explicit stack like this.

## Related
- [[Stack]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What two checks does a fixed-array stack need?
- How is the Cortex-M call stack like this structure, and which way does it grow?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 10.1 (stacks and queues).
- Cortex-M full-descending stack: Armv7-M Architecture Reference Manual DDI0403E, B1.4.1 (the Arm core registers, SP).
