---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_GetVector"]
gen: 2a3383253cd4
---
# __NVIC_GetVector

**Get Interrupt Vector**

```c
uint32_t __NVIC_GetVector(IRQn_Type IRQn);
```

Reads an interrupt vector from interrupt vector table. The interrupt number can be positive to specify a device specific interrupt, or negative to specify a processor exception.

## Parameters
- `IRQn`: Interrupt number. \return Address of interrupt handler function

## Returns
Address of interrupt handler function

Usually called through: `NVIC_GetVector`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
