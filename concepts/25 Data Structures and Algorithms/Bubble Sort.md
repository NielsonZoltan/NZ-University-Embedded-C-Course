---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Bubble Sort

## The idea
The textbook O(n²) sort: swap neighbours until sorted. Rarely the right choice.

## Why it matters
Bubble sort is O(n²) and does more swaps than insertion sort on the same data. It shows up in textbooks because it's easy to explain, not because it's a good choice.

## In our designs
- If you need a simple sort for a small array, use [[Insertion Sort]] instead: same simplicity, fewer moves, fast on nearly sorted data.

## Related
- [[Sorting Algorithm]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- How many passes does bubble sort need, at most, for n items?
- Name a simple sort that beats bubble sort on nearly sorted data.

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), problem 2-2 (correctness of bubblesort).
