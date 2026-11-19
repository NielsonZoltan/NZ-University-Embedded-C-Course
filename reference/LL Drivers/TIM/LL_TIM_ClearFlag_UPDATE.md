---
tags: [reference, function, ll, module-tim]
status: stub
gen: 95fde63e1b36
---
# LL_TIM_ClearFlag_UPDATE

**Clear the update interrupt flag (UIF).**

```c
void LL_TIM_ClearFlag_UPDATE(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.UIF]] (`SR` `UIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
