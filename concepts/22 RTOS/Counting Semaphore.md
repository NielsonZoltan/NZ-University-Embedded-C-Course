---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Counting Semaphore

## The idea
A semaphore counting available resources or pending events.

## Why it matters
Two uses: counting events so none are lost (an ISR gives once per event, the task takes once per event), or guarding a pool of N identical resources (start at N, take one before use, give it back after). Unlike a binary semaphore, a burst of interrupts is remembered up to the maximum count.

## In our designs
- `xSemaphoreCreateCounting(maxCount, initialCount)`; needs `configUSE_COUNTING_SEMAPHORES` 1.
- For event counting from one ISR to one task, `ulTaskNotifyTake(pdFALSE, ...)` on a [[Task Notification]] gives the same counting behaviour more cheaply.

## Related
- [[Semaphore]]
- [[RTOS - Index]]

## Check yourself
- What initial count do you use for event counting, and what for guarding 4 DMA buffers?
- What happens when an ISR gives a counting semaphore that is already at its maximum?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Resource Management' chapter.
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Interrupt Management' chapter.

