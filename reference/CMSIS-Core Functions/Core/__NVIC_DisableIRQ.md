---
tags: [reference, function, cmsis]
status: stub
aliases: ["NVIC_DisableIRQ"]
gen: 8daa03fe30ff
---
# __NVIC_DisableIRQ

**Disable Interrupt**

```c
void __NVIC_DisableIRQ(IRQn_Type IRQn);
```

Disables a device specific interrupt in the NVIC interrupt controller.

## Parameters
- `IRQn`: Device specific interrupt number. Note: IRQn must not be negative.

Usually called through: `NVIC_DisableIRQ`

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `core_cm4.h`
