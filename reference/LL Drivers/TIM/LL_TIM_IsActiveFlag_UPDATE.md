---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1e140467a6cd
---
# LL_TIM_IsActiveFlag_UPDATE

**Indicate whether update interrupt flag (UIF) is set (update interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_UPDATE(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.UIF]] (`SR` `UIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
