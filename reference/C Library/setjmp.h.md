---
tags: [reference, index, c-library]
status: stub
gen: 8481fa7fbc7d
---
# setjmp.h

The C library header `<setjmp.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[longjmp()]] | Jump back to where setjmp saved the environment |
| [[setjmp()]] | Save the calling environment for a later longjmp |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
