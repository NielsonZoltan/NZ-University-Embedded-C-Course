---
tags: [reference, gcc-option, warnings]
status: stub
gen: 689ed4961b48
---
# gcc -Wmemset-transposed-args

**Warn about suspicious calls to memset where the third argument is constant literal zero and the second is not.**

```
-Wmemset-transposed-args
```

Turn it off with `-Wno-memset-transposed-args`.

## Related
- [[GCC Options - Warnings]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
