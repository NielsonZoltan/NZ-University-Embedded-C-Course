---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 11394d1932cc
---
# hypot()

**sqrt(x*x + y*y) without overflow in between**

```c
#include <math.h>
double hypot(double, double);
```

Variants: `hypotf` , `hypotl` (float `f` / long double `l`).

```c
float hypotf(float, float);
long double hypotl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
