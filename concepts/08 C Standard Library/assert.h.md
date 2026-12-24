---
tags: [concept, c-library, group-headers]
status: seed
---
# assert.h

## The idea
The assert macro, disabled when NDEBUG is defined.

## Why it matters
`assert(expr)` stops the program when an assumption is false, at the line that broke it, instead of letting bad state spread. Defining `NDEBUG` before including `<assert.h>` turns every `assert` into nothing, so never put work with side effects inside one: `assert(init() == 0)` skips `init()` in a release build.

## In our designs
- On the MCU the default failure path calls `__assert_func`, which tries to print and then calls `abort()`. Most firmware overrides it with a function that logs file and line, then halts with a breakpoint so the debugger stops right there.
- Use asserts for programmer errors (a NULL that can't happen, an index out of range), not for runtime conditions like a sensor that doesn't answer: those need real error handling.

## Related
- [[Assertion]]
- [[C Standard Library - Index]]

## Check yourself
- What happens to `assert(x++ < 10)` when `NDEBUG` is defined?
- Name one check that belongs in an `assert` and one that must be ordinary error handling.

## My notes


## Sources
- `<assert.h>` and the `NDEBUG` rule: ISO/IEC 9899:2011 (C11) 7.2 paragraph 1; `assert` macro: 7.2.1.1.
- newlib calls `__assert_func(file, line, func, expr)`: newlib `libc/stdlib/assert.c` (general practice, not checked against this toolchain version).
