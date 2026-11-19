---
tags: [reference, function, ll, module-tim]
status: stub
gen: 2775509df6f1
---
# LL_TIM_ClearFlag_CC4OVR

**Clear the Capture/Compare 4 over-capture interrupt flag (CC4OF).**

```c
void LL_TIM_ClearFlag_CC4OVR(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC4OF]] (`SR` `CC4OF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
