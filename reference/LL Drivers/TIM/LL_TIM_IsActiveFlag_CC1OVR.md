---
tags: [reference, function, ll, module-tim]
status: stub
gen: d4d81f59fb64
---
# LL_TIM_IsActiveFlag_CC1OVR

**Indicate whether Capture/Compare 1 over-capture interrupt flag (CC1OF) is set (Capture/Compare 1 interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_CC1OVR(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.CC1OF]] (`SR` `CC1OF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
