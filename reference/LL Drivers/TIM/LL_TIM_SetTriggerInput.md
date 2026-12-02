---
tags: [reference, function, ll, module-tim]
status: stub
gen: 15e3710b88ca
---
# LL_TIM_SetTriggerInput

**Set the selects the trigger input to be used to synchronize the counter.**

```c
void LL_TIM_SetTriggerInput(TIM_TypeDef *TIMx, uint32_t TriggerInput);
```

## Parameters
- `TIMx`: Timer instance
- `TriggerInput`: This parameter can be one of the following values: LL_TIM_TS_ITR0 LL_TIM_TS_ITR1 LL_TIM_TS_ITR2 LL_TIM_TS_ITR3 LL_TIM_TS_TI1F_ED LL_TIM_TS_TI1FP1 LL_TIM_TS_TI2FP2 LL_TIM_TS_ETRF

## Returns
None

## Notes from ST
- Macro IS_TIM_SLAVE_INSTANCE(TIMx) can be used to check whether or not a timer instance can operate as a slave timer.

## Registers it touches
- [[TIM1_SMCR.TS]] (`SMCR` `TS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
