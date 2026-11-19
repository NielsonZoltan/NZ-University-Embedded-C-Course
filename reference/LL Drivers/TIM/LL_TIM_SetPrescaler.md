---
tags: [reference, function, ll, module-tim]
status: stub
gen: c7638dc69f8f
---
# LL_TIM_SetPrescaler

**Set the prescaler value.**

```c
void LL_TIM_SetPrescaler(TIM_TypeDef *TIMx, uint32_t Prescaler);
```

## Parameters
- `TIMx`: Timer instance
- `Prescaler`: between Min_Data=0 and Max_Data=65535

## Returns
None

## Notes from ST
- The counter clock frequency CK_CNT is equal to fCK_PSC / (PSC[15:0] + 1).
- The prescaler can be changed on the fly as this control register is buffered. The new prescaler ratio is taken into account at the next update event.
- Helper macro @ref __LL_TIM_CALC_PSC can be used to calculate the Prescaler parameter

## Registers it touches
- [[TIM1_PSC.PSC]] (`PSC` `PSC`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
