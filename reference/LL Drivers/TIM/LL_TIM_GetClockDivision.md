---
tags: [reference, function, ll, module-tim]
status: stub
gen: 4bd154f8d40c
---
# LL_TIM_GetClockDivision

**Get the actual division ratio between the timer clock and the sampling clock used by the dead-time generators (when supported) and the digital filters.**

```c
uint32_t LL_TIM_GetClockDivision(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_TIM_CLOCK_DIVISION_INSTANCE(TIMx) can be used to check whether or not the clock division feature is supported by the timer instance.

## Registers it touches
- [[TIM1_CR1.CKD]] (`CR1` `CKD`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
