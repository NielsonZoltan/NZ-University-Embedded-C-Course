---
tags: [reference, function, hal, module-tim]
status: stub
gen: 5ed2c824f687
---
# HAL_TIMEx_HallSensor_Init

**Initializes the TIM Hall Sensor Interface and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_TIMEx_HallSensor_Init(TIM_HandleTypeDef *htim, const TIM_HallSensor_InitTypeDef *sConfig);
```

## Parameters
- `htim`: TIM Hall Sensor Interface handle
- `sConfig`: TIM Hall Sensor configuration structure

## Returns
HAL status

## Notes from ST
- When the timer instance is initialized in Hall Sensor Interface mode, timer channels 1 and channel 2 are reserved and cannot be used for other purpose.

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
