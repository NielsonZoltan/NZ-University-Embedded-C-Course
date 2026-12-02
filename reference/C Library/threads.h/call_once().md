---
tags: [reference, c-library, c-standard, header-threads]
status: stub
gen: c9f206c10589
---
# call_once()

**Run a function exactly once across threads**

```c
#include <threads.h>
void call_once(once_flag *, void (*)(void));
```

## Related
- [[threads.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
