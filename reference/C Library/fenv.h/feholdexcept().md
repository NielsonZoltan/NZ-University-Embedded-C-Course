---
tags: [reference, c-library, c-standard, header-fenv]
status: stub
gen: 3540e0bc5208
---
# feholdexcept()

**Save the floating-point environment and clear the flags**

```c
#include <fenv.h>
int feholdexcept(fenv_t *envp);
```

## Related
- [[fenv.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
