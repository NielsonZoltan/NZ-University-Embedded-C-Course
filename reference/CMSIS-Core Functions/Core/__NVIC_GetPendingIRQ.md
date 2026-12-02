---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_GetPendingIRQ"]
gen: a7e1f375e72a
---
# __NVIC_GetPendingIRQ

**Get Pending Interrupt**

```c
uint32_t __NVIC_GetPendingIRQ(IRQn_Type IRQn);
```

Reads the NVIC pending register and returns the pending bit for the specified device specific interrupt.

## Parameters
- `IRQn`: Device specific interrupt number. \return 0 Interrupt status is not pending. \return 1 Interrupt status is pending. Note: IRQn must not be negative.

## Returns
0 Interrupt status is not pending. \return 1 Interrupt status is pending. Note: IRQn must not be negative.

Usually called through: `NVIC_GetPendingIRQ`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
