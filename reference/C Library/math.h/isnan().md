---
tags: [reference, c-library, newlib-extension, header-math]
status: stub
gen: cb598f7d12b6
---
# isnan()

Declared in `<math.h>`.

```c
#include <math.h>
int isnan(double);
```

Variants: `isnanf` , `isnanl` (float `f` / long double `l`).

```c
int isnanf(float);
int isnanl(long double);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
