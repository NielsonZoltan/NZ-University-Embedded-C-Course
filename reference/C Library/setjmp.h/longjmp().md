---
tags: [reference, c-library, c-standard, header-setjmp]
status: stub
gen: a459fb1485a5
---
# longjmp()

**Jump back to where setjmp saved the environment**

```c
#include <setjmp.h>
void longjmp(jmp_buf , int);
```

## Related
- [[setjmp.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
