---
tags: [reference, gcc-option, warnings]
status: stub
gen: b748cfd0d32f
---
# gcc -Wsizeof-array-div

**Warn about divisions of two sizeof operators when the first one is applied to an array and the divisor does not equal the size of the array element.**

```
-Wsizeof-array-div
```

Turn it off with `-Wno-sizeof-array-div`.

## Related
- [[GCC Options - Warnings]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
