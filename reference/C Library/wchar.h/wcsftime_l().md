---
tags: [reference, c-library, newlib-extension, header-wchar]
status: stub
gen: c8bb613dbbd9
---
# wcsftime_l()

Declared in `<wchar.h>`.

```c
#include <wchar.h>
size_t wcsftime_l(wchar_t *, size_t, const wchar_t *, const struct tm *, locale_t);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[wchar.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
