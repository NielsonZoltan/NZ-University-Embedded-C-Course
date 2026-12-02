---
tags: [reference, function, ll, module-tim]
status: stub
gen: 87842beeb296
---
# LL_TIM_EnableUIFRemap

**Force a continuous copy of the update interrupt flag (UIF) into the timer counter register (bit 31).**

```c
void LL_TIM_EnableUIFRemap(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- This allows both the counter value and a potential roll-over condition signalled by the UIFCPY flag to be read in an atomic way.

## Registers it touches
- [[TIM1_CR1]] (`CR1` `UIFREMAP`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
