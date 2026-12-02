---
tags: [reference, gcc-option, general]
status: stub
gen: 6afab1e6199c
---
# gcc -Wanalyzer-va-list-leak

**Warn about code paths in which va_start or va_copy is used without a corresponding va_end.**

```
-Wanalyzer-va-list-leak
```

Turn it off with `-Wno-analyzer-va-list-leak`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
