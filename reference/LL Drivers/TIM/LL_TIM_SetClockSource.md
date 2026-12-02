---
tags: [reference, function, ll, module-tim]
status: stub
gen: 9681356815c6
---
# LL_TIM_SetClockSource

**Set the clock source of the counter clock.**

```c
void LL_TIM_SetClockSource(TIM_TypeDef *TIMx, uint32_t ClockSource);
```

## Parameters
- `TIMx`: Timer instance
- `ClockSource`: This parameter can be one of the following values: LL_TIM_CLOCKSOURCE_INTERNAL LL_TIM_CLOCKSOURCE_EXT_MODE1 LL_TIM_CLOCKSOURCE_EXT_MODE2

## Returns
None

## Notes from ST
- when selected clock source is external clock mode 1, the timer input the external clock is applied is selected by calling the @ref LL_TIM_SetTriggerInput() function. This timer input must be configured by calling the @ref LL_TIM_IC_Config() function.
- Macro IS_TIM_CLOCKSOURCE_ETRMODE1_INSTANCE(TIMx) can be used to check whether or not a timer instance supports external clock mode1.
- Macro IS_TIM_CLOCKSOURCE_ETRMODE2_INSTANCE(TIMx) can be used to check whether or not a timer instance supports external clock mode2.

## Registers it touches
- [[TIM1_SMCR.ECE]] (`SMCR` `ECE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
