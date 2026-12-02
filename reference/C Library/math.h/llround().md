---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: d440c6657ec0
---
# llround()

**Round to the nearest long long, halves away from zero**

```c
#include <math.h>
long long int llround(double);
```

Variants: `llroundf` , `llroundl` (float `f` / long double `l`).

```c
long long int llroundf(float);
long long int llroundl(long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
