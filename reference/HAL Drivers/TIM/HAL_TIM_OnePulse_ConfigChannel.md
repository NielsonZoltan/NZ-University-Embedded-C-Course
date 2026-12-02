---
tags: [reference, function, hal, module-tim]
status: stub
gen: 90858fd4146a
---
# HAL_TIM_OnePulse_ConfigChannel

**Initializes the TIM One Pulse Channels according to the specified parameters in the TIM_OnePulse_InitTypeDef.**

```c
HAL_StatusTypeDef HAL_TIM_OnePulse_ConfigChannel(TIM_HandleTypeDef *htim, TIM_OnePulse_InitTypeDef *sConfig, uint32_t OutputChannel, uint32_t InputChannel);
```

## Parameters
- `htim`: TIM One Pulse handle
- `sConfig`: TIM One Pulse configuration structure
- `OutputChannel`: TIM output channel to configure This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected
- `InputChannel`: TIM input Channel to configure This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected

## Returns
HAL status

## Notes from ST
- To output a waveform with a minimum delay user can enable the fast mode by calling the @ref __HAL_TIM_ENABLE_OCxFAST macro. Then CCx output is forced in response to the edge detection on TIx input, without taking in account the comparison.

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
