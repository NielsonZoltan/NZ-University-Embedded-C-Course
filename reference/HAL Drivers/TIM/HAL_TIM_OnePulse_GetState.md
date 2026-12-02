---
tags: [reference, function, hal, module-tim]
status: stub
gen: 33c22535b0e7
---
# HAL_TIM_OnePulse_GetState

**Return the TIM One Pulse Mode handle state.**

```c
HAL_TIM_StateTypeDef HAL_TIM_OnePulse_GetState(const TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM OPM handle

## Returns
HAL state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
