---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Sorting Algorithm

## The idea
Putting items in order: insertion sort for small arrays, quicksort or merge sort for big ones.

## Why it matters
Sort choice depends on size and constraints: insertion sort for small or nearly sorted arrays, heapsort for guaranteed O(n log n) with no extra memory, quicksort for speed on average (but O(n²) worst case and recursion), merge sort when you need stability and have spare memory.

## In our designs
- In firmware, sorting is usually small and occasional (a median filter, a sorted config table); insertion sort covers most of it.
- Avoid `qsort` in time-critical code: its run time depends on the data and it recurses.

## Related
- [[Insertion Sort]]
- [[qsort()]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Which sort gives O(n log n) worst case with O(1) extra memory?
- Why might quicksort be a bad fit for a hard real-time path?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), ch. 2 (insertion, merge), ch. 6 (heapsort), ch. 7 (quicksort), 8.1 (lower bound for comparison sorts).
