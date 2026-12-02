---
tags: [reference, function, ll, module-tim]
status: stub
gen: 22e9e2290318
---
# LL_TIM_IsActiveFlag_CC6

**Indicate whether Capture/Compare 6 interrupt flag (CC6F) is set (Capture/Compare 6 interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_CC6(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.CC6IF]] (`SR` `CC6IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
