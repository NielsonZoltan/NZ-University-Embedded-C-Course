---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 8b99e42758b4
---
# fmod()

**Floating-point remainder of x/y, same sign as x**

```c
#include <math.h>
double fmod(double, double);
```

Variants: `fmodf` , `fmodl` (float `f` / long double `l`).

```c
float fmodf(float, float);
long double fmodl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
