---
tags: [reference, function, ll, module-tim]
status: stub
gen: 80c736ef757c
---
# LL_TIM_DisableIT_UPDATE

**Disable update interrupt (UIE).**

```c
void LL_TIM_DisableIT_UPDATE(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.UIE]] (`DIER` `UIE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
