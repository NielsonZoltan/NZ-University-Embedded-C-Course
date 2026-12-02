---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_GetActive"]
gen: 22ed231c258b
---
# __NVIC_GetActive

**Get Active Interrupt**

```c
uint32_t __NVIC_GetActive(IRQn_Type IRQn);
```

Reads the active register in the NVIC and returns the active bit for the device specific interrupt.

## Parameters
- `IRQn`: Device specific interrupt number. \return 0 Interrupt status is not active. \return 1 Interrupt status is active. Note: IRQn must not be negative.

## Returns
0 Interrupt status is not active. \return 1 Interrupt status is active. Note: IRQn must not be negative.

Usually called through: `NVIC_GetActive`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
