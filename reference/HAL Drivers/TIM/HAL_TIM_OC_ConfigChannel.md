---
tags: [reference, function, hal, module-tim]
status: stub
gen: 4d395efbf6da
---
# HAL_TIM_OC_ConfigChannel

**Initializes the TIM Output Compare Channels according to the specified parameters in the TIM_OC_InitTypeDef.**

```c
HAL_StatusTypeDef HAL_TIM_OC_ConfigChannel(TIM_HandleTypeDef *htim, const TIM_OC_InitTypeDef *sConfig, uint32_t Channel);
```

## Parameters
- `htim`: TIM Output Compare handle
- `sConfig`: TIM Output Compare configuration structure
- `Channel`: TIM Channels to configure This parameter can be one of the following values: TIM_CHANNEL_1: TIM Channel 1 selected TIM_CHANNEL_2: TIM Channel 2 selected TIM_CHANNEL_3: TIM Channel 3 selected TIM_CHANNEL_4: TIM Channel 4 selected TIM_CHANNEL_5: TIM Channel 5 selected TIM_CHANNEL_6: TIM Channel 6 selected

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
