---
tags: [reference, function, hal, module-tim]
status: stub
gen: 78d0156fd625
---
# HAL_TIM_Base_Start_DMA

**Starts the TIM Base generation in DMA mode.**

```c
HAL_StatusTypeDef HAL_TIM_Base_Start_DMA(TIM_HandleTypeDef *htim, const uint32_t *pData, uint16_t Length);
```

## Parameters
- `htim`: TIM Base handle
- `pData`: The source Buffer address.
- `Length`: The length of data to be transferred from memory to peripheral.

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
