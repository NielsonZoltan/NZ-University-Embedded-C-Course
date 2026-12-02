---
tags: [reference, function, ll, module-tim]
status: stub
gen: 9cac3f636f06
---
# LL_TIM_CC_SetUpdate

**Set the updated source of the capture/compare control bits (CCxE, CCxNE and OCxM).**

```c
void LL_TIM_CC_SetUpdate(TIM_TypeDef *TIMx, uint32_t CCUpdateSource);
```

## Parameters
- `TIMx`: Timer instance
- `CCUpdateSource`: This parameter can be one of the following values: LL_TIM_CCUPDATESOURCE_COMG_ONLY LL_TIM_CCUPDATESOURCE_COMG_AND_TRGI

## Returns
None

## Notes from ST
- Macro IS_TIM_COMMUTATION_EVENT_INSTANCE(TIMx) can be used to check whether or not a timer instance is able to generate a commutation event.

## Registers it touches
- [[TIM1_CR2.CCUS]] (`CR2` `CCUS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
