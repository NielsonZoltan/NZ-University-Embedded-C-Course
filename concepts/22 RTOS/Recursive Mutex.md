---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Recursive Mutex

## The idea
A mutex the same task can take several times.

## Why it matters
Lets a function that already holds a lock call another function that takes the same lock without deadlocking itself. The mutex is released only after the same number of gives as takes. Needing one often means the locking is spread across too many layers.

## In our designs
- `xSemaphoreCreateRecursiveMutex()` with `xSemaphoreTakeRecursive`/`xSemaphoreGiveRecursive`; needs `configUSE_RECURSIVE_MUTEXES` 1.
- Prefer taking the lock once at the public entry point and calling unlocked internal helpers.

## Related
- [[Mutex]]
- [[RTOS - Index]]

## Check yourself
- What happens when a task takes a normal FreeRTOS mutex twice without giving it?
- A task takes a recursive mutex three times. How many gives release it?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Resource Management' chapter.

