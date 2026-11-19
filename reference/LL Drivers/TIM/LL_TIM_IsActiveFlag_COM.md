---
tags: [reference, function, ll, module-tim]
status: stub
gen: 097b9ada3b47
---
# LL_TIM_IsActiveFlag_COM

**Indicate whether commutation interrupt flag (COMIF) is set (commutation interrupt is pending).**

```c
uint32_t LL_TIM_IsActiveFlag_COM(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_SR.COMIF]] (`SR` `COMIF`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
