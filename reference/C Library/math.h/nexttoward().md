---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 7774d0fb29e2
---
# nexttoward()

**Next representable value after x toward a long double y**

```c
#include <math.h>
double nexttoward(double, long double);
```

Variants: `nexttowardf` , `nexttowardl` (float `f` / long double `l`).

```c
float nexttowardf(float, long double);
long double nexttowardl(long double, long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
