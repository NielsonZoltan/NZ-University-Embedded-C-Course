---
tags: [reference, function, ll, module-tim]
status: stub
gen: 3d2a6291fc1f
---
# LL_TIM_ClearFlag_CC4

**Clear the Capture/Compare 4 interrupt flag (CC4F).**

```c
void LL_TIM_ClearFlag_CC4(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC4IF]] (`SR` `CC4IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
