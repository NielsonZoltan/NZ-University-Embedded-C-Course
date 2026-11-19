---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 85809d375c8f
---
# atan2()

**Arc tangent of y/x, using the signs to pick the quadrant (-pi..pi)**

```c
#include <math.h>
double atan2(double, double);
```

Variants: `atan2f` , `atan2l` (float `f` / long double `l`).

```c
float atan2f(float, float);
long double atan2l(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
