---
tags: [reference, c-library, newlib-extension, header-time]
status: stub
gen: 2e8571336277
---
# strftime_l()

Declared in `<time.h>`.

```c
#include <time.h>
size_t strftime_l(char * _s, size_t _maxsize, const char * _fmt, const struct tm * _t, locale_t _l);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[time.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
