---
tags: [reference, function, ll, module-tim]
status: stub
gen: 9448ac711770
---
# LL_TIM_IsEnabledDMAReq_CC2

**Indicates whether the capture/compare 2 DMA request (CC2DE) is enabled.**

```c
uint32_t LL_TIM_IsEnabledDMAReq_CC2(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_DIER.CC2DE]] (`DIER` `CC2DE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
