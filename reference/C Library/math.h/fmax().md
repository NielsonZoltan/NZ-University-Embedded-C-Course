---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: aa8ba400cd16
---
# fmax()

**Larger of two values (ignores a NaN)**

```c
#include <math.h>
double fmax(double, double);
```

Variants: `fmaxf` , `fmaxl` (float `f` / long double `l`).

```c
float fmaxf(float, float);
long double fmaxl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
