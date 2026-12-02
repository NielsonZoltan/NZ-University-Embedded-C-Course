---
tags: [reference, function, ll, module-tim]
status: stub
gen: ce930e1c3444
---
# LL_TIM_IC_SetPolarity

**Set the input channel polarity.**

```c
void LL_TIM_IC_SetPolarity(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t ICPolarity);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4
- `ICPolarity`: This parameter can be one of the following values: LL_TIM_IC_POLARITY_RISING LL_TIM_IC_POLARITY_FALLING LL_TIM_IC_POLARITY_BOTHEDGE

## Returns
None

## Registers it touches
- [[TIM1_CCER.CC4NP]] (`CCER` `CC4NP`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
