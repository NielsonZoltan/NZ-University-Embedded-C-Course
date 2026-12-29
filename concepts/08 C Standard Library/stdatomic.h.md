---
tags: [concept, c-library, group-headers]
status: seed
---
# stdatomic.h

## The idea
C11 atomic types (_Atomic, atomic_int) and operations like atomic_fetch_add.

## Why it matters
C11 atomics give read-modify-write operations (`atomic_fetch_add`) and ordering guarantees that `volatile` doesn't. A counter shared between an ISR and `main` updated with `x++` can lose counts; `atomic_fetch_add(&x, 1)` can't.

## In our designs
- On the Cortex-M4 (L412), 8/16/32-bit atomics are lock-free, built on `LDREX`/`STREX`. On a Cortex-M0/M0+ (no exclusive access) GCC falls back to library calls or interrupt masking.
- Check with `atomic_is_lock_free()` or `ATOMIC_INT_LOCK_FREE == 2` before relying on it in an ISR.

## Related
- [[C11 Atomics]]
- [[Atomic Operation]]
- [[C Standard Library - Index]]

## Check yourself
- Why doesn't `volatile` make `count++` safe between an ISR and `main`?
- What instructions implement a lock-free atomic add on Cortex-M4?

## My notes


## Sources
- `<stdatomic.h>`: ISO/IEC 9899:2011 (C11) 7.17; lock-free macros: 7.17.1 paragraph 3.
- `LDREX`/`STREX`: Armv7-M Architecture Reference Manual DDI0403E, A3.4 (Synchronization and semaphores).
