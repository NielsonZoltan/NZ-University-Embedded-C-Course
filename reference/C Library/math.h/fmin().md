---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 4c48fc5a1a9e
---
# fmin()

**Smaller of two values (ignores a NaN)**

```c
#include <math.h>
double fmin(double, double);
```

Variants: `fminf` , `fminl` (float `f` / long double `l`).

```c
float fminf(float, float);
long double fminl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
