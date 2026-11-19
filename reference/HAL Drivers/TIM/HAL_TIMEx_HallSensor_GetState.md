---
tags: [reference, function, hal, module-tim]
status: stub
gen: f6d387fcea54
---
# HAL_TIMEx_HallSensor_GetState

**Return the TIM Hall Sensor interface handle state.**

```c
HAL_TIM_StateTypeDef HAL_TIMEx_HallSensor_GetState(const TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Hall Sensor handle

## Returns
HAL state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
