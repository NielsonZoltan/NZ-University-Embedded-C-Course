---
tags: [concept, rtos, group-concepts]
status: seed
---
# Time Slicing

## The idea
Switching between equal-priority tasks on each tick.

## Why it matters
Time slicing is how equal-priority tasks share the CPU: on each tick the scheduler moves to the next ready task at the same priority. It gives fairness among peers but adds context switches, and it never lets a lower priority run ahead of a higher one.

## In our designs
- Controlled by `configUSE_TIME_SLICING` (default 1); the slice is one tick.
- Set it to 0 if equal-priority tasks should run until they block.

## Related
- [[Round-Robin Scheduling]]
- [[RTOS - Index]]

## Check yourself
- With time slicing off, when does an equal-priority task get the CPU?
- How long is a time slice with `configTICK_RATE_HZ` 1000?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

