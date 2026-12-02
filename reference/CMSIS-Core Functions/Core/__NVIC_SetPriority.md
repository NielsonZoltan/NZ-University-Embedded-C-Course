---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_SetPriority"]
gen: cc2e82cd2c97
---
# __NVIC_SetPriority

**Set Interrupt Priority**

```c
void __NVIC_SetPriority(IRQn_Type IRQn, uint32_t priority);
```

Sets the priority of a device specific interrupt or a processor exception. The interrupt number can be positive to specify a device specific interrupt, or negative to specify a processor exception.

## Parameters
- `IRQn`: Interrupt number. \param [in] priority Priority to set. Note: The priority cannot be set for every processor exception.

Usually called through: `NVIC_SetPriority`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
