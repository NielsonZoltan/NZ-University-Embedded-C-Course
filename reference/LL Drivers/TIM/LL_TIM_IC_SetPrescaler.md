---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1f8ca14835fb
---
# LL_TIM_IC_SetPrescaler

**Set the prescaler of input channel.**

```c
void LL_TIM_IC_SetPrescaler(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t ICPrescaler);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4
- `ICPrescaler`: This parameter can be one of the following values: LL_TIM_ICPSC_DIV1 LL_TIM_ICPSC_DIV2 LL_TIM_ICPSC_DIV4 LL_TIM_ICPSC_DIV8

## Returns
None

## Registers it touches
- `CCMR2` `IC4PSC`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
