---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_GetEnableIRQ"]
gen: 79e8a03aa59e
---
# __NVIC_GetEnableIRQ

**Get Interrupt Enable status**

```c
uint32_t __NVIC_GetEnableIRQ(IRQn_Type IRQn);
```

Returns a device specific interrupt enable status from the NVIC interrupt controller.

## Parameters
- `IRQn`: Device specific interrupt number. \return 0 Interrupt is not enabled. \return 1 Interrupt is enabled. Note: IRQn must not be negative.

## Returns
0 Interrupt is not enabled. \return 1 Interrupt is enabled. Note: IRQn must not be negative.

Usually called through: `NVIC_GetEnableIRQ`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
