---
tags: [reference, c-library, c-standard, header-fenv]
status: stub
gen: 0e15fd9e6f3f
---
# feupdateenv()

**Restore the floating-point environment and re-raise saved exceptions**

```c
#include <fenv.h>
int feupdateenv(const fenv_t *envp);
```

## Related
- [[fenv.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
