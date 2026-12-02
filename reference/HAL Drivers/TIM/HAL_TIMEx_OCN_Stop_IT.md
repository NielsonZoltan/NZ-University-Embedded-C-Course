---
tags: [reference, function, hal, module-tim]
status: stub
gen: 3141ab530a5f
---
# HAL_TIMEx_OCN_Stop_IT

**Stops the TIM Output Compare signal generation in interrupt mode on the complementary output.**

```c
HAL_StatusTypeDef HAL_TIMEx_OCN_Stop_IT(TIM_HandleTypeDef *htim, uint32_t Channel);
```

## Parameters
- `htim`: TIM Output Compare handle
- `Channel`: TIM Channel to be disabled This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected TIM_CHANNEL_3: TIM Channel 3 selected

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
