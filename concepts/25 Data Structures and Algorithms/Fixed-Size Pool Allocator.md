---
tags: [concept, algorithms, group-structures]
status: seed
---
# Fixed-Size Pool Allocator

## The idea
Hands out equal blocks from a static array using a free list.

## Why it matters
A pool hands out equal-sized blocks from a static array. Allocation and freeing are O(1) and there's no fragmentation, so it's safe at runtime where `malloc` isn't.

## In our designs
- Use pools for message buffers or packet objects; the pool size is a compile-time constant, so a full pool is a known, testable condition.
- Freeing a block twice corrupts the free list: guard it in debug builds.

## Related
- [[Memory Pool]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why can't a fixed-size pool fragment?
- What should your code do when the pool is empty?

## My notes


## Sources
- Pool allocation in RTOSes: FreeRTOS `heap_1`..`heap_5` documentation and Zephyr *Memory Slabs* (both describe fixed-block allocators; general practice).
