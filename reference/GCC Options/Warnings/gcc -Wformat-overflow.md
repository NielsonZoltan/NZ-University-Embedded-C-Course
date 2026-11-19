---
tags: [reference, gcc-option, warnings]
status: stub
gen: 9059c8cf856c
---
# gcc -Wformat-overflow

**Warn about function calls with format strings that write past the end of the destination region. Same as -Wformat-overflow=1. Same as -Wformat-overflow=.**

```
-Wformat-overflow<0,2>
```

Turn it off with `-Wno-format-overflow`.

## Related
- [[GCC Options - Warnings]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
