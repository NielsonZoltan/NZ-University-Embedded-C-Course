---
tags: [reference, function, ll, module-tim]
status: stub
gen: 98d369861715
---
# LL_TIM_EnableExternalClock

**Enable external clock mode 2.**

```c
void LL_TIM_EnableExternalClock(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- When external clock mode 2 is enabled the counter is clocked by any active edge on the ETRF signal.
- Macro IS_TIM_CLOCKSOURCE_ETRMODE2_INSTANCE(TIMx) can be used to check whether or not a timer instance supports external clock mode2.

## Registers it touches
- [[TIM1_SMCR.ECE]] (`SMCR` `ECE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
