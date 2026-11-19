---
tags: [reference, gcc-option, general]
status: stub
gen: 8eec5a035300
---
# gcc -Wanalyzer-exposure-through-uninit-copy

**Warn about code paths in which sensitive data is copied across a security boundary.**

```
-Wanalyzer-exposure-through-uninit-copy
```

Turn it off with `-Wno-analyzer-exposure-through-uninit-copy`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
