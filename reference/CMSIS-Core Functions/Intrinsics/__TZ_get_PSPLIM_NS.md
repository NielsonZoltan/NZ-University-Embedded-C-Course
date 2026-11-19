---
tags: [reference, function, cmsis]
status: stub
gen: d01d3d82f3b6
---
# __TZ_get_PSPLIM_NS

**Get Process Stack Pointer Limit (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always.**

```c
uint32_t __TZ_get_PSPLIM_NS(void);
```

Returns the current value of the non-secure Process Stack Pointer Limit (PSPLIM) when in secure state.

## Returns
PSPLIM Register value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
