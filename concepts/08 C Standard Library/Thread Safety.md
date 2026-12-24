---
tags: [concept, c-library, group-library]
status: seed
---
# Thread Safety

## The idea
Being safe to call from several threads at once.

## Why it matters
A function is thread-safe if two threads (or a thread and an ISR) can call it at the same time without corrupting shared data. It usually needs either no shared state or a lock, and a lock can't be taken in an ISR.

## In our designs
- Under an RTOS, newlib needs lock hooks (`__malloc_lock`, `__retarget_lock_*`) or each task's `malloc`/`printf` can collide; FreeRTOS's `configUSE_NEWLIB_REENTRANT` handles the per-task part.
- Bare-metal code still has two 'threads': the main loop and the ISRs. Share data through `volatile` flags, ring buffers or atomics (see [[stdatomic.h]]).

## Related
- [[Reentrancy]]
- [[Mutex]]
- [[C Standard Library - Index]]

## Check yourself
- Is a function that uses a mutex safe to call from an ISR? Why not?
- Name two ways to share a counter between an ISR and `main` safely.

## My notes


## Sources
- Library functions must not race on hidden shared objects (C11 data-race rules): ISO/IEC 9899:2011 (C11) 7.1.4 paragraph 5.
- newlib retargetable locking: newlib `libc/include/sys/lock.h` (general practice).
