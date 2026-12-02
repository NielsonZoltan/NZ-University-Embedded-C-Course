---
tags: [reference, function, ll, module-tim]
status: stub
gen: 5bcd96fba289
---
# LL_TIM_IsEnabledIT_CC1

**Indicates whether the capture/compare 1 interrupt (CC1IE) is enabled.**

```c
uint32_t LL_TIM_IsEnabledIT_CC1(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_DIER.CC1IE]] (`DIER` `CC1IE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
