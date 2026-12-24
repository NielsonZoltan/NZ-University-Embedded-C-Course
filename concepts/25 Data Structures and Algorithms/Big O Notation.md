---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Big O Notation

## The idea
How time or memory grows with input size: O(1), O(log n), O(n), O(n²).

## Why it matters
Big O tells you how cost grows as the input grows, not how fast one run is. An O(n²) routine that is fine for 10 items takes 10,000× longer for 1,000. On an MCU that's the difference between meeting a deadline and missing it.

## In our designs
- Constants matter at firmware sizes: for n = 8, a linear scan often beats a hash table. Use Big O to rule out what won't scale, then measure the rest (a cycle counter like DWT CYCCNT on the M4).
- Memory has a Big O too: a recursive algorithm's stack use is part of its cost.

## Related
- [[Algorithm]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Order these: O(n), O(1), O(n log n), O(log n), O(n²).
- If doubling n quadruples the run time, what is the likely complexity?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), ch. 3 (growth of functions).
- DWT cycle counter: Armv7-M Architecture Reference Manual DDI0403E, C1.8 (Data Watchpoint and Trace unit).
