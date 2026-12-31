---
tags: [concept, rtos, group-concepts]
status: seed
---
# Task States

## The idea
Running, Ready, Blocked or Suspended.

## Why it matters
Knowing the states explains why a task isn't running: Ready means it is waiting for the CPU, Blocked means it is waiting for an event or timeout, Suspended means it waits until explicitly resumed. Only one task per core is Running.

## In our designs
- `eTaskGetState(handle)` returns the state; the debugger's RTOS view shows the same.
- A task blocked with `portMAX_DELAY` is held on the suspended list but still wakes on its event.
- Prefer blocking on events to `vTaskSuspend()`/`vTaskResume()`, which are easy to race.

## Related
- [[Task]]
- [[Scheduler]]
- [[RTOS - Index]]

## Check yourself
- What is the difference between Blocked and Suspended?
- A task is Ready but never runs. What is the likely cause?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

