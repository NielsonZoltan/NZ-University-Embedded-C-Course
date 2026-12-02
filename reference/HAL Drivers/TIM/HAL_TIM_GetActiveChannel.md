---
tags: [reference, function, hal, module-tim]
status: stub
gen: 683623ca8d48
---
# HAL_TIM_GetActiveChannel

**Return the TIM Encoder Mode handle state.**

```c
HAL_TIM_ActiveChannel HAL_TIM_GetActiveChannel(const TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM handle

## Returns
Active channel

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
