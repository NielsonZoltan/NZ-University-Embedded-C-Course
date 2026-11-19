---
tags: [reference, function, ll, module-tim]
status: stub
gen: 4478ef809d50
---
# LL_TIM_SetCounterMode

**Set the timer counter counting mode.**

```c
void LL_TIM_SetCounterMode(TIM_TypeDef *TIMx, uint32_t CounterMode);
```

## Parameters
- `TIMx`: Timer instance
- `CounterMode`: This parameter can be one of the following values: LL_TIM_COUNTERMODE_UP LL_TIM_COUNTERMODE_DOWN LL_TIM_COUNTERMODE_CENTER_UP LL_TIM_COUNTERMODE_CENTER_DOWN LL_TIM_COUNTERMODE_CENTER_UP_DOWN

## Returns
None

## Notes from ST
- Macro IS_TIM_COUNTER_MODE_SELECT_INSTANCE(TIMx) can be used to check whether or not the counter mode selection feature is supported by a timer instance.
- Switching from Center Aligned counter mode to Edge counter mode (or reverse) requires a timer reset to avoid unexpected direction due to DIR bit readonly in center aligned mode.

## Registers it touches
- [[TIM1_CR1.CMS]] (`CR1` `CMS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
