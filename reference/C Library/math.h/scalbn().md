---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 218ff63f8897
---
# scalbn()

**Multiply by a power of the radix: x * 2^n**

```c
#include <math.h>
double scalbn(double, int);
```

Variants: `scalbnf` , `scalbnl` (float `f` / long double `l`).

```c
float scalbnf(float, int);
long double scalbnl(long double, int);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
