---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Binary Semaphore

## The idea
A semaphore that is 0 or 1, used to signal an event, e.g. from an ISR to a task.

## Why it matters
The classic way to wake a task from an interrupt: the ISR does a give, the waiting task returns from its take and does the slow work at task level. The ISR stays short and the task sleeps instead of polling a flag. If the ISR fires twice before the task runs, the second event is lost, because the count can't go above 1.

## In our designs
- `xSemaphoreCreateBinary()` creates it empty, so the first `xSemaphoreTake(sem, portMAX_DELAY)` blocks until the ISR calls `xSemaphoreGiveFromISR(sem, &woken)` then `portYIELD_FROM_ISR(woken)`.
- For one ISR waking one known task, a [[Task Notification]] does the same job with less RAM and time; use a binary semaphore when the waiting task isn't fixed.

## Related
- [[Semaphore]]
- [[RTOS - Index]]

## Check yourself
- Why can a binary semaphore lose events, and what would you use if every event must be counted?
- What state is a binary semaphore in right after `xSemaphoreCreateBinary()` returns?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Interrupt Management' chapter.
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Resource Management' chapter.

