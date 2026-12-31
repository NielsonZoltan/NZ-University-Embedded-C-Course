---
tags: [concept, rtos, group-synchronisation]
status: seed
---
# Priority Inheritance

## The idea
A task holding a mutex temporarily gets the priority of the highest task waiting for it, preventing priority inversion.

## Why it matters
Without it, a low-priority task holding a mutex can be preempted by a medium-priority task while a high-priority task waits for the mutex, so the high task waits for the medium one for an unbounded time (priority inversion; the 1997 Mars Pathfinder resets were this). Raising the holder to the waiter's priority bounds the wait to the time the mutex is held.

## In our designs
- FreeRTOS mutexes do this automatically; binary semaphores do not, so use a [[Mutex]] for resources.
- It bounds the inversion but doesn't remove it: keep the held section short.

## Related
- [[Priority Inversion]]
- [[Mutex]]
- [[RTOS - Index]]

## Check yourself
- Describe the three-task sequence that causes unbounded priority inversion.
- Why does priority inheritance need a mutex rather than a semaphore?

## My notes


## Sources
- Barry, *Mastering the FreeRTOS Real Time Kernel* (FreeRTOS.org), 'Resource Management' chapter.

