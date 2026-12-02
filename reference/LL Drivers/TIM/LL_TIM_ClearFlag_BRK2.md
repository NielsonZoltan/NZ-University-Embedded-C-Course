---
tags: [reference, function, ll, module-tim]
status: stub
gen: fb3d2ad81d40
---
# LL_TIM_ClearFlag_BRK2

**Clear the break 2 interrupt flag (B2IF).**

```c
void LL_TIM_ClearFlag_BRK2(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR]] (`SR` `B2IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
