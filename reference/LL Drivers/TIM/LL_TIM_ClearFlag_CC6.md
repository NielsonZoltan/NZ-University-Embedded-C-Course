---
tags: [reference, function, ll, module-tim]
status: stub
gen: 949609599f76
---
# LL_TIM_ClearFlag_CC6

**Clear the Capture/Compare 6 interrupt flag (CC6F).**

```c
void LL_TIM_ClearFlag_CC6(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC6IF]] (`SR` `CC6IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
