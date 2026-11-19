---
tags: [reference, function, ll, module-tim]
status: stub
gen: f154f0b647c1
---
# LL_TIM_SetETRSource

**Select the external trigger (ETR) input source.**

```c
void LL_TIM_SetETRSource(TIM_TypeDef *TIMx, uint32_t ETRSource);
```

## Parameters
- `TIMx`: Timer instance
- `ETRSource`: This parameter can be one of the following values: LL_TIM_ETRSOURCE_LEGACY LL_TIM_ETRSOURCE_COMP1 LL_TIM_ETRSOURCE_COMP2

## Returns
None

## Notes from ST
- Macro IS_TIM_ETRSEL_INSTANCE(TIMx) can be used to check whether or not a timer instance supports ETR source selection.

## Registers it touches
- [[TIM1_OR2.ETRSEL]] (`OR2` `ETRSEL`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
