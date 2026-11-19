---
tags: [reference, function, hal, module-tim]
status: stub
gen: a86d00604452
---
# HAL_TIM_DMABurst_ReadStop

**Stop the DMA burst reading**

```c
HAL_StatusTypeDef HAL_TIM_DMABurst_ReadStop(TIM_HandleTypeDef *htim, uint32_t BurstRequestSrc);
```

## Parameters
- `htim`: TIM handle
- `BurstRequestSrc`: TIM DMA Request sources to disable.

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
