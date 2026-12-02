---
tags: [reference, function, cmsis]
status: stub
gen: 957e3e25693f
---
# __TZ_set_PSPLIM_NS

**Set Process Stack Pointer (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored.**

```c
void __TZ_set_PSPLIM_NS(uint32_t ProcStackPtrLimit);
```

Assigns the given value to the non-secure Process Stack Pointer Limit (PSPLIM) when in secure state.

## Parameters
- `ProcStackPtrLimit`: Process Stack Pointer Limit value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
