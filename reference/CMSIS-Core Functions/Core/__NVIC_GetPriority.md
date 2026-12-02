---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_GetPriority"]
gen: 806b7cbdc7ed
---
# __NVIC_GetPriority

**Get Interrupt Priority**

```c
uint32_t __NVIC_GetPriority(IRQn_Type IRQn);
```

Reads the priority of a device specific interrupt or a processor exception. The interrupt number can be positive to specify a device specific interrupt, or negative to specify a processor exception.

## Parameters
- `IRQn`: Interrupt number. \return Interrupt Priority. Value is aligned automatically to the implemented priority bits of the microcontroller.

## Returns
Interrupt Priority. Value is aligned automatically to the implemented priority bits of the microcontroller.

Usually called through: `NVIC_GetPriority`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
