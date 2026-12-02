---
tags: [reference, c-library, c-standard, header-threads]
status: stub
gen: e6d48eb87ce7
---
# mtx_timedlock()

**Lock a mutex, waiting up to a deadline**

```c
#include <threads.h>
int mtx_timedlock(mtx_t * , const struct timespec *);
```

## Related
- [[threads.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
