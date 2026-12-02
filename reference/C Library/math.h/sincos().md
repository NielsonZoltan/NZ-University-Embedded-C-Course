---
tags: [reference, c-library, newlib-extension, header-math]
status: stub
gen: 61fe55e35643
---
# sincos()

Declared in `<math.h>`.

```c
#include <math.h>
void sincos(double, double *, double *);
```

Variants: `sincosf` , `sincosl` (float `f` / long double `l`).

```c
void sincosf(float, float *, float *);
void sincosl(long double, long double *, long double *);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
