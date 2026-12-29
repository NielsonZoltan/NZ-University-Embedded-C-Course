---
tags: [concept, algorithms, group-structures]
status: seed
---
# Queue (data structure)

## The idea
First in, first out. Usually a ring buffer in firmware.

## Why it matters
A queue hands items from a producer to a consumer in arrival order. In firmware it's usually a fixed-size ring buffer, and the main design question is what to do when it's full: drop new, drop old, or block.

## In our designs
- UART receive: the ISR enqueues bytes, the main loop dequeues them. With one producer and one consumer, a ring buffer with separate head/tail indexes needs no lock.
- Module 2 builds one (`6_ring_buffer.c`, one slot kept empty to tell full from empty).

## Related
- [[Ring Buffer]]
- [[FIFO]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- What are the three choices when a queue is full?
- Why does a single-producer, single-consumer ring buffer need no lock?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), 10.1 (stacks and queues).
- Module 2 example `02_c_in_depth/examples/6_ring_buffer.c`.
