---
tags: [reference, function, ll, module-tim]
status: stub
gen: 81293b0199de
---
# LL_TIM_IC_GetPolarity

**Get the current input channel polarity.**

```c
uint32_t LL_TIM_IC_GetPolarity(const TIM_TypeDef *TIMx, uint32_t Channel);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[TIM1_CCER.CC4NP]] (`CCER` `CC4NP`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
