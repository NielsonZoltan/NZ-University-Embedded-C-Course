---
tags: [concept, rtos, group-concepts]
status: seed
---
# Idle Task

## The idea
The lowest-priority task, run when nothing else is ready; a good place to sleep.

## Why it matters
The scheduler creates it at priority 0 so there is always something to run. Its run time is the CPU headroom, it frees the memory of deleted tasks, and it is the natural point to enter sleep. A task that never blocks at a priority above 0 starves it completely.

## In our designs
- Created by `vTaskStartScheduler()` at `tskIDLE_PRIORITY` (0).
- Low power: use the [[Idle Hook]] with `__WFI()`, or [[Tickless Idle]] to sleep through several ticks.
- `configIDLE_SHOULD_YIELD` controls whether it gives way to other priority-0 tasks.

## Related
- [[Low-Power Modes]]
- [[RTOS - Index]]

## Check yourself
- What happens to deleted tasks' memory if the idle task never runs?
- Why does a task with `for(;;) { poll(); }` and no blocking call break the idle task?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- FreeRTOS.org, 'Hook Functions' documentation page.

