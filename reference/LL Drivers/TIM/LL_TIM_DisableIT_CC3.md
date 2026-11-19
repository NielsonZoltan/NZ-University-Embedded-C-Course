---
tags: [reference, function, ll, module-tim]
status: stub
gen: 8d5d3c67f4fe
---
# LL_TIM_DisableIT_CC3

**Disable capture/compare 3 interrupt (CC3IE).**

```c
void LL_TIM_DisableIT_CC3(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC3IE]] (`DIER` `CC3IE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
