---
tags: [concept, algorithms, group-structures]
status: seed
---
# Data Structure

## The idea
A way of organising data for the operations you need.

## Why it matters
Pick the structure for the operations you need: append and remove from the ends (ring buffer), look up by key (array or hash table), always take the most urgent (heap). The wrong one turns a cheap operation into a slow or memory-hungry one.

## In our designs
- Firmware favours structures with a fixed size decided at compile time (arrays, ring buffers, pools), so memory use is known and can't fail at runtime.
- Module 2 builds a ring buffer, the most common structure in firmware.

## Related
- [[Algorithm]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Which structure fits a UART receive path, and why?
- Why do firmware projects avoid structures that allocate per element?

## My notes


## Sources
- Cormen, Leiserson, Rivest, Stein, *Introduction to Algorithms*, 3rd ed. (CLRS), part III introduction (data structures).
- Module 2 example `02_c_in_depth/examples/6_ring_buffer.c`.
