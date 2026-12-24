---
tags: [concept, algorithms, group-structures]
status: seed
---
# Linked List

## The idea
Nodes each pointing to the next. Flexible, but each access follows pointers.

## Why it matters
Linked lists grow and shrink by relinking nodes, with O(1) insert and remove at a known point. Each access follows pointers (no random access), and allocating nodes one at a time fragments memory.

## In our designs
- Firmware avoids `malloc`-per-node lists; use an [[Intrusive Linked List]] or nodes from a fixed pool.
- For FIFO data a ring buffer is almost always better: contiguous, no pointers, fixed size.

## Related
- [[Intrusive Linked List]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What does finding the k-th element cost in a linked list?
- Why are per-node allocations a problem on an MCU?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 10.2 (linked lists).
