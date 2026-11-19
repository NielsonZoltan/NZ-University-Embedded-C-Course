---
tags: [reference, function, ll, module-tim]
status: stub
gen: 51216b6e9afe
---
# LL_TIM_OC_GetCompareCH5

**Get compare value (TIMx_CCR5) set for output channel 5.**

```c
uint32_t LL_TIM_OC_GetCompareCH5(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
CompareValue (between Min_Data=0 and Max_Data=65535)

## Notes from ST
- Macro IS_TIM_CC5_INSTANCE(TIMx) can be used to check whether or not output channel 5 is supported by a timer instance.

## Registers it touches
- [[TIM1_CCR5.CCR5]] (`CCR5` `CCR5`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
