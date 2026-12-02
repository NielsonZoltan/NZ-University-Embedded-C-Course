---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: bb6a9827c634
---
# remainder()

**IEEE remainder of x/y (rounded quotient)**

```c
#include <math.h>
double remainder(double, double);
```

Variants: `remainderf` , `remainderl` (float `f` / long double `l`).

```c
float remainderf(float, float);
long double remainderl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
