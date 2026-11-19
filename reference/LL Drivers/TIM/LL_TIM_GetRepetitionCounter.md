---
tags: [reference, function, ll, module-tim]
status: stub
gen: 30948f648896
---
# LL_TIM_GetRepetitionCounter

**Get the repetition counter value.**

```c
uint32_t LL_TIM_GetRepetitionCounter(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
Repetition counter value

## Notes from ST
- Macro IS_TIM_REPETITION_COUNTER_INSTANCE(TIMx) can be used to check whether or not a timer instance supports a repetition counter.

## Registers it touches
- [[TIM1_RCR.REP]] (`RCR` `REP`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
