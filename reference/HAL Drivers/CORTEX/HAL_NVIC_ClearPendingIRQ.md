---
tags: [reference, function, hal, module-cortex]
status: stub
gen: ad7cff48e795
---
# HAL_NVIC_ClearPendingIRQ

**Clear the pending bit of an external interrupt.**

```c
void HAL_NVIC_ClearPendingIRQ(IRQn_Type IRQn);
```

## Parameters
- `IRQn`: External interrupt number. This parameter can be an enumerator of IRQn_Type enumeration (For the complete STM32 Devices IRQ Channels list, please refer to the appropriate CMSIS device file (stm32l4xxxx.h))

## Returns
None

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
