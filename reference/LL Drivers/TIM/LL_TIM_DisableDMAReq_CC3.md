---
tags: [reference, function, ll, module-tim]
status: stub
gen: 81f5b277ebeb
---
# LL_TIM_DisableDMAReq_CC3

**Disable capture/compare 3 DMA request (CC3DE).**

```c
void LL_TIM_DisableDMAReq_CC3(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC3DE]] (`DIER` `CC3DE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
