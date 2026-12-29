---
tags: [concept, algorithms, group-structures]
status: seed
---
# Binary Search Tree

## The idea
A tree where left children are smaller and right children larger.

## Why it matters
A BST keeps items in order and finds, inserts or deletes in O(log n), but only while it stays balanced. Inserting already-sorted data turns it into a linked list with O(n) operations.

## In our designs
- Rare in small firmware: a sorted array with [[Binary Search]] does the same lookups with no pointers, no allocation and better cache/flash behaviour, as long as the data doesn't change often.
- If you need ordered inserts at runtime, use a balanced variant or a fixed-size sorted array.

## Related
- [[Binary Search]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What shape does a BST take if you insert 1, 2, 3, 4, 5 in order?
- When does a sorted array beat a BST?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), ch. 12 (binary search trees); balanced trees: ch. 13 (red-black trees).
