---
tags: [reference, gcc-option, general]
status: stub
gen: 9b6b24d817e3
---
# gcc -Wanalyzer-fd-use-after-close

**Warn about code paths in which a read or write is performed on a closed file descriptor.**

```
-Wanalyzer-fd-use-after-close
```

Turn it off with `-Wno-analyzer-fd-use-after-close`.

## Related
- [[GCC Options - General]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
