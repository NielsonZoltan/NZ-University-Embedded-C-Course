---
tags: [reference, function, ll, module-tim]
status: stub
gen: 8a1201c5419b
---
# LL_TIM_DisableExternalClock

**Disable external clock mode 2.**

```c
void LL_TIM_DisableExternalClock(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- Macro IS_TIM_CLOCKSOURCE_ETRMODE2_INSTANCE(TIMx) can be used to check whether or not a timer instance supports external clock mode2.

## Registers it touches
- [[TIM1_SMCR.ECE]] (`SMCR` `ECE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
