---
tags: [reference, gcc-option, general]
status: stub
gen: f5e413ca6780
---
# gcc -Wanalyzer-deref-before-check

**Warn about code paths in which a pointer is checked for NULL after it has already been dereferenced.**

```
-Wanalyzer-deref-before-check
```

Turn it off with `-Wno-analyzer-deref-before-check`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
