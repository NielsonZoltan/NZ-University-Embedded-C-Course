---
tags: [reference, function, ll, module-tim]
status: stub
gen: f7afdd270027
---
# LL_TIM_DisableIT_CC2

**Disable capture/compare 2 interrupt (CC2IE).**

```c
void LL_TIM_DisableIT_CC2(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC2IE]] (`DIER` `CC2IE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
