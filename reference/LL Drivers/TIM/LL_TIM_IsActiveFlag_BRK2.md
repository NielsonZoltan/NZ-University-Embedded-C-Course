---
tags: [reference, function, ll, module-tim]
status: stub
gen: ec020c46dc12
---
# LL_TIM_IsActiveFlag_BRK2

**Indicate whether break 2 interrupt flag (B2IF) is set (break 2 interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_BRK2(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR]] (`SR` `B2IF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
