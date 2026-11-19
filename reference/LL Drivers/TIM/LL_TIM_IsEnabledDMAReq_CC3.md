---
tags: [reference, function, ll, module-tim]
status: stub
gen: 9da850de7dfb
---
# LL_TIM_IsEnabledDMAReq_CC3

**Indicates whether the capture/compare 3 DMA request (CC3DE) is enabled.**

```c
uint32_t LL_TIM_IsEnabledDMAReq_CC3(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_DIER.CC3DE]] (`DIER` `CC3DE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
