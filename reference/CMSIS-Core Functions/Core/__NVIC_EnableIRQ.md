---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_EnableIRQ"]
gen: d97e1cadd43d
---
# __NVIC_EnableIRQ

**Enable Interrupt**

```c
void __NVIC_EnableIRQ(IRQn_Type IRQn);
```

Enables a device specific interrupt in the NVIC interrupt controller.

## Parameters
- `IRQn`: Device specific interrupt number. Note: IRQn must not be negative.

Usually called through: `NVIC_EnableIRQ`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
