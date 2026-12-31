---
tags: [concept, rtos, group-concepts]
status: seed
---
# Round-Robin Scheduling

## The idea
Tasks of equal priority taking turns, each for a time slice.

## Why it matters
Shares the CPU fairly among tasks of the same priority, so one busy task can't lock out its peers. It only applies among equal priorities: a higher-priority ready task always wins.

## In our designs
- FreeRTOS does this when `configUSE_TIME_SLICING` is 1 (the default), switching every tick.
- Two equal-priority tasks that both block often rarely use their full slice; round-robin matters mostly for tasks that compute without blocking.
- `taskYIELD()` hands the rest of the slice to the next equal-priority task.

## Related
- [[Scheduler]]
- [[Time Slicing]]
- [[RTOS - Index]]

## Check yourself
- Does round-robin ever let a priority-2 task run while a priority-3 task is ready?
- What does `taskYIELD()` do when no other task of the same priority is ready?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

