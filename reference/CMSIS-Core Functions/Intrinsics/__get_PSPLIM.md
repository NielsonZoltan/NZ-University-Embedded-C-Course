---
tags: [reference, function, cmsis]
status: stub
gen: e0f094cf9741
---
# __get_PSPLIM

**Get Process Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always in non-secure mode.**

```c
uint32_t __get_PSPLIM(void);
```

Returns the current value of the Process Stack Pointer Limit (PSPLIM).

## Returns
PSPLIM Register value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
