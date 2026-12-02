---
tags: [reference, function, ll, module-tim]
status: stub
gen: fafb1aa1d723
---
# LL_TIM_EnableUpdateEvent

**Enable update event generation.**

```c
void LL_TIM_EnableUpdateEvent(TIM_TypeDef *TIMx);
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
