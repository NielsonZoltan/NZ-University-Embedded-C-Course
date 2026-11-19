---
tags: [reference, c-library, newlib-extension, header-time]
status: stub
gen: 655053ce66ab
---
# nanosleep()

Declared in `<time.h>`.

```c
#include <time.h>
int nanosleep(const struct timespec *rqtp, struct timespec *rmtp);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
