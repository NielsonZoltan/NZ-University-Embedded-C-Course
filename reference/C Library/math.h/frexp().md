---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 8814efed772a
---
# frexp()

**Split a number into a fraction and a power of 2**

```c
#include <math.h>
double frexp(double, int *);
```

Variants: `frexpf` , `frexpl` (float `f` / long double `l`).

```c
float frexpf(float, int *);
long double frexpl(long double, int *);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
