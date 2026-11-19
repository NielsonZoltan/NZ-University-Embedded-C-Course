---
tags: [reference, function, hal, module-tim]
status: stub
gen: bd4f6b97d496
---
# HAL_TIMEx_HallSensor_Start_IT

**Starts the TIM Hall Sensor Interface in interrupt mode.**

```c
HAL_StatusTypeDef HAL_TIMEx_HallSensor_Start_IT(TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Hall Sensor Interface handle

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
