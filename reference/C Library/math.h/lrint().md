---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: e17bd0b937cc
---
# lrint()

**Round to a long using the current rounding mode**

```c
#include <math.h>
long int lrint(double);
```

Variants: `lrintf` , `lrintl` (float `f` / long double `l`).

```c
long int lrintf(float);
long int lrintl(long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
