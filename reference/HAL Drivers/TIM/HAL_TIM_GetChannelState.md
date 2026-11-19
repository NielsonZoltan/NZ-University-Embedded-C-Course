---
tags: [reference, function, hal, module-tim]
status: stub
gen: 63c41e212403
---
# HAL_TIM_GetChannelState

**Return actual state of the TIM channel.**

```c
HAL_TIM_ChannelStateTypeDef HAL_TIM_GetChannelState(const TIM_HandleTypeDef *htim, uint32_t Channel);
```

## Parameters
- `htim`: TIM handle
- `Channel`: TIM Channel This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 TIM_CHANNEL_2: TIM Channel 2 TIM_CHANNEL_3: TIM Channel 3 TIM_CHANNEL_4: TIM Channel 4 TIM_CHANNEL_5: TIM Channel 5 TIM_CHANNEL_6: TIM Channel 6

## Returns
TIM Channel state

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
