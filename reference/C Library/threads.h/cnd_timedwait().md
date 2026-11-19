---
tags: [reference, c-library, c-standard, header-threads]
status: stub
gen: 0ce34f99d096
---
# cnd_timedwait()

**Wait on a condition variable until a deadline**

```c
#include <threads.h>
int cnd_timedwait(cnd_t *, mtx_t * , const struct timespec *);
```

## Related
- [[threads.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
