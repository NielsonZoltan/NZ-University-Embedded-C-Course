---
tags: [concept, algorithms, group-structures]
status: seed
---
# Heap (data structure)

## The idea
A tree where each parent is smaller (or larger) than its children: a priority queue.

## Why it matters
A binary heap stored in an array always has the smallest (or largest) item at index 0. Insert and remove-top are O(log n), which makes it the usual priority queue. It has nothing to do with the `malloc` heap.

## In our designs
- Software timer lists can be kept as a min-heap on expiry time: the next timer to fire is always at the top.
- The array layout needs no pointers: children of `i` are `2i + 1` and `2i + 2`.

## Related
- [[Priority Queue]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Where are the children of element 3 in an array heap?
- Is the heap data structure related to `malloc`'s heap?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), ch. 6 (heaps 6.1-6.4, priority queues 6.5).
