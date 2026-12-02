---
tags: [reference, function, hal, module-tim]
status: stub
gen: c8d74cce3ae6
---
# HAL_TIM_DMABurst_WriteStop

**Stops the TIM DMA Burst mode**

```c
HAL_StatusTypeDef HAL_TIM_DMABurst_WriteStop(TIM_HandleTypeDef *htim, uint32_t BurstRequestSrc);
```

## Parameters
- `htim`: TIM handle
- `BurstRequestSrc`: TIM DMA Request sources to disable

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
