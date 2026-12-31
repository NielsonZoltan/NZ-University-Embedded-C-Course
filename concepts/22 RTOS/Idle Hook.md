---
tags: [concept, rtos, group-freertos]
status: seed
---
# Idle Hook

## The idea
A FreeRTOS callback run from the idle task.

## Why it matters
A place to run background work only when no task is ready, without spending a task stack on it: putting the core to sleep with `__WFI()`, counting idle loops for a CPU-load figure, or feeding a check that proves the system isn't saturated.

## In our designs
- Enable with `configUSE_IDLE_HOOK` 1 and define `void vApplicationIdleHook(void)`.
- It must never block or call anything that might, and it must return if tasks are ever deleted, because the idle task also frees their memory.

## Related
- [[Idle Task]]
- [[RTOS - Index]]

## Check yourself
- Why must the idle hook never call `vTaskDelay`?
- How could you measure CPU load with an idle hook and a periodic timer?

## My notes


## Sources
- FreeRTOS.org, 'Hook Functions' documentation page.
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Management' chapter.

