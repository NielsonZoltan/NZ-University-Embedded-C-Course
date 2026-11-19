---
tags: [reference, function, hal, module-tim]
status: stub
gen: 49acd26c2ea5
---
# HAL_TIMEx_OnePulseN_Start_IT

**Starts the TIM One Pulse signal generation in interrupt mode on the complementary channel.**

```c
HAL_StatusTypeDef HAL_TIMEx_OnePulseN_Start_IT(TIM_HandleTypeDef *htim, uint32_t OutputChannel);
```

## Parameters
- `htim`: TIM One Pulse handle
- `OutputChannel`: pulse output channel to enable This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected

## Returns
HAL status

## Notes from ST
- OutputChannel must match the pulse output channel chosen when calling

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim_ex.c`
