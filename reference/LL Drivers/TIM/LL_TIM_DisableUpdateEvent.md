---
tags: [reference, function, ll, module-tim]
status: stub
gen: 90cbc5e8d799
---
# LL_TIM_DisableUpdateEvent

**Disable update event generation.**

```c
void LL_TIM_DisableUpdateEvent(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_CR1.UDIS]] (`CR1` `UDIS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
