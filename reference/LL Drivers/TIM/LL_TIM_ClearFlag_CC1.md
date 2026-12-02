---
tags: [reference, function, ll, module-tim]
status: stub
gen: becf7e6fcab2
---
# LL_TIM_ClearFlag_CC1

**Clear the Capture/Compare 1 interrupt flag (CC1F).**

```c
void LL_TIM_ClearFlag_CC1(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC1IF]] (`SR` `CC1IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
