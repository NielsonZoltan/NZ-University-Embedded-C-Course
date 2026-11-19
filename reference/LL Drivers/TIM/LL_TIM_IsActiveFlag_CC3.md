---
tags: [reference, function, ll, module-tim]
status: stub
gen: f7f8fe6a2729
---
# LL_TIM_IsActiveFlag_CC3

**Indicate whether Capture/Compare 3 interrupt flag (CC3F) is set (Capture/Compare 3 interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_CC3(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.CC3IF]] (`SR` `CC3IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
