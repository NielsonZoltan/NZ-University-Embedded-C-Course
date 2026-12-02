---
tags: [reference, function, ll, module-tim]
status: stub
gen: bc5d5f5f7b60
---
# LL_TIM_OC_SetPolarity

**Set the polarity of an output channel.**

```c
void LL_TIM_OC_SetPolarity(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t Polarity);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH1N LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH2N LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH3N LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6
- `Polarity`: This parameter can be one of the following values: LL_TIM_OCPOLARITY_HIGH LL_TIM_OCPOLARITY_LOW

## Returns
None

## Registers it touches
- [[TIM1_CCER.CC6P]] (`CCER` `CC6P`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
