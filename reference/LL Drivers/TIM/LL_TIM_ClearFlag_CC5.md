---
tags: [reference, function, ll, module-tim]
status: stub
gen: 01fca5fbe6c6
---
# LL_TIM_ClearFlag_CC5

**Clear the Capture/Compare 5 interrupt flag (CC5F).**

```c
void LL_TIM_ClearFlag_CC5(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.CC5IF]] (`SR` `CC5IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
