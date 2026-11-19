---
tags: [reference, gcc-option, general]
status: stub
gen: f1bf52568294
---
# gcc -Wanalyzer-fd-access-mode-mismatch

**Warn about code paths in which read on a write-only file descriptor is attempted, or vice versa.**

```
-Wanalyzer-fd-access-mode-mismatch
```

Turn it off with `-Wno-analyzer-fd-access-mode-mismatch`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
