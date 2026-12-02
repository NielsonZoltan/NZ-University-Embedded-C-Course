---
tags: [reference, function, ll, module-tim]
status: stub
gen: 43c11019d538
---
# LL_TIM_CC_SetDMAReqTrigger

**Set the trigger of the capture/compare DMA request.**

```c
void LL_TIM_CC_SetDMAReqTrigger(TIM_TypeDef *TIMx, uint32_t DMAReqTrigger);
```

## Parameters
- `TIMx`: Timer instance
- `DMAReqTrigger`: This parameter can be one of the following values: LL_TIM_CCDMAREQUEST_CC LL_TIM_CCDMAREQUEST_UPDATE

## Returns
None

## Registers it touches
- [[TIM1_CR2.CCDS]] (`CR2` `CCDS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
