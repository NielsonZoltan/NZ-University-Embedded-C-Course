---
tags: [reference, c-library, newlib-extension, header-stdio]
status: stub
gen: 7798403d072b
---
# funopen()

Declared in `<stdio.h>`.

```c
#include <stdio.h>
FILE * funopen(const void *, int (*)(void *, char *, _READ_WRITE_BUFSIZE_TYPE ), int (*)(void *, const char *, _READ_WRITE_BUFSIZE_TYPE ), _fpos64_t (*)(void *, _fpos64_t , int ), int (*)(void *));
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[stdio.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
