---
tags: [reference, function, ll, module-tim]
status: stub
gen: 5bc88db36e3c
---
# LL_TIM_OC_SetCompareCH3

**Set compare value for output channel 3 (TIMx_CCR3).**

```c
void LL_TIM_OC_SetCompareCH3(TIM_TypeDef *TIMx, uint32_t CompareValue);
```

## Parameters
- `TIMx`: Timer instance
- `CompareValue`: between Min_Data=0 and Max_Data=65535

## Returns
None

## Notes from ST
- In 32-bit timer implementations compare value can be between 0x00000000 and 0xFFFFFFFF.
- Macro IS_TIM_32B_COUNTER_INSTANCE(TIMx) can be used to check whether or not a timer instance supports a 32 bits counter.
- Macro IS_TIM_CC3_INSTANCE(TIMx) can be used to check whether or not output channel is supported by a timer instance.

## Registers it touches
- [[TIM1_CCR3.CCR3]] (`CCR3` `CCR3`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
