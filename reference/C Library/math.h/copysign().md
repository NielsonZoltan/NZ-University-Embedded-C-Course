---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 62ac048c8c90
---
# copysign()

**x's magnitude with y's sign**

```c
#include <math.h>
double copysign(double, double);
```

Variants: `copysignf` , `copysignl` (float `f` / long double `l`).

```c
float copysignf(float, float);
long double copysignl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
