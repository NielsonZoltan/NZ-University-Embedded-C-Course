---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: f9cd96b86c53
---
# nextafter()

**Next representable value after x toward y**

```c
#include <math.h>
double nextafter(double, double);
```

Variants: `nextafterf` , `nextafterl` (float `f` / long double `l`).

```c
float nextafterf(float, float);
long double nextafterl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
