---
tags: [reference, function, ll, module-tim]
status: stub
gen: 65e0eb8a9b23
---
# LL_TIM_IsEnabledIT_BRK

**Indicates whether the break interrupt (BIE) is enabled.**

```c
uint32_t LL_TIM_IsEnabledIT_BRK(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_DIER.BIE]] (`DIER` `BIE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
