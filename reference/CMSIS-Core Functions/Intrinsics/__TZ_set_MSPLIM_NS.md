---
tags: [reference, function, cmsis]
status: stub
gen: 63d632a176be
---
# __TZ_set_MSPLIM_NS

**Set Main Stack Pointer Limit (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence the write is silently ignored.**

```c
void __TZ_set_MSPLIM_NS(uint32_t MainStackPtrLimit);
```

Assigns the given value to the non-secure Main Stack Pointer Limit (MSPLIM) when in secure state.

## Parameters
- `MainStackPtrLimit`: Main Stack Pointer value to set

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
