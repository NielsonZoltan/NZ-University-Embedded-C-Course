---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: cc59903668c9
---
# log1p()

**log(1 + x), accurate for small x**

```c
#include <math.h>
double log1p(double);
```

Variants: `log1pf` , `log1pl` (float `f` / long double `l`).

```c
float log1pf(float);
long double log1pl(long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
