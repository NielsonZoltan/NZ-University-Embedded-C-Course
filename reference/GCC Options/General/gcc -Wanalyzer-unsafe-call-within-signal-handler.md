---
tags: [reference, gcc-option, general]
status: stub
gen: e013f8741b84
---
# gcc -Wanalyzer-unsafe-call-within-signal-handler

**Warn about code paths in which an async-signal-unsafe function is called from a signal handler.**

```
-Wanalyzer-unsafe-call-within-signal-handler
```

Turn it off with `-Wno-analyzer-unsafe-call-within-signal-handler`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
