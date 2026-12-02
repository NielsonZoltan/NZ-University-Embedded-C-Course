---
tags: [reference, function, ll, module-tim]
status: stub
gen: db01dcfd066b
---
# LL_TIM_ClearFlag_CC3

**Clear the Capture/Compare 3 interrupt flag (CC3F).**

```c
void LL_TIM_ClearFlag_CC3(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC3IF]] (`SR` `CC3IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
