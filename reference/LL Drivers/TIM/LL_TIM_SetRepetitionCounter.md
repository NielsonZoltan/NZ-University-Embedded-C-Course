---
tags: [reference, function, ll, module-tim]
status: stub
gen: bbf565b609ad
---
# LL_TIM_SetRepetitionCounter

**Set the repetition counter value.**

```c
void LL_TIM_SetRepetitionCounter(TIM_TypeDef *TIMx, uint32_t RepetitionCounter);
```

## Parameters
- `TIMx`: Timer instance
- `RepetitionCounter`: between Min_Data=0 and Max_Data=255 or 65535 for advanced timer.

## Returns
None

## Notes from ST
- For advanced timer instances RepetitionCounter can be up to 65535.
- Macro IS_TIM_REPETITION_COUNTER_INSTANCE(TIMx) can be used to check whether or not a timer instance supports a repetition counter.

## Registers it touches
- [[TIM1_RCR.REP]] (`RCR` `REP`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
