---
tags: [reference, c-library, c-standard, header-math]
status: stub
gen: 8d31bbe75275
---
# llrint()

**Round to a long long using the current rounding mode**

```c
#include <math.h>
long long int llrint(double);
```

Variants: `llrintf` , `llrintl` (float `f` / long double `l`).

```c
long long int llrintf(float);
long long int llrintl(long double);
```

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
