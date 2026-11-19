---
tags: [reference, c-library, c-standard, header-time]
status: stub
gen: 657e73f5419c
---
# strftime()

**Format broken-down time into a buffer**

```c
#include <time.h>
size_t strftime(char * _s, size_t _maxsize, const char * _fmt, const struct tm * _t);
```

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
