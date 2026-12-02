---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1f146e4f2a7f
---
# LL_TIM_OC_ConfigOutput

**Configure an output channel.**

```c
void LL_TIM_OC_ConfigOutput(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t Configuration);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6
- `Configuration`: This parameter must be a combination of all the following values: LL_TIM_OCPOLARITY_HIGH or LL_TIM_OCPOLARITY_LOW LL_TIM_OCIDLESTATE_LOW or LL_TIM_OCIDLESTATE_HIGH

## Returns
None

## Registers it touches
- [[TIM1_CR2]] (`CR2` `OIS6`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
