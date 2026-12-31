---
tags: [concept, rtos, group-freertos]
status: seed
---
# FreeRTOS Heap Schemes

## The idea
heap_1 to heap_5: allocators from never-free to coalescing.

## Why it matters
FreeRTOS gets memory for tasks, queues and semaphores from one of five allocators, and the choice decides whether you can delete objects and whether the heap fragments. Most firmware creates everything at start-up and never frees, which is exactly what heap_1 is for; heap_4 is the general-purpose default.

## In our designs
- heap_1: allocate only, never free. heap_2: free but no merging of free blocks (superseded by heap_4). heap_3: wraps the C library `malloc`/`free` with the scheduler suspended. heap_4: first fit and merges adjacent free blocks. heap_5: heap_4 spread over several non-contiguous RAM regions, set up with `vPortDefineHeapRegions()`.
- `configTOTAL_HEAP_SIZE` sets the heap size for heap_1/2/4; check `xPortGetMinimumEverFreeHeapSize()` after a long run to size it.
- Avoid both: create objects statically ([[Static Task Allocation]]).

## Related
- [[Dynamic Memory Allocation]]
- [[FreeRTOS]]
- [[RTOS - Index]]

## Check yourself
- Which scheme fits firmware that creates all tasks at start-up and never deletes them?
- Why would a board with SRAM split into two blocks use heap_5?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Heap Memory Management' chapter.

