---
tags: [reference, gcc-option, general]
status: stub
gen: 142d51aa3cbf
---
# gcc -Wanalyzer-putenv-of-auto-var

**Warn about code paths in which an on-stack buffer is passed to putenv.**

```
-Wanalyzer-putenv-of-auto-var
```

Turn it off with `-Wno-analyzer-putenv-of-auto-var`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
