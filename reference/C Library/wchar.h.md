---
tags: [reference, index, c-library]
status: stub
gen: b620b10c9f32
---
# wchar.h

The C library header `<wchar.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[btowc()]] | Convert a single byte to a wide character |
| [[fgetwc()]] | Read a wide character from a stream |
| [[fgetwc_unlocked()]] |  |
| [[fgetws()]] | Read a wide string from a stream |
| [[fgetws_unlocked()]] |  |
| [[fputwc()]] | Write a wide character to a stream |
| [[fputwc_unlocked()]] |  |
| [[fputws()]] | Write a wide string to a stream |
| [[fputws_unlocked()]] |  |
| [[fwide()]] | Set or query a stream's orientation (byte or wide) |
| [[fwprintf()]] | Wide-character fprintf |
| [[fwscanf()]] | Wide-character fscanf |
| [[getwc()]] | Read a wide character from a stream (may be a macro) |
| [[getwc_unlocked()]] |  |
| [[getwchar()]] | Read a wide character from stdin |
| [[getwchar_unlocked()]] |  |
| [[mbrlen()]] | Restartable mblen |
| [[mbrtowc()]] | Restartable mbtowc |
| [[mbsinit()]] | True if a conversion state is the initial state |
| [[mbsnrtowcs()]] |  |
| [[mbsrtowcs()]] | Restartable mbstowcs |
| [[open_wmemstream()]] |  |
| [[putwc()]] | Write a wide character to a stream (may be a macro) |
| [[putwc_unlocked()]] |  |
| [[putwchar()]] | Write a wide character to stdout |
| [[putwchar_unlocked()]] |  |
| [[swprintf()]] | Wide-character snprintf |
| [[swscanf()]] | Wide-character sscanf |
| [[ungetwc()]] | Push a wide character back onto a stream |
| [[vfwprintf()]] | Wide-character vfprintf |
| [[vfwscanf()]] | Wide-character vfscanf |
| [[vswprintf()]] | Wide-character vsnprintf |
| [[vswscanf()]] | Wide-character vsscanf |
| [[vwprintf()]] | Wide-character vprintf |
| [[vwscanf()]] | Wide-character vscanf |
| [[wcpcpy()]] |  |
| [[wcpncpy()]] |  |
| [[wcrtomb()]] | Restartable wctomb |
| [[wcscasecmp()]] |  |
| [[wcscasecmp_l()]] |  |
| [[wcscat()]] | Append a wide string |
| [[wcschr()]] | Find a wide character in a wide string |
| [[wcscmp()]] | Compare two wide strings |
| [[wcscoll()]] | Compare wide strings using the locale |
| [[wcscoll_l()]] |  |
| [[wcscpy()]] | Copy a wide string |
| [[wcscspn()]] | Wide-string version of strcspn |
| [[wcsdup()]] |  |
| [[wcsftime()]] | Wide-character strftime |
| [[wcsftime_l()]] |  |
| [[wcslcat()]] |  |
| [[wcslcpy()]] |  |
| [[wcslen()]] | Length of a wide string |
| [[wcsncasecmp()]] |  |
| [[wcsncasecmp_l()]] |  |
| [[wcsncat()]] | Append at most n wide characters |
| [[wcsncmp()]] | Compare at most n wide characters |
| [[wcsncpy()]] | Copy at most n wide characters |
| [[wcsnlen()]] |  |
| [[wcsnrtombs()]] |  |
| [[wcspbrk()]] | Wide-string version of strpbrk |
| [[wcsrchr()]] | Find the last occurrence of a wide character |
| [[wcsrtombs()]] | Restartable wcstombs |
| [[wcsspn()]] | Wide-string version of strspn |
| [[wcsstr()]] | Find a wide substring |
| [[wcstod()]] | Convert a wide string to double |
| [[wcstod_l()]] |  |
| [[wcstof()]] | Convert a wide string to float |
| [[wcstof_l()]] |  |
| [[wcstok()]] | Split a wide string into tokens |
| [[wcstol()]] | Convert a wide string to long |
| [[wcstol_l()]] |  |
| [[wcstold()]] | Convert a wide string to long double |
| [[wcstold_l()]] |  |
| [[wcstoll()]] | Convert a wide string to long long |
| [[wcstoll_l()]] |  |
| [[wcstoul()]] | Convert a wide string to unsigned long |
| [[wcstoul_l()]] |  |
| [[wcstoull()]] | Convert a wide string to unsigned long long |
| [[wcstoull_l()]] |  |
| [[wcswidth()]] |  |
| [[wcsxfrm()]] | Transform a wide string for locale comparison |
| [[wcsxfrm_l()]] |  |
| [[wctob()]] | Convert a wide character to a single byte |
| [[wcwidth()]] |  |
| [[wmemchr()]] | Find a wide character in memory |
| [[wmemcmp()]] | Compare n wide characters |
| [[wmemcpy()]] | Copy n wide characters (no overlap) |
| [[wmemmove()]] | Copy n wide characters (overlap allowed) |
| [[wmempcpy()]] |  |
| [[wmemset()]] | Fill memory with a wide character |
| [[wprintf()]] | Wide-character printf |
| [[wscanf()]] | Wide-character scanf |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
