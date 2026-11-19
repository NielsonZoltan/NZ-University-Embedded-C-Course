---
tags: [reference, index, c-library]
status: stub
gen: 7090aff9924f
---
# string.h

The C library header `<string.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[memccpy()]] |  |
| [[memchr()]] | Find the first occurrence of a byte in memory |
| [[memcmp()]] | Compare two memory areas byte by byte |
| [[memcpy()]] | Copy n bytes between memory areas that must not overlap |
| [[memmem()]] |  |
| [[memmove()]] | Copy n bytes; the areas may overlap |
| [[mempcpy()]] |  |
| [[memrchr()]] |  |
| [[memset()]] | Fill memory with a byte value |
| [[rawmemchr()]] |  |
| [[stpcpy()]] |  |
| [[stpncpy()]] |  |
| [[strcasestr()]] |  |
| [[strcat()]] | Append one string to another (no size check) |
| [[strchr()]] | Find the first occurrence of a char in a string |
| [[strchrnul()]] |  |
| [[strcmp()]] | Compare two strings (0 if equal) |
| [[strcoll()]] | Compare two strings using the locale's ordering |
| [[strcoll_l()]] |  |
| [[strcpy()]] | Copy a string including its '\0' (no size check: can overflow) |
| [[strcspn()]] | Length of the leading part of a string with none of the given chars |
| [[strdup()]] |  |
| [[strerror()]] | Message text for an errno value |
| [[strerror_l()]] |  |
| [[strerror_r()]] |  |
| [[strlcat()]] |  |
| [[strlcpy()]] |  |
| [[strlen()]] | Length of a string, not counting the '\0' |
| [[strlwr()]] |  |
| [[strncat()]] | Append at most n chars and a '\0' |
| [[strncmp()]] | Compare at most n chars of two strings |
| [[strncpy()]] | Copy at most n chars; does NOT always add '\0' |
| [[strndup()]] |  |
| [[strnlen()]] |  |
| [[strnstr()]] |  |
| [[strpbrk()]] | Find the first char in a string that is one of the given chars |
| [[strrchr()]] | Find the last occurrence of a char in a string |
| [[strsep()]] |  |
| [[strsignal()]] |  |
| [[strspn()]] | Length of the leading part of a string made only of the given chars |
| [[strstr()]] | Find a substring |
| [[strtok()]] | Split a string into tokens (modifies it, not re-entrant) |
| [[strtok_r()]] |  |
| [[strtosigno()]] |  |
| [[strupr()]] |  |
| [[strverscmp()]] |  |
| [[strxfrm()]] | Transform a string for locale-aware comparison |
| [[strxfrm_l()]] |  |
| [[timingsafe_bcmp()]] |  |
| [[timingsafe_memcmp()]] |  |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
