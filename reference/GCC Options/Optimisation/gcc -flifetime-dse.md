---
tags: [reference, gcc-option, optimisation]
status: stub
gen: e61244024655
---
# gcc -flifetime-dse

**Tell DSE that the storage for a C++ object is dead when the constructor starts and when the destructor finishes.**

```
-flifetime-dse
```

Turn it off with `-fno-lifetime-dse`.

## Related
- [[GCC Options - Optimisation]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
