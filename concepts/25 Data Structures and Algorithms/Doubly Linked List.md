---
tags: [concept, algorithms, group-structures]
status: seed
---
# Doubly Linked List

## The idea
Nodes with both next and previous pointers, for O(1) removal.

## Why it matters
With a `prev` pointer as well as `next`, you can remove a node in O(1) when you already have a pointer to it, without walking from the head. The cost is one more pointer per node and more pointer updates to get right.

## In our designs
- RTOS kernels keep ready and delayed task lists this way, so a task can leave a list instantly.
- Use a circular list with a sentinel head node to remove the special cases for empty lists and list ends.

## Related
- [[Linked List]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why is removal O(1) in a doubly linked list but O(n) in a singly linked one?
- What does a sentinel node simplify?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 10.2 (linked lists, sentinels).
