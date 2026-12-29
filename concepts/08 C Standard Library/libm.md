---
tags: [concept, c-library, group-memory-and-strings]
status: seed
---
# libm

## The idea
The math library; linked with -lm.

## Why it matters
`libm` is the archive that holds the `<math.h>` functions. With GCC outside an IDE, forgetting `-lm` gives 'undefined reference to `sqrt`' at link time, and it must come after the object files that use it.

## In our designs
- CubeIDE links `-lm` by default for STM32 projects. In a hand-written Makefile, put `-lm` at the end of the link line.
- GCC replaces some calls with built-ins (`fabsf` becomes one FPU instruction), so a missing `-lm` can stay hidden until you use a function it can't inline.

## Related
- [[Math Library]]
- [[C Standard Library - Index]]

## Check yourself
- Why can `gcc -lm main.o` fail while `gcc main.o -lm` links?
- Name a math function GCC often inlines on the Cortex-M4F.

## My notes


## Sources
- Library order on the link line: GNU `ld` manual, `-l` option (archives are searched once, in order).
- `<math.h>`: ISO/IEC 9899:2011 (C11) 7.12.
