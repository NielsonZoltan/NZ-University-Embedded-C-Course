---
tags: [reference, c-library, newlib-extension, header-stdlib]
status: stub
gen: e7cc26b14ac4
---
# qsort_r()

Declared in `<stdlib.h>`.

```c
#include <stdlib.h>
void qsort_r(void *, size_t , size_t , int (*_compar)(const void *, const void *, void *), void *);
```

Not in the ISO C standard list used here: a POSIX/newlib extension, or not described yet.

## Related
- [[stdlib.h]]
- [[C Standard Library]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
