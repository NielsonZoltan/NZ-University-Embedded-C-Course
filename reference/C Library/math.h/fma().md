---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 1a999e6fd73e
---
# fma()

**x*y + z with a single rounding (fused multiply-add)**

```c
#include <math.h>
double fma(double, double, double);
```

Variants: `fmaf` , `fmal` (float `f` / long double `l`).

```c
float fmaf(float, float, float);
long double fmal(long double, long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
