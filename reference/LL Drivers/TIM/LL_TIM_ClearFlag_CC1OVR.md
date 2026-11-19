---
tags: [reference, function, ll, module-tim]
status: stub
gen: b95b3fbe36f6
---
# LL_TIM_ClearFlag_CC1OVR

**Clear the Capture/Compare 1 over-capture interrupt flag (CC1OF).**

```c
void LL_TIM_ClearFlag_CC1OVR(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC1OF]] (`SR` `CC1OF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
