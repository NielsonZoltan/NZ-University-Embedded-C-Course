---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_ClearPendingIRQ"]
gen: 954b5034bf27
---
# __NVIC_ClearPendingIRQ

**Clear Pending Interrupt**

```c
void __NVIC_ClearPendingIRQ(IRQn_Type IRQn);
```

Clears the pending bit of a device specific interrupt in the NVIC pending register.

## Parameters
- `IRQn`: Device specific interrupt number. Note: IRQn must not be negative.

Usually called through: `NVIC_ClearPendingIRQ`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
