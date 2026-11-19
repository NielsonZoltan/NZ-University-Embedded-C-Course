---
tags: [reference, c-library, newlib-extension, header-time]
status: stub
gen: 7fce90cd545a
---
# clock_getres()

Declared in `<time.h>`.

```c
#include <time.h>
int clock_getres(clockid_t clock_id, struct timespec *res);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
