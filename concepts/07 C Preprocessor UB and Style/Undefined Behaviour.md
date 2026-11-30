---
tags: [concept, c-advanced, group-undefined-behaviour]
status: seed
---
# Undefined Behaviour

## The idea
Code the C standard gives no meaning to. The program may do anything, including seem to work.

The standard sorts "not fully specified" into three kinds:
- **Implementation-defined**: the compiler picks and documents it (size of `int`, right shift of
  a negative number).
- **Unspecified**: one of several outcomes, not documented (order arguments are evaluated in).
- **Undefined**: no requirements at all.

Common UB in embedded code:

```c
int32_t x = INT32_MAX; x++;          // signed overflow
uint8_t buf[8]; buf[8] = 0;          // out-of-bounds write
int *p = NULL; *p = 1;               // null dereference
uint32_t v = 1u << 32;               // shift >= width of the type
int *q = make_local_ptr(); *q;       // dangling pointer to a dead local
int i = 0; i = i++ + 1;              // unsequenced modification
float f = *(float *)&u32;            // strict-aliasing violation (use memcpy or a union)
```

## Why it matters
The optimiser is allowed to assume UB never happens, and it uses that. A signed loop counter
"can't" overflow, so a check for overflow may be deleted. A pointer that was dereferenced "can't"
be NULL, so a later NULL check may vanish. That's why UB bugs appear or disappear when you change
optimisation level, add a `printf`, or move to a new compiler version. "It works on my board"
proves nothing.

## In our designs
- Build with `-Wall -Wextra` and read the warnings (Module 2).
- On the PC, `-fsanitize=undefined,address` catches many of these at run time; use it on the
  Module 2 exercises.
- On the STM32, out-of-bounds writes usually don't crash at once: they corrupt the variable next
  door in `.bss`, or the [[Stack]]. A later [[HardFault]] is often the first sign.

## Related
- [[Signed Overflow]]
- [[Out-of-Bounds Access]]
- [[C Preprocessor UB and Style - Index]]

## Check yourself
- Name three ways to cause UB and say what each might do on the STM32.
- Why can turning on `-O2` make a UB bug appear?
- Is unsigned overflow UB? Is shifting a `uint32_t` by 32?

## My notes


## Sources
- Definitions of undefined, unspecified and implementation-defined behaviour: ISO/IEC 9899:2011 (C11) 3.4.1, 3.4.3, 3.4.4; full list of UB in Annex J.2.
- Signed overflow: C11 6.5 paragraph 5; unsigned arithmetic wraps: 6.2.5 paragraph 9; shift range: 6.5.7 paragraph 3.
- Sanitizers: GCC manual, `-fsanitize=` (instrumentation options).
