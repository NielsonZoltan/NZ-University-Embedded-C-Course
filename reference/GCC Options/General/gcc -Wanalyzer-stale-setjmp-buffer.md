---
tags: [reference, gcc-option, general]
status: stub
gen: c5e7d3d86edd
---
# gcc -Wanalyzer-stale-setjmp-buffer

**Warn about code paths in which a longjmp rewinds to a jmp_buf saved in a stack frame that has returned.**

```
-Wanalyzer-stale-setjmp-buffer
```

Turn it off with `-Wno-analyzer-stale-setjmp-buffer`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
