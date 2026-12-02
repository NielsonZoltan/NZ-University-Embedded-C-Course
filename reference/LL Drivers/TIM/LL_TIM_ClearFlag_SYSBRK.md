---
tags: [reference, function, ll, module-tim]
status: stub
gen: 8a7e168fd485
---
# LL_TIM_ClearFlag_SYSBRK

**Clear the system break interrupt flag (SBIF).**

```c
void LL_TIM_ClearFlag_SYSBRK(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_SR.SBIF]] (`SR` `SBIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
