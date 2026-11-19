---
tags: [reference, c-library, c-standard, header-fenv]
status: stub
gen: 2e7955c5d35a
---
# fesetexceptflag()

**Restore floating-point exception flags**

```c
#include <fenv.h>
int fesetexceptflag(const fexcept_t *flagp, int excepts);
```

## Related
- [[fenv.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
