---
tags: [reference, function, ll, module-tim]
status: stub
gen: 00b052c2edb6
---
# LL_TIM_EnableIT_CC4

**Enable capture/compare 4 interrupt (CC4IE).**

```c
void LL_TIM_EnableIT_CC4(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC4IE]] (`DIER` `CC4IE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
