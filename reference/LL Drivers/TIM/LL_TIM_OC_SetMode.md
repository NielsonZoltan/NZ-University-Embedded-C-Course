---
tags: [reference, function, ll, module-tim]
status: stub
gen: b02b91770b93
---
# LL_TIM_OC_SetMode

**Define the behavior of the output reference signal OCxREF from which OCx and OCxN (when relevant) are derived.**

```c
void LL_TIM_OC_SetMode(TIM_TypeDef *TIMx, uint32_t Channel, uint32_t Mode);
```

## Parameters
- `TIMx`: Timer instance
- `Channel`: This parameter can be one of the following values: LL_TIM_CHANNEL_CH1 LL_TIM_CHANNEL_CH2 LL_TIM_CHANNEL_CH3 LL_TIM_CHANNEL_CH4 LL_TIM_CHANNEL_CH5 LL_TIM_CHANNEL_CH6
- `Mode`: This parameter can be one of the following values: LL_TIM_OCMODE_FROZEN LL_TIM_OCMODE_ACTIVE LL_TIM_OCMODE_INACTIVE LL_TIM_OCMODE_TOGGLE LL_TIM_OCMODE_FORCED_INACTIVE LL_TIM_OCMODE_FORCED_ACTIVE LL_TIM_OCMODE_PWM1 LL_TIM_OCMODE_PWM2 LL_TIM_OCMODE_RETRIG_OPM1 LL_TIM_OCMODE_RETRIG_OPM2 LL_TIM_OCMODE_COMBINED_PWM1 LL_TIM_OCMODE_COMBINED_PWM2 LL_TIM_OCMODE_ASYMMETRIC_PWM1 LL_TIM_OCMODE_ASYMMETRIC_PWM2

## Returns
None

## Registers it touches
- `CCMR3` `OC6M`

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
