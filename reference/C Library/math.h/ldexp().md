---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 35c01a7be698
---
# ldexp()

**Multiply by a power of 2: x * 2^n**

```c
#include <math.h>
double ldexp(double, int);
```

Variants: `ldexpf` , `ldexpl` (float `f` / long double `l`).

```c
float ldexpf(float, int);
long double ldexpl(long double, int);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
