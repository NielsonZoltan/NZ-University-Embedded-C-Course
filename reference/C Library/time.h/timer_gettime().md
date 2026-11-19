---
tags: [reference, c-library, newlib-extension, header-time]
status: stub
gen: 04ffd35fa539
---
# timer_gettime()

Declared in `<time.h>`.

```c
#include <time.h>
int timer_gettime(timer_t timerid, struct itimerspec *value);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
