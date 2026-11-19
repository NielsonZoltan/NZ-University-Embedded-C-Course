---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: a7d038e45d0b
---
# nan()

**Make a quiet NaN**

```c
#include <math.h>
double nan(const char *);
```

Variants: `nanf` , `nanl` (float `f` / long double `l`).

```c
float nanf(const char *);
long double nanl(const char *);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
