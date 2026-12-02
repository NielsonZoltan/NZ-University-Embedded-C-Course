---
tags: [reference, c-library, newlib-extension, header-math]
status: stub
gen: 2c060444c3f2
---
# finite()

Declared in `<math.h>`.

```c
#include <math.h>
int finite(double);
```

Variants: `finitef` , `finitel` (float `f` / long double `l`).

```c
int finitef(float);
int finitel(long double);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[math.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
