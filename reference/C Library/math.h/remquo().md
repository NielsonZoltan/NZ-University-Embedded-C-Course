---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: fa89fb94f589
---
# remquo()

**IEEE remainder plus low bits of the quotient**

```c
#include <math.h>
double remquo(double, double, int *);
```

Variants: `remquof` , `remquol` (float `f` / long double `l`).

```c
float remquof(float, float, int *);
long double remquol(long double, long double, int *);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
