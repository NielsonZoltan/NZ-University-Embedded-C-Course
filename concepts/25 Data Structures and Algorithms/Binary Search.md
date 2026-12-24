---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Binary Search

## The idea
Halving a sorted array each step: O(log n).

## Why it matters
Halving the range each step finds an item among 1,000 in about 10 comparisons instead of up to 1,000. It only works on sorted data, and the classic off-by-one and overflow bugs in the midpoint calculation are easy to write.

## In our designs
- Calibration tables and sorted lookup tables in flash (sensor curve points, command names) are searched this way.
- Compute the midpoint as `lo + (hi - lo) / 2`, not `(lo + hi) / 2`, so it can't overflow.

## Related
- [[Linear Search]]
- [[bsearch()]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- How many comparisons, at most, to search 1,024 sorted items?
- Why can `(lo + hi) / 2` fail, and what is the fix?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), exercise 2.3-5 (binary search).
- C library version: ISO/IEC 9899:2011 7.22.5.1 (`bsearch`).
