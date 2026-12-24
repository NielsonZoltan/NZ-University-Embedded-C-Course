---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Linear Search

## The idea
Checking each element in turn: O(n).

## Why it matters
Checking each element in turn is O(n), needs no sorting, and is the fastest option for small arrays because it's simple and predictable.

## In our designs
- For tables of up to a few dozen entries (command names, pin maps) a linear search is usually right; switch to [[Binary Search]] when measurement says so.
- Put the most frequent items first to cut the average time.

## Related
- [[Binary Search]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- When does a linear search beat a binary search?
- What's the worst-case number of comparisons for n items?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), exercise 2.1-3 (linear search).
