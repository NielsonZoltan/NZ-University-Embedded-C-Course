---
tags: [concept, rtos, group-concepts]
status: seed
aliases: ["thread"]
---
# Task

## The idea
An independent function with its own stack and priority, scheduled by the RTOS.

## Why it matters
Each task is written as if it had the CPU to itself: a loop that waits for its event, then handles it. The RTOS interleaves tasks by priority, so separate jobs don't have to be woven into one superloop.

## In our designs
- Shape: `void vTask(void *arg) { for (;;) { wait(); work(); } }`. It must never return; call `vTaskDelete(NULL)` if it ends.
- `xTaskCreate(fn, "name", depthWords, arg, prio, &handle)` returns `pdPASS` on success; check it.
- Each task costs a stack plus a control block, so on a 40 KB part keep the count small.

## Related
- [[Task States]]
- [[Task Stack]]
- [[RTOS - Index]]

## Check yourself
- What happens if a FreeRTOS task function returns?
- Why does a task need its own stack?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

