---
tags: [reference, function, ll, module-tim]
status: stub
gen: fcacb91997e9
---
# LL_TIM_DisableDMAReq_COM

**Disable commutation DMA request (COMDE).**

```c
void LL_TIM_DisableDMAReq_COM(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_DIER.COMDE]] (`DIER` `COMDE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
