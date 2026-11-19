---
tags: [reference, function, ll, module-tim]
status: stub
gen: ae5bc6750ae9
---
# LL_TIM_SetCH5CombinedChannels

**Select on which reference signal the OC5REF is combined to.**

```c
void LL_TIM_SetCH5CombinedChannels(TIM_TypeDef *TIMx, uint32_t GroupCH5);
```

## Parameters
- `TIMx`: Timer instance
- `GroupCH5`: This parameter can be a combination of the following values: LL_TIM_GROUPCH5_NONE LL_TIM_GROUPCH5_OC1REFC LL_TIM_GROUPCH5_OC2REFC LL_TIM_GROUPCH5_OC3REFC

## Returns
None

## Notes from ST
- Macro IS_TIM_COMBINED3PHASEPWM_INSTANCE(TIMx) can be used to check whether or not a timer instance supports the combined 3-phase PWM mode.

## Registers it touches
- [[TIM1_CCR5.GC5C1]] (`CCR5` `GC5C1`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
