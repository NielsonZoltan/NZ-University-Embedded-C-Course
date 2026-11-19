---
tags: [reference, function, cmsis]
status: stub
gen: dbd3763a111b
---
# __set_MSPLIM

**Set Main Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored.**

```c
void __set_MSPLIM(uint32_t MainStackPtrLimit);
```

Assigns the given value to the Main Stack Pointer Limit (MSPLIM).

## Parameters
- `MainStackPtrLimit`: Main Stack Pointer Limit value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
