---
tags: [reference, function, hal, module-cortex]
status: stub
gen: 5a6574af59d1
---
# HAL_NVIC_GetPendingIRQ

**Get Pending Interrupt (read the pending register in the NVIC and return the pending bit for the specified interrupt).**

```c
uint32_t HAL_NVIC_GetPendingIRQ(IRQn_Type IRQn);
```

## Parameters
- `IRQn`: External interrupt number. This parameter can be an enumerator of IRQn_Type enumeration (For the complete STM32 Devices IRQ Channels list, please refer to the appropriate CMSIS device file (stm32l4xxxx.h))

## Returns
status: - 0 Interrupt status is not pending. - 1 Interrupt status is pending.

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
