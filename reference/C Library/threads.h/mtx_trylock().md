---
tags: [reference, c-library, c-standard, header-threads]
status: stub
gen: ae90a3015153
---
# mtx_trylock()

**Lock a mutex if it's free, without waiting**

```c
#include <threads.h>
int mtx_trylock(mtx_t *);
```

## Related
- [[threads.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
