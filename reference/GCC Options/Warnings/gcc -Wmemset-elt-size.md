---
tags: [reference, gcc-option, warnings]
status: stub
gen: ee0a3710c4c7
---
# gcc -Wmemset-elt-size

**Warn about suspicious calls to memset where the third argument contains the number of elements not multiplied by the element size.**

```
-Wmemset-elt-size
```

Turn it off with `-Wno-memset-elt-size`.

## Related
- [[GCC Options - Warnings]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
