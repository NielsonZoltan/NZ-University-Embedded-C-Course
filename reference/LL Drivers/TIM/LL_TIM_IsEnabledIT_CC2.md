---
tags: [reference, function, ll, module-tim]
status: stub
gen: 4f55fb72d8f3
---
# LL_TIM_IsEnabledIT_CC2

**Indicates whether the capture/compare 2 interrupt (CC2IE) is enabled.**

```c
uint32_t LL_TIM_IsEnabledIT_CC2(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_DIER.CC2IE]] (`DIER` `CC2IE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
