---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Semaphore

## The idea
A counter tasks wait on and signal; used for signalling events or counting resources.

## Why it matters
The basic RTOS synchronisation object: tasks take (wait) and give (signal). Use it for signalling events, often from ISRs, or counting resources. For protecting shared data use a [[Mutex]] instead, which adds an owner and priority inheritance.

## In our designs
- Binary (0/1) for an event, counting for several events or a resource pool.
- Often a [[Task Notification]] does the same job more cheaply when exactly one task waits.

## Related
- [[Binary Semaphore]]
- [[Counting Semaphore]]
- [[RTOS - Index]]

## Check yourself
- When do you use a semaphore and when a mutex?
- What does 'give' do if no task is waiting?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Resource Management' chapter.
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Interrupt Management' chapter.

