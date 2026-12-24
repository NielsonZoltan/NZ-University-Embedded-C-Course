---
tags: [concept, c-library, group-headers]
status: seed
---
# stdarg.h

## The idea
Macros for variadic functions: va_list, va_start, va_arg, va_end.

## Why it matters
`va_list`, `va_start`, `va_arg` and `va_end` let a function take a variable number of arguments, like `printf`. Nothing checks the types: `va_arg` must name the promoted type (`int` for `char`/`short`, `double` for `float`).

## In our designs
- A logging wrapper takes `(const char *fmt, ...)` and forwards a `va_list` to `vsnprintf`. Add `__attribute__((format(printf, 1, 2)))` so GCC checks callers' format strings.
- Variadic calls are slower and unchecked; avoid them in hot paths.

## Related
- [[Variadic Function]]
- [[C Standard Library - Index]]

## Check yourself
- Why is `va_arg(ap, float)` wrong?
- What does the `format(printf, 1, 2)` attribute buy you?

## My notes


## Sources
- `<stdarg.h>`: ISO/IEC 9899:2011 (C11) 7.16; `va_arg` with a type that doesn't match the promoted argument is undefined: 7.16.1.1 paragraph 2.
- `format` attribute: GCC manual, Common Function Attributes.
