---
tags: [reference, c-library, newlib-extension, header-math]
status: stub
gen: d2428591e1c5
---
# isinf()

Declared in `<math.h>`.

```c
#include <math.h>
int isinf(double);
```

Variants: `isinff` , `isinfl` (float `f` / long double `l`).

```c
int isinff(float);
int isinfl(long double);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
