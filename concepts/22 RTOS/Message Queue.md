---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Message Queue

## The idea
A thread-safe FIFO for passing data between tasks and from ISRs.

## Why it matters
The safe way to pass data between tasks and from ISRs to tasks: items are copied in and out, so sender and receiver never share a buffer, and the receiver can block until data arrives. It replaces the volatile flags and shared globals of a superloop with one well-defined handover.

## In our designs
- `xQueueCreate(length, sizeof(item))`, then `xQueueSend`/`xQueueReceive` with timeouts; from an ISR, `xQueueSendFromISR`.
- Items are copied by value; for big buffers, queue a pointer and be clear who owns the buffer afterwards.
- A queue send per UART byte is costly at high baud rates; a stream buffer or DMA plus a [[Task Notification]] scales better.

## Related
- [[Queue (data structure)]]
- [[Producer-Consumer]]
- [[RTOS - Index]]

## Check yourself
- Why does copying items by value make a queue safer than sharing a global buffer?
- What happens when a task sends to a full queue with a timeout of 0?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Queue Management' chapter.

