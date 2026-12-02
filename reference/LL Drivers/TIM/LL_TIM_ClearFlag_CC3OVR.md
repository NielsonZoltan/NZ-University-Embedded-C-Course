---
tags: [reference, function, ll, module-tim]
status: stub
gen: 50a7b0e00b4a
---
# LL_TIM_ClearFlag_CC3OVR

**Clear the Capture/Compare 3 over-capture interrupt flag (CC3OF).**

```c
void LL_TIM_ClearFlag_CC3OVR(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC3OF]] (`SR` `CC3OF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
