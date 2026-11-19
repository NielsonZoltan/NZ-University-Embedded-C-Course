---
tags: [reference, function, ll, module-tim]
status: stub
gen: ac441a5f01fb
---
# LL_TIM_DisableDMAReq_CC1

**Disable capture/compare 1 DMA request (CC1DE).**

```c
void LL_TIM_DisableDMAReq_CC1(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC1DE]] (`DIER` `CC1DE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
