---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 03b1e2dff5c9
---
# fdim()

**Positive difference: max(x - y, 0)**

```c
#include <math.h>
double fdim(double, double);
```

Variants: `fdimf` , `fdiml` (float `f` / long double `l`).

```c
float fdimf(float, float);
long double fdiml(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
