---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Task Notification

## The idea
FreeRTOS's lightweight direct signal to one task, faster than a semaphore.

## Why it matters
Every FreeRTOS task has a built-in 32-bit notification value, so one task or ISR can signal it directly without a separate semaphore or queue object. FreeRTOS reports it is up to 45% faster than a binary semaphore and uses less RAM. The limit: it targets one known task, and that task is the only receiver.

## In our designs
- As a binary or counting semaphore: `vTaskNotifyGiveFromISR(task, &woken)` in the ISR and `ulTaskNotifyTake(pdTRUE, timeout)` in the task.
- `xTaskNotify(task, bits, eSetBits)` gives a light event group for one task.
- Since FreeRTOS 10.4 each task can have an array of notifications (`configTASK_NOTIFICATION_ARRAY_ENTRIES`).

## Related
- [[FreeRTOS]]
- [[RTOS - Index]]

## Check yourself
- When can't you replace a semaphore with a task notification?
- What does the first argument of `ulTaskNotifyTake` choose between?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Task Notifications' chapter.

