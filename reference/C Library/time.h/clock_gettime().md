---
tags: [reference, c-library, newlib-extension, header-time]
status: stub
gen: 3321dde8d9e4
---
# clock_gettime()

Declared in `<time.h>`.

```c
#include <time.h>
int clock_gettime(clockid_t clock_id, struct timespec *tp);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
