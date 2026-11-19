---
tags: [reference, function, hal, module-tim]
status: stub
gen: afecb0505d5f
---
# HAL_TIM_Encoder_GetState

**Return the TIM Encoder Mode handle state.**

```c
HAL_TIM_StateTypeDef HAL_TIM_Encoder_GetState(const TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Encoder Interface handle

## Returns
HAL state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
