---
tags: [concept, algorithms, group-structures]
status: seed
---
# Hash Function

## The idea
Maps data to a fixed-size number.

## Why it matters
A hash maps a key of any size to a fixed-size number. For a hash table it needs to spread keys evenly and be fast; for detecting corruption it needs to change on small errors; for security it must be hard to reverse. Those are different functions.

## In our designs
- For table lookups of short strings, a simple multiplicative hash like FNV-1a is enough. For integrity use a CRC; for security use a cryptographic hash (SHA-256), never a CRC.
- Hash into a power-of-two table with `& (size - 1)` only if the hash mixes its low bits well.

## Related
- [[CRC]]
- [[Hash Table]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why is CRC-32 a poor choice for protecting against deliberate tampering?
- What property makes a hash good for a hash table?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 11.3 (hash functions).
- FNV hash: Fowler, Noll, Vo, IETF draft *The FNV Non-Cryptographic Hash Algorithm*.
