---
tags: [reference, function, ll, module-tim]
status: stub
gen: 470f381e6ec9
---
# LL_TIM_DisableDMAReq_CC4

**Disable capture/compare 4 DMA request (CC4DE).**

```c
void LL_TIM_DisableDMAReq_CC4(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.CC4DE]] (`DIER` `CC4DE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
