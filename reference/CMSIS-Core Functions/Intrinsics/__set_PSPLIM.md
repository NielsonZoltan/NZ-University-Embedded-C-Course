---
tags: [reference, function, cmsis]
status: stub
gen: efa785b47dcc
---
# __set_PSPLIM

**Set Process Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored in non-secure mode.**

```c
void __set_PSPLIM(uint32_t ProcStackPtrLimit);
```

Assigns the given value to the Process Stack Pointer Limit (PSPLIM).

## Parameters
- `ProcStackPtrLimit`: Process Stack Pointer Limit value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
