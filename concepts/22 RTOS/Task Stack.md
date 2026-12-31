---
tags: [concept, rtos, group-concepts]
status: seed
---
# Task Stack

## The idea
Each task's own stack. Size it with margin and check for overflow.

## Why it matters
Every task needs its own stack for local variables, call depth and saved context, and each one is fixed when the task is created, so total stack RAM is usually most of an RTOS project's RAM. Too small corrupts memory; too big wastes scarce SRAM.

## In our designs
- `xTaskCreate` takes the depth in words (4 bytes each on Cortex-M); CMSIS-RTOS2 takes bytes.
- Size from measurement: run the worst case, read `uxTaskGetStackHighWaterMark()`, then add margin.
- `printf` with floating point and deep call chains are the usual stack hogs; on the M4F, a task using the FPU saves extra registers on each exception.

## Related
- [[Stack Overflow]]
- [[Stack Usage Analysis]]
- [[RTOS - Index]]

## Check yourself
- A task created with depth 128: how many bytes of stack is that on Cortex-M?
- How do you find out how much stack a task actually used?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- FreeRTOS.org, 'Stack Usage and Stack Overflow Checking' documentation page.

