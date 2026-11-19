---
tags: [reference, function, ll, module-tim]
status: stub
gen: 24f72ea2a801
---
# LL_TIM_CC_IsEnabledPreload

**Indicates whether the capture/compare control bits (CCxE, CCxNE and OCxM) preload is enabled.**

```c
uint32_t LL_TIM_CC_IsEnabledPreload(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_CR2.CCPC]] (`CR2` `CCPC`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
