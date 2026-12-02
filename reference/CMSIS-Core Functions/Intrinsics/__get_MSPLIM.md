---
tags: [reference, function, cmsis]
status: stub
gen: c836b66eb0cf
---
# __get_MSPLIM

**Get Main Stack Pointer Limit Devices without ARMv8-M Main Extensions (i.e. Cortex-M23) lack the non-secure Stack Pointer Limit register hence zero is returned always.**

```c
uint32_t __get_MSPLIM(void);
```

Returns the current value of the Main Stack Pointer Limit (MSPLIM).

## Returns
MSPLIM Register value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc_m.h`
