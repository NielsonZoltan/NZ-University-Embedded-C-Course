---
tags: [reference, function, ll, module-tim]
status: stub
gen: 8fee6fc736cf
---
# LL_TIM_SetClockDivision

**Set the division ratio between the timer clock and the sampling clock used by the dead-time generators (when supported) and the digital filters.**

```c
void LL_TIM_SetClockDivision(TIM_TypeDef *TIMx, uint32_t ClockDivision);
```

## Parameters
- `TIMx`: Timer instance
- `ClockDivision`: This parameter can be one of the following values: LL_TIM_CLOCKDIVISION_DIV1 LL_TIM_CLOCKDIVISION_DIV2 LL_TIM_CLOCKDIVISION_DIV4

## Returns
None

## Notes from ST
- Macro IS_TIM_CLOCK_DIVISION_INSTANCE(TIMx) can be used to check whether or not the clock division feature is supported by the timer instance.

## Registers it touches
- [[TIM1_CR1.CKD]] (`CR1` `CKD`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
