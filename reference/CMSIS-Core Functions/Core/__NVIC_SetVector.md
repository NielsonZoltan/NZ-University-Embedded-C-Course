---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_SetVector"]
gen: 768cfbac24cd
---
# __NVIC_SetVector

**Set Interrupt Vector**

```c
void __NVIC_SetVector(IRQn_Type IRQn, uint32_t vector);
```

Sets an interrupt vector in SRAM based interrupt vector table. The interrupt number can be positive to specify a device specific interrupt, or negative to specify a processor exception. VTOR must been relocated to SRAM before.

## Parameters
- `IRQn`: Interrupt number \param [in] vector Address of interrupt handler function

Usually called through: `NVIC_SetVector`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
