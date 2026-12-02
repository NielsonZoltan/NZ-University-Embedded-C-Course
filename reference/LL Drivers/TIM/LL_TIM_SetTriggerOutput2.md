---
tags: [reference, function, ll, module-tim]
status: stub
gen: c8b80824dce5
---
# LL_TIM_SetTriggerOutput2

**Set the trigger output 2 (TRGO2) used for ADC synchronization .**

```c
void LL_TIM_SetTriggerOutput2(TIM_TypeDef *TIMx, uint32_t ADCSynchronization);
```

## Parameters
- `TIMx`: Timer Instance
- `ADCSynchronization`: This parameter can be one of the following values: LL_TIM_TRGO2_RESET LL_TIM_TRGO2_ENABLE LL_TIM_TRGO2_UPDATE LL_TIM_TRGO2_CC1F LL_TIM_TRGO2_OC1 LL_TIM_TRGO2_OC2 LL_TIM_TRGO2_OC3 LL_TIM_TRGO2_OC4 LL_TIM_TRGO2_OC5 LL_TIM_TRGO2_OC6 LL_TIM_TRGO2_OC4_RISINGFALLING LL_TIM_TRGO2_OC6_RISINGFALLING LL_TIM_TRGO2_OC4_RISING_OC6_RISING LL_TIM_TRGO2_OC4_RISING_OC6_FALLING LL_TIM_TRGO2_OC5_RISING_OC6_RISING LL_TIM_TRGO2_OC5_RISING_OC6_FALLING

## Returns
None

## Notes from ST
- Macro IS_TIM_TRGO2_INSTANCE(TIMx) can be used to check whether or not a timer instance can be used for ADC synchronization.

## Registers it touches
- [[TIM1_CR2]] (`CR2` `MMS2`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
