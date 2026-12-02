---
tags: [reference, c-library, newlib-extension, header-wchar]
status: stub
gen: 88600b40d4d7
---
# mbsnrtowcs()

Declared in `<wchar.h>`.

```c
#include <wchar.h>
size_t mbsnrtowcs(wchar_t *, const char **, size_t, size_t, mbstate_t *);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[wchar.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
