---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Insertion Sort

## The idea
Simple O(n²) sort that is fast for small or nearly sorted arrays.

## Why it matters
Insertion sort is O(n²) in general but O(n) on nearly sorted data, uses no extra memory, is stable, and has tiny code. For arrays of a few dozen items it often beats quicksort.

## In our designs
- Good for keeping a short list sorted as values arrive (a median filter window, the N largest readings).
- Library quicksorts switch to insertion sort for small partitions for the same reason.

## Related
- [[Sorting Algorithm]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why is insertion sort fast on nearly sorted data?
- What does 'stable' mean for a sort, and is insertion sort stable?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 2.1 (insertion sort).
