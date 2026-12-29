---
tags: [concept, c-library, group-library]
status: seed
---
# Reentrancy

## The idea
Code is reentrant if it can safely be interrupted and called again before finishing. strtok and some printf builds are not.

## Why it matters
If an interrupt calls a function that the main loop was in the middle of, and that function keeps state in static or global variables, the second call corrupts the first. `strtok`, `rand` and newlib's `printf`/`malloc` (shared state and locks) are not safe to call from an ISR.

## In our designs
- Keep ISRs short: set a flag or push into a ring buffer, and do the `printf` in the main loop.
- Prefer `strtok_r`-style functions that keep state in a caller-owned variable.

## Related
- [[Interrupt Service Routine]]
- [[Thread Safety]]
- [[C Standard Library - Index]]

## Check yourself
- Why can calling `printf` from both `main` and a timer ISR garble output or hang?
- What makes `strtok` non-reentrant?

## My notes


## Sources
- Library functions are not guaranteed reentrant and may use static storage: ISO/IEC 9899:2011 (C11) 7.1.4 paragraph 4.
- newlib reentrancy (`struct _reent`, `__malloc_lock`): newlib documentation, *Reentrancy* chapter (general practice).
