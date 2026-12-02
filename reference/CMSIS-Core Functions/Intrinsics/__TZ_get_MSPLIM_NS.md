---
tags: [reference, function, cmsis]
status: stub
gen: 51394444f5e7
---
# __TZ_get_MSPLIM_NS

**Get Main Stack Pointer Limit (non-secure) Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always.**

```c
uint32_t __TZ_get_MSPLIM_NS(void);
```

Returns the current value of the non-secure Main Stack Pointer Limit(MSPLIM) when in secure state.

## Returns
MSPLIM Register value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
