---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Mutex

## The idea
A lock for mutual exclusion that knows its owner and supports priority inheritance.

## Why it matters
Protects a shared resource (an I2C bus, a UART used by `printf`, a shared struct) so only one task uses it at a time. Unlike a binary semaphore, it has an owner, so the RTOS can apply [[Priority Inheritance]] and only the task that took it should give it back.

## In our designs
- `xSemaphoreCreateMutex()`; take with a timeout, give on every exit path.
- Not usable from ISRs: an interrupt can't own a mutex or be raised in priority.
- Keep the held section short and never block on something else while holding it.

## Related
- [[Mutual Exclusion]]
- [[Priority Inheritance]]
- [[RTOS - Index]]

## Check yourself
- Why can't an ISR give a mutex, when it can give a binary semaphore?
- Two tasks share the I2C bus. What goes wrong without a mutex?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Resource Management' chapter.

