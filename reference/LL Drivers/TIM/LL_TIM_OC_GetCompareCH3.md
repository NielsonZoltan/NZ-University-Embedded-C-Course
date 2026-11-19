---
tags: [reference, function, ll, module-tim]
status: stub
gen: f4d397f0ca74
---
# LL_TIM_OC_GetCompareCH3

**Get compare value (TIMx_CCR3) set for output channel 3.**

```c
uint32_t LL_TIM_OC_GetCompareCH3(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
CompareValue (between Min_Data=0 and Max_Data=65535)

## Notes from ST
- In 32-bit timer implementations returned compare value can be between 0x00000000 and 0xFFFFFFFF.
- Macro IS_TIM_32B_COUNTER_INSTANCE(TIMx) can be used to check whether or not a timer instance supports a 32 bits counter.
- Macro IS_TIM_CC3_INSTANCE(TIMx) can be used to check whether or not output channel 3 is supported by a timer instance.

## Registers it touches
- [[TIM1_CCR3.CCR3]] (`CCR3` `CCR3`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
