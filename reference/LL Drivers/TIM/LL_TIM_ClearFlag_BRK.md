---
tags: [reference, function, ll, module-tim]
status: stub
gen: 257828a09176
---
# LL_TIM_ClearFlag_BRK

**Clear the break interrupt flag (BIF).**

```c
void LL_TIM_ClearFlag_BRK(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.BIF]] (`SR` `BIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
