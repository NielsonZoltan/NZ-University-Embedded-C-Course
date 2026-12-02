---
tags: [reference, function, hal, module-tim]
status: stub
gen: 92a07b214a03
---
# HAL_TIM_DMABurstState

**Return actual state of a DMA burst operation.**

```c
HAL_TIM_DMABurstStateTypeDef HAL_TIM_DMABurstState(const TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM handle

## Returns
DMA burst state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
