---
tags: [reference, index, c-library]
status: stub
gen: 5b06d397181c
---
# stdlib.h

The C library header `<stdlib.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[a64l()]] |  |
| [[abort()]] | End the program abnormally, immediately |
| [[abs()]] | Absolute value of an int |
| [[aligned_alloc()]] | Allocate memory with a given alignment |
| [[arc4random_buf()]] |  |
| [[at_quick_exit()]] | Register a function to run at quick_exit |
| [[atexit()]] | Register a function to run at normal exit |
| [[atof()]] | Convert a string to double (no error checking: prefer strtod) |
| [[atoff()]] |  |
| [[atoi()]] | Convert a string to int (no error checking: prefer strtol) |
| [[atol()]] | Convert a string to long (no error checking) |
| [[atoll()]] | Convert a string to long long (no error checking) |
| [[bsearch()]] | Binary search in a sorted array |
| [[calloc()]] | Allocate zeroed memory for an array |
| [[cfree()]] |  |
| [[div()]] | Quotient and remainder of int division |
| [[drand48()]] |  |
| [[ecvt()]] |  |
| [[ecvtbuf()]] |  |
| [[ecvtf()]] |  |
| [[erand48()]] |  |
| [[exit()]] | End the program normally, running atexit handlers |
| [[fcvt()]] |  |
| [[fcvtbuf()]] |  |
| [[fcvtf()]] |  |
| [[free()]] | Release memory from malloc/calloc/realloc |
| [[gcvt()]] |  |
| [[gcvtf()]] |  |
| [[getenv()]] | Read an environment variable |
| [[getsubopt()]] |  |
| [[initstate()]] |  |
| [[itoa()]] |  |
| [[jrand48()]] |  |
| [[l64a()]] |  |
| [[labs()]] | Absolute value of a long |
| [[lcong48()]] |  |
| [[ldiv()]] | Quotient and remainder of long division |
| [[llabs()]] | Absolute value of a long long |
| [[lldiv()]] | Quotient and remainder of long long division |
| [[lrand48()]] |  |
| [[malloc()]] | Allocate memory from the heap |
| [[mblen()]] | Length of a multibyte character |
| [[mbstowcs()]] | Convert a multibyte string to a wide string |
| [[mbtowc()]] | Convert a multibyte character to a wide character |
| [[mkdtemp()]] |  |
| [[mkostemp()]] |  |
| [[mkostemps()]] |  |
| [[mkstemp()]] |  |
| [[mkstemps()]] |  |
| [[mrand48()]] |  |
| [[nrand48()]] |  |
| [[on_exit()]] |  |
| [[posix_memalign()]] |  |
| [[putenv()]] |  |
| [[qsort()]] | Sort an array with a comparison function |
| [[qsort_r()]] |  |
| [[quick_exit()]] | End the program running only at_quick_exit handlers |
| [[rand()]] | Pseudo-random int from 0 to RAND_MAX |
| [[rand_r()]] |  |
| [[random()]] |  |
| [[realloc()]] | Resize a heap allocation |
| [[reallocarray()]] |  |
| [[reallocf()]] |  |
| [[realpath()]] |  |
| [[rpmatch()]] |  |
| [[secure_getenv()]] |  |
| [[seed48()]] |  |
| [[setenv()]] |  |
| [[setkey()]] |  |
| [[setstate()]] |  |
| [[srand()]] | Seed the rand() generator |
| [[srand48()]] |  |
| [[srandom()]] |  |
| [[strtod()]] | Convert a string to double, reporting where parsing stopped |
| [[strtod_l()]] |  |
| [[strtof()]] | Convert a string to float |
| [[strtof_l()]] |  |
| [[strtol()]] | Convert a string to long in any base, reporting where parsing stopped |
| [[strtol_l()]] |  |
| [[strtold()]] | Convert a string to long double |
| [[strtold_l()]] |  |
| [[strtoll()]] | Convert a string to long long in any base |
| [[strtoll_l()]] |  |
| [[strtoul()]] | Convert a string to unsigned long in any base |
| [[strtoul_l()]] |  |
| [[strtoull()]] | Convert a string to unsigned long long in any base |
| [[strtoull_l()]] |  |
| [[system()]] | Run a command through the host's shell |
| [[unsetenv()]] |  |
| [[utoa()]] |  |
| [[wcstombs()]] | Convert a wide string to a multibyte string |
| [[wctomb()]] | Convert a wide character to a multibyte character |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
