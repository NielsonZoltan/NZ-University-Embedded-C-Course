---
tags: [concept, rtos, group-concepts]
status: seed
---
# Task Priority

## The idea
A number setting which ready task runs first.

## Why it matters
Priority is how you tell the scheduler what is urgent. Choose it by deadline, not importance: the task with the shortest deadline gets the highest priority ([[Rate-Monotonic Scheduling]]). Too many priority levels make the system hard to reason about.

## In our designs
- FreeRTOS: 0 (idle) up to `configMAX_PRIORITIES - 1`, higher number = higher priority. That is the opposite of NVIC, where a lower number is more urgent.
- CMSIS-RTOS2 uses names such as `osPriorityNormal`, mapped onto FreeRTOS numbers.

## Related
- [[Scheduler]]
- [[Rate-Monotonic Scheduling]]
- [[RTOS - Index]]

## Check yourself
- In FreeRTOS, does priority 5 or priority 2 run first? And in the NVIC?
- Why choose priority by deadline rather than by how important a task feels?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

