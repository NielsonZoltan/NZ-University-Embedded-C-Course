---
tags: [reference, function, hal, module-tim]
status: stub
gen: 3b5aefd212f0
---
# HAL_TIM_IC_ConfigChannel

**Initializes the TIM Input Capture Channels according to the specified parameters in the TIM_IC_InitTypeDef.**

```c
HAL_StatusTypeDef HAL_TIM_IC_ConfigChannel(TIM_HandleTypeDef *htim, const TIM_IC_InitTypeDef *sConfig, uint32_t Channel);
```

## Parameters
- `htim`: TIM IC handle
- `sConfig`: TIM Input Capture configuration structure
- `Channel`: TIM Channel to configure This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected TIM_CHANNEL_3: TIM Channel 3 selected TIM_CHANNEL_4: TIM Channel 4 selected

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
