---
tags: [concept, rtos, group-freertos]
status: seed
---
# Static Task Allocation

## The idea
Creating tasks and queues with memory you provide, avoiding the heap.

## Why it matters
Creating tasks and queues with memory you declare means the linker accounts for all RTOS RAM at build time and nothing can fail for lack of heap at run time. Safety-minded projects often disable dynamic allocation entirely.

## In our designs
- `configSUPPORT_STATIC_ALLOCATION` 1, then `xTaskCreateStatic(fn, name, depth, param, prio, stackBuf, &tcb)` with `static StackType_t stackBuf[depth]` and `static StaticTask_t tcb`; `xQueueCreateStatic` and friends work the same way.
- You must also provide `vApplicationGetIdleTaskMemory()` (and `vApplicationGetTimerTaskMemory()` if timers are on).

## Related
- [[Static Allocation]]
- [[RTOS - Index]]

## Check yourself
- What failure does static allocation remove at run time?
- Why must the stack buffer and `StaticTask_t` passed to `xTaskCreateStatic` be static or global, not local to a function?

## My notes


## Sources
- FreeRTOS.org, 'Static Vs Dynamic Memory Allocation' documentation page.
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

