---
tags: [concept, algorithms, group-structures]
status: seed
---
# Hash Table

## The idea
Maps keys to values via a hash function for fast lookup.

## Why it matters
A hash table finds a value by key in O(1) on average. Collisions, a poor hash or a nearly full table make it slow, and the worst case is O(n), which matters for real-time code.

## In our designs
- In firmware, keys are often small integers: a direct [[Lookup Array]] is simpler and always O(1). Use a hash table for sparse or string keys.
- Fixed-size open addressing (no per-entry allocation) keeps memory static; keep the load factor under about 0.7.

## Related
- [[Hash Function]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What is the worst-case lookup time of a hash table, and when does it happen?
- When would you use a lookup array instead?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), ch. 11 (hash tables: chaining 11.2, open addressing 11.4).
