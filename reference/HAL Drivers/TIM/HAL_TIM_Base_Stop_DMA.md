---
tags: [reference, function, hal, module-tim]
status: stub
gen: b4fb52aa7a7b
---
# HAL_TIM_Base_Stop_DMA

**Stops the TIM Base generation in DMA mode.**

```c
HAL_StatusTypeDef HAL_TIM_Base_Stop_DMA(TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Base handle

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
