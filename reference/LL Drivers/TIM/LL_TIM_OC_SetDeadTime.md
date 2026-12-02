---
tags: [reference, function, ll, module-tim]
status: stub
gen: 430e22c8bfb5
---
# LL_TIM_OC_SetDeadTime

**Set the dead-time delay (delay inserted between the rising edge of the OCxREF signal and the rising edge of the Ocx and OCxN signals).**

```c
void LL_TIM_OC_SetDeadTime(TIM_TypeDef *TIMx, uint32_t DeadTime);
```

## Parameters
- `TIMx`: Timer instance
- `DeadTime`: between Min_Data=0 and Max_Data=255

## Returns
None

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not dead-time insertion feature is supported by a timer instance.
- Helper macro @ref __LL_TIM_CALC_DEADTIME can be used to calculate the DeadTime parameter

## Registers it touches
- [[TIM1_BDTR.DTG]] (`BDTR` `DTG`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
