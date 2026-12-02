---
tags: [reference, function, ll, module-tim]
status: stub
gen: ff5db4f13eda
---
# LL_TIM_EnableIT_CC1

**Enable capture/compare 1 interrupt (CC1IE).**

```c
void LL_TIM_EnableIT_CC1(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC1IE]] (`DIER` `CC1IE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
