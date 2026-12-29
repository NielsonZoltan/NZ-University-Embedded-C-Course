---
tags: [concept, algorithms, group-structures]
status: seed
---
# Intrusive Linked List

## The idea
A list where the link pointers live inside the objects themselves, so no extra allocation is needed.

## Why it matters
The `next`/`prev` links live inside the object, so putting it on a list needs no separate node allocation. One object can be on several lists through several link fields.

## In our designs
- RTOS task control blocks and driver request objects use this; you get back from the link to the object with a `container_of` macro built on `offsetof`.
- The object must outlive its time on the list: removing it while it's linked corrupts the list.

## Related
- [[Linked List]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why does an intrusive list need no allocation per insert?
- How does `container_of` find the object from a pointer to its link field?

## My notes


## Sources
- Linux kernel `include/linux/list.h` and `container_of` in `include/linux/container_of.h`.
- `offsetof`: ISO/IEC 9899:2011 7.19 paragraph 3.
