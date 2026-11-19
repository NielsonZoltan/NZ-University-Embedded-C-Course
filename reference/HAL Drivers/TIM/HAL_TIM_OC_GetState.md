---
tags: [reference, function, hal, module-tim]
status: stub
gen: 6b6cad0f48b0
---
# HAL_TIM_OC_GetState

**Return the TIM OC handle state.**

```c
HAL_TIM_StateTypeDef HAL_TIM_OC_GetState(const TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Output Compare handle

## Returns
HAL state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
