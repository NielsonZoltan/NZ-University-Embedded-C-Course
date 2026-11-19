---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 0a00984f7439
---
# modf()

**Split a number into integer and fractional parts**

```c
#include <math.h>
double modf(double, double *);
```

Variants: `modff` , `modfl` (float `f` / long double `l`).

```c
float modff(float, float *);
long double modfl(long double, long double *);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
