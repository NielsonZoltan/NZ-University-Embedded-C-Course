---
tags: [concept, algorithms, group-structures]
status: seed
---
# Priority Queue

## The idea
A queue that always returns the most important item first.

## Why it matters
A priority queue returns the most important item first, not the oldest. Event schedulers, software timers and RTOS ready lists are all priority queues.

## In our designs
- With few priority levels (like an RTOS with 8 priorities), an array of FIFO queues plus a bitmap of non-empty levels gives O(1) pick-next using `CLZ`.
- For many distinct keys (timer expiry times) use a [[Heap (data structure)]].

## Related
- [[Heap (data structure)]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- How does a bitmap plus CLZ find the highest ready priority in one step?
- Why isn't a plain FIFO enough for a timer list?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 6.5 (priority queues).
- FreeRTOS port optimised task selection (`configUSE_PORT_OPTIMISED_TASK_SELECTION`, uses CLZ): FreeRTOS documentation.
