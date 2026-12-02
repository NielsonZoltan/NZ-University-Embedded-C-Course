---
tags: [reference, function, cmsis]
status: stub
gen: 79724e409b1f
---
# SysTick_Config

**System Tick Configuration**

```c
uint32_t SysTick_Config(uint32_t ticks);
```

Initializes the System Timer and its interrupt, and starts the System Tick Timer. Counter is in free running mode to generate periodic interrupts.

## Parameters
- `ticks`: Number of ticks between two interrupts. \return 0 Function succeeded. \return 1 Function failed. Note: When the variable <b>__Vendor_SysTickConfig</b> is set to 1, then the function <b>SysTick_Config</b> is not included. In this case, the file <b><i>device</i>.h</b> must contain a vendor-specific implementation of this function.

## Returns
0 Function succeeded. \return 1 Function failed. Note: When the variable <b>__Vendor_SysTickConfig</b> is set to 1, then the function <b>SysTick_Config</b> is not included. In this case, the file <b><i>device</i>.h</b> must contain a vendor-specific implementation of this function.

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
