---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: ce02cdeeab08
---
# nearbyint()

**Round to an integer using the current rounding mode, no inexact exception**

```c
#include <math.h>
double nearbyint(double);
```

Variants: `nearbyintf` , `nearbyintl` (float `f` / long double `l`).

```c
float nearbyintf(float);
long double nearbyintl(long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
