---
tags: [concept, algorithms, group-structures]
status: seed
---
# Free List

## The idea
A linked list of unused blocks.

## Why it matters
A free list links the unused blocks together, storing the `next` pointer inside each free block itself, so tracking free memory costs no extra RAM. Allocating pops the head; freeing pushes the block back.

## In our designs
- This is how a [[Fixed-Size Pool Allocator]] works internally: blocks must be at least pointer-sized (4 bytes on the STM32) and suitably aligned.
- Popping and pushing must be protected if both an ISR and the main loop allocate.

## Related
- [[Fixed-Size Pool Allocator]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Where is the `next` pointer stored in a free list?
- What is the smallest block size a free list can manage on a 32-bit MCU?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 10.3 (implementing pointers and objects: the free list).
