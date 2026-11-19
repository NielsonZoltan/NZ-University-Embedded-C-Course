---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_SetPendingIRQ"]
gen: f6db72a4736b
---
# __NVIC_SetPendingIRQ

**Set Pending Interrupt**

```c
void __NVIC_SetPendingIRQ(IRQn_Type IRQn);
```

Sets the pending bit of a device specific interrupt in the NVIC pending register.

## Parameters
- `IRQn`: Device specific interrupt number. Note: IRQn must not be negative.

Usually called through: `NVIC_SetPendingIRQ`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
