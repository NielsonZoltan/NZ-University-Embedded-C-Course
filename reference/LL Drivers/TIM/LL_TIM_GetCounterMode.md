---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1effcebebb33
---
# LL_TIM_GetCounterMode

**Get actual counter mode.**

```c
uint32_t LL_TIM_GetCounterMode(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_TIM_COUNTER_MODE_SELECT_INSTANCE(TIMx) can be used to check whether or not the counter mode selection feature is supported by a timer instance.

## Registers it touches
- [[TIM1_CR1.CMS]] (`CR1` `CMS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
