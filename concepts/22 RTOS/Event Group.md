---
tags: [concept, rtos, group-synchronisation]
status: seed
aliases: ["event flags"]
---
# Event Group

## The idea
A set of bits tasks can wait on, any or all.

## Why it matters
One task can wait for several conditions at once, e.g. 'Wi-Fi up AND config loaded' or 'any of three sensors ready', which would take several semaphores otherwise. Several tasks can also wait on the same bit, so one set wakes them all, which a semaphore can't do.

## In our designs
- `xEventGroupWaitBits(group, bits, clearOnExit, waitForAll, timeout)`; `waitForAll = pdTRUE` means AND, `pdFALSE` means OR.
- With a 32-bit tick type there are 24 usable bits (the top 8 are kernel flags).
- `xEventGroupSetBitsFromISR` does not set the bits at once: it defers to the timer service task, so it needs `configUSE_TIMERS` 1 and adds latency.

## Related
- [[Semaphore]]
- [[RTOS - Index]]

## Check yourself
- How would you make a task wait until both an ADC-done bit and a UART-done bit are set?
- Why is setting event bits from an ISR slower than giving a semaphore from an ISR in FreeRTOS?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Event Groups' chapter.

