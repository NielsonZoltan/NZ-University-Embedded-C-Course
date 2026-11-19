---
tags: [reference, function, ll, module-tim]
status: stub
gen: af9f17e45220
---
# LL_TIM_CC_EnablePreload

**Enable the capture/compare control bits (CCxE, CCxNE and OCxM) preload.**

```c
void LL_TIM_CC_EnablePreload(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- CCxE, CCxNE and OCxM bits are preloaded, after having been written, they are updated only when a commutation event (COM) occurs.
- Only on channels that have a complementary output.
- Macro IS_TIM_COMMUTATION_EVENT_INSTANCE(TIMx) can be used to check whether or not a timer instance is able to generate a commutation event.

## Registers it touches
- [[TIM1_CR2.CCPC]] (`CR2` `CCPC`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
