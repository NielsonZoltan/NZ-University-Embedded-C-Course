---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# Math Library

## The idea
math.h functions: sqrt, sin, atan2, fabs. Link with -lm. Use the f versions (sinf) on a single-precision FPU.

## Why it matters
`sqrt`, `sin`, `atan2` and friends take and return `double`. On a Cortex-M4F the FPU does single precision only, so `double` maths runs in software and is many times slower. The `f` versions (`sqrtf`, `sinf`, `atan2f`) and `f`-suffixed constants (`3.0f`) keep everything in hardware.

## In our designs
- The L412 (Cortex-M4 with FPU) is single precision; build with `-mfloat-abi=hard -mfpu=fpv4-sp-d16` (CubeIDE's default) and add `-Wdouble-promotion` to catch silent promotion.
- Link with `-lm` when building outside CubeIDE.

## Related
- [[Floating-Point Unit]]
- [[libm]]
- [[C Standard Library - Index]]

## Check yourself
- Why is `y = sin(x) * 2.0;` slow on the L412 even with `float x, y`?
- What does `-Wdouble-promotion` warn about?

## My notes


## Sources
- `<math.h>`: ISO/IEC 9899:2011 (C11) 7.12; `float` variants: 7.12 paragraph 1 and each function's synopsis.
- Cortex-M4 FPU is single precision (FPv4-SP): Arm *Cortex-M4 Technical Reference Manual*, Floating Point Unit chapter.
