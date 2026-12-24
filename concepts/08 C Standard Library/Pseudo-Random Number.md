---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# Pseudo-Random Number

## The idea
rand() gives repeatable pseudo-random numbers; use the hardware RNG for anything security-related.

## Why it matters
`rand()` returns the same sequence every boot unless seeded with `srand()`, and its output is predictable: fine for test patterns and jitter, wrong for keys, nonces or anything an attacker must not guess. `RAND_MAX` may be as small as 32767.

## In our designs
- The STM32L412 has a hardware true random number generator (RNG peripheral); use it, or seed a cryptographic generator from it, for anything security-related.
- For repeatable test data, a fixed `srand(1234)` is a feature: the same failure reproduces every run.

## Related
- [[Random Number Generator]]
- [[C Standard Library - Index]]

## Check yourself
- Why do two boards print the same 'random' numbers after power-up?
- What is the smallest value `RAND_MAX` is allowed to have?

## My notes


## Sources
- `rand`/`srand` and `RAND_MAX` >= 32767: ISO/IEC 9899:2011 (C11) 7.22.2.1-7.22.2.2.
- STM32L4 RNG peripheral: ST RM0394, RNG chapter.
