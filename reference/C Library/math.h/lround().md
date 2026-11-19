---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 412393813d65
---
# lround()

**Round to the nearest long, halves away from zero**

```c
#include <math.h>
long int lround(double);
```

Variants: `lroundf` , `lroundl` (float `f` / long double `l`).

```c
long int lroundf(float);
long lroundl(long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
