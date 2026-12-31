---
tags: [concept, rtos, group-concepts]
status: seed
---
# Blocking Call

## The idea
A call that puts the task to sleep until something happens (data arrives, a timeout passes).

## Why it matters
Blocking is what lets an RTOS save CPU time: a task waiting on a queue, semaphore or delay uses no cycles until its event comes, so lower-priority tasks and the idle task can run. A busy-wait loop (or `HAL_Delay`, which spins on the tick count) holds the CPU and starves everything below it.

## In our designs
- Always give a timeout you can handle, e.g. `xQueueReceive(q, &msg, pdMS_TO_TICKS(100))`, and check the return value; `portMAX_DELAY` waits forever (needs `INCLUDE_vTaskSuspend` 1).
- In a task, use `vTaskDelay()` rather than `HAL_Delay()` so the wait blocks instead of spinning.
- Never block in an ISR: use the `FromISR` calls, which never wait ([[ISR-Safe API]]).

## Related
- [[Task States]]
- [[RTOS - Index]]

## Check yourself
- What does a lower-priority task get while a higher-priority task is in `HAL_Delay(10)` versus `vTaskDelay(pdMS_TO_TICKS(10))`?
- Why should a blocking call almost always have a finite timeout?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Queue Management' chapter.

