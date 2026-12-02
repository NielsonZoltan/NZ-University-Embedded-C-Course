---
tags: [concept, c-advanced, group-preprocessor]
status: seed
---
# Conditional Compilation

## The idea
#if, #ifdef, #elif, #else, #endif: including or leaving out code at build time.

```c
#define LOG_LEVEL 2

#if LOG_LEVEL >= 2
  #define LOG_DEBUG(...)  printf(__VA_ARGS__)
#else
  #define LOG_DEBUG(...)  do { } while (0)
#endif

#ifdef USE_FULL_ASSERT
  assert_param(expr);
#endif

#if defined(STM32L412xx)
  #include "stm32l412xx.h"
#elif defined(STM32N657xx)
  #include "stm32n657xx.h"
#else
  #error "Unknown MCU"
#endif
```

The code that's left out isn't compiled at all, so it costs no flash and no time. Symbols often
come from the build, e.g. `gcc -DSTM32L412xx -DDEBUG`.

## Why it matters
- One code base for several boards, MCUs or build types (debug vs release).
- `#error` stops the build with a clear message instead of a confusing failure later.
- Downside: code inside a branch that isn't built can rot without anyone noticing. Prefer a
  regular `if (FEATURE_ENABLED)` with a constant where you can, so both branches still get
  compiled and type-checked (the optimiser removes the dead one).
- `#ifdef X` is true even if X is defined as 0; `#if X` isn't. Know which you mean.

## In our designs
- CubeIDE passes `-DSTM32L412xx -DUSE_HAL_DRIVER` (see project properties → Preprocessor); that
  is how `stm32l4xx.h` picks the right device header.
- `USE_FULL_ASSERT` switches HAL's parameter checks on or off.
- `DEBUG` is defined in the Debug build configuration and not in Release.

## Related
- [[Compile-Time Switch]]
- [[C Preprocessor UB and Style - Index]]

## Check yourself
- `#define FEATURE 0` then `#ifdef FEATURE`: is the code built? With `#if FEATURE`?
- Where does `STM32L412xx` get defined in a CubeIDE project?
- What's a downside of large `#ifdef` blocks, and what's the alternative?

## My notes


## Sources
- Conditional inclusion and `#error`: ISO/IEC 9899:2011 (C11) 6.10.1, 6.10.5.
- Device selection macros: ST `stm32l4xx.h`.
- `-D` option: GCC manual (preprocessor options).
