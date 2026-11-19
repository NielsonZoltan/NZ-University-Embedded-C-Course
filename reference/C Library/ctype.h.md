---
tags: [reference, index, c-library]
status: stub
gen: c992e0a1e47b
---
# ctype.h

The C library header `<ctype.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[isalnum()]] | True if the character is a letter or digit |
| [[isalnum_l()]] |  |
| [[isalpha()]] | True if the character is a letter |
| [[isalpha_l()]] |  |
| [[isascii()]] |  |
| [[isascii_l()]] |  |
| [[isblank()]] | True if the character is a space or tab |
| [[isblank_l()]] |  |
| [[iscntrl()]] | True if the character is a control character (0x00-0x1F, 0x7F) |
| [[iscntrl_l()]] |  |
| [[isdigit()]] | True if the character is a decimal digit '0'-'9' |
| [[isdigit_l()]] |  |
| [[isgraph()]] | True if the character is printable and not a space |
| [[isgraph_l()]] |  |
| [[islower()]] | True if the character is a lower-case letter |
| [[islower_l()]] |  |
| [[isprint()]] | True if the character is printable, including space |
| [[isprint_l()]] |  |
| [[ispunct()]] | True if the character is punctuation |
| [[ispunct_l()]] |  |
| [[isspace()]] | True if the character is white space (space, \t, \n, \v, \f, \r) |
| [[isspace_l()]] |  |
| [[isupper()]] | True if the character is an upper-case letter |
| [[isupper_l()]] |  |
| [[isxdigit()]] | True if the character is a hex digit (0-9, a-f, A-F) |
| [[isxdigit_l()]] |  |
| [[toascii()]] |  |
| [[toascii_l()]] |  |
| [[tolower()]] | Convert a character to lower case |
| [[tolower_l()]] |  |
| [[toupper()]] | Convert a character to upper case |
| [[toupper_l()]] |  |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
