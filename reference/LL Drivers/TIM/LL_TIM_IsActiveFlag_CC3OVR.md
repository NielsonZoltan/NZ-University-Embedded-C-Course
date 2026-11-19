---
tags: [reference, function, ll, module-tim]
status: stub
gen: 9087b03bcb0f
---
# LL_TIM_IsActiveFlag_CC3OVR

**Indicate whether Capture/Compare 3 over-capture interrupt flag (CC3OF) is set (Capture/Compare 3 over-capture interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_CC3OVR(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.CC3OF]] (`SR` `CC3OF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
