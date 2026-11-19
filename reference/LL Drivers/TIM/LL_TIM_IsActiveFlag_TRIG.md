---
tags: [reference, function, ll, module-tim]
status: stub
gen: cfe2dd89608b
---
# LL_TIM_IsActiveFlag_TRIG

**Indicate whether trigger interrupt flag (TIF) is set (trigger interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_TRIG(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.TIF]] (`SR` `TIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
