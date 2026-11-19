---
tags: [reference, c-library, newlib-extension, header-math]
status: stub
gen: debc71d7856e
---
# drem()

Declared in `<math.h>`.

```c
#include <math.h>
double drem(double, double);
```

Variants: `dremf` , `dreml` (float `f` / long double `l`).

```c
float dremf(float, float);
float dreml(long double, long double);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
