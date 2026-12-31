---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# RTOS Software Timer

## The idea
A timer managed by the RTOS that calls a function after a delay or periodically.

## Why it matters
Runs a function after a delay or periodically without spending a task on it: blink timeouts, retry timers, debounce. All timers share one timer service task, so they cost little RAM, but their resolution is one tick and a slow callback delays every other timer.

## In our designs
- `xTimerCreate(name, period, autoReload, id, callback)` then `xTimerStart`; needs `configUSE_TIMERS` 1.
- Callbacks run in the timer service task (`configTIMER_TASK_PRIORITY`) and must never block.
- For microsecond timing use a hardware timer instead.

## Related
- [[Software Timer]]
- [[RTOS - Index]]

## Check yourself
- Why must a software timer callback never call `vTaskDelay`?
- When would you use a hardware timer instead of an RTOS software timer?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Software Timer Management' chapter.

