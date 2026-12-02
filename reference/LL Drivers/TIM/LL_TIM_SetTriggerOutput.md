---
tags: [reference, function, ll, module-tim]
status: stub
gen: ee978531c33d
---
# LL_TIM_SetTriggerOutput

**Set the trigger output (TRGO) used for timer synchronization .**

```c
void LL_TIM_SetTriggerOutput(TIM_TypeDef *TIMx, uint32_t TimerSynchronization);
```

## Parameters
- `TIMx`: Timer instance
- `TimerSynchronization`: This parameter can be one of the following values: LL_TIM_TRGO_RESET LL_TIM_TRGO_ENABLE LL_TIM_TRGO_UPDATE LL_TIM_TRGO_CC1IF LL_TIM_TRGO_OC1REF LL_TIM_TRGO_OC2REF LL_TIM_TRGO_OC3REF LL_TIM_TRGO_OC4REF

## Returns
None

## Notes from ST
- Macro IS_TIM_MASTER_INSTANCE(TIMx) can be used to check whether or not a timer instance can operate as a master timer.

## Registers it touches
- [[TIM1_CR2.MMS]] (`CR2` `MMS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
