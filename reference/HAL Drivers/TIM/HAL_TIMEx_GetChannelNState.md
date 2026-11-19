---
tags: [reference, function, hal, module-tim]
status: stub
gen: 5e63f4006890
---
# HAL_TIMEx_GetChannelNState

**Return actual state of the TIM complementary channel.**

```c
HAL_TIM_ChannelStateTypeDef HAL_TIMEx_GetChannelNState(const TIM_HandleTypeDef *htim, uint32_t ChannelN);
```

## Parameters
- `htim`: TIM handle
- `ChannelN`: TIM Complementary channel This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected TIM_CHANNEL_3: TIM Channel 3 selected

## Returns
TIM Complementary channel state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
