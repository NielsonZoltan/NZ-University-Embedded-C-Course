---
tags: [reference, c-library, newlib-extension, header-time]
status: stub
gen: f6655a081f59
---
# timer_create()

Declared in `<time.h>`.

```c
#include <time.h>
int timer_create(clockid_t clock_id, struct sigevent * evp, timer_t * timerid);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
