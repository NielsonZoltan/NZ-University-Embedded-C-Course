---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# ISR-Safe API

## The idea
RTOS functions that may be called from an interrupt (FreeRTOS FromISR versions).

## Why it matters
Normal RTOS calls may block or switch tasks, which an interrupt handler must never do. The `FromISR` versions never block and instead report whether a higher-priority task was woken, so the ISR can request a context switch on exit and the woken task runs straight away instead of at the next tick.

## In our designs
- Pattern: `BaseType_t woken = pdFALSE; xQueueSendFromISR(q, &b, &woken); portYIELD_FROM_ISR(woken);`.
- Only interrupts at or below the syscall priority may call these ([[Max Syscall Interrupt Priority]]); with `configASSERT` on, the port checks this and asserts.
- HAL callbacks such as `HAL_UART_RxCpltCallback` run in interrupt context, so they need the `FromISR` calls too.

## Related
- [[Interrupt Service Routine]]
- [[RTOS - Index]]

## Check yourself
- What goes wrong if you call `xQueueSend` instead of `xQueueSendFromISR` in an ISR?
- What does `portYIELD_FROM_ISR(woken)` change about when the woken task runs?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Interrupt Management' chapter.
- FreeRTOS.org, 'Running the RTOS on a ARM Cortex-M Core' documentation page (interrupt priorities).

