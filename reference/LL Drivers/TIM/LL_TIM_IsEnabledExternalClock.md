---
tags: [reference, function, ll, module-tim]
status: stub
gen: d01819785645
---
# LL_TIM_IsEnabledExternalClock

**Indicate whether external clock mode 2 is enabled.**

```c
uint32_t LL_TIM_IsEnabledExternalClock(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_TIM_CLOCKSOURCE_ETRMODE2_INSTANCE(TIMx) can be used to check whether or not a timer instance supports external clock mode2.

## Registers it touches
- [[TIM1_SMCR.ECE]] (`SMCR` `ECE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
