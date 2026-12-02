---
tags: [reference, function, cmsis]
status: stub
gen: 5df3b11cfc90
---
# __cmsis_start

**Initializes data and bss sections**

```c
__NO_RETURN void __cmsis_start(void);
```

This default implementations initialized all data and additional bss sections relying on .copy.table and .zero.table specified properly in the used linker script.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
