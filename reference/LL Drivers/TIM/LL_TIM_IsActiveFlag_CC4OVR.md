---
tags: [reference, function, ll, module-tim]
status: stub
gen: 6291fa1e0f59
---
# LL_TIM_IsActiveFlag_CC4OVR

**Indicate whether Capture/Compare 4 over-capture interrupt flag (CC4OF) is set (Capture/Compare 4 over-capture interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_CC4OVR(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.CC4OF]] (`SR` `CC4OF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
