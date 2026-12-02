---
tags: [reference, function, ll, module-tim]
status: stub
gen: f4e36a7c8357
---
# LL_TIM_DisableCounter

**Disable timer counter.**

```c
void LL_TIM_DisableCounter(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_CR1.CEN]] (`CR1` `CEN`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
