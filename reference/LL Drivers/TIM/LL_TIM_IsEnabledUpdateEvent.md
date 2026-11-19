---
tags: [reference, function, ll, module-tim]
status: stub
gen: 385dd250ed99
---
# LL_TIM_IsEnabledUpdateEvent

**Indicates whether update event generation is enabled.**

```c
uint32_t LL_TIM_IsEnabledUpdateEvent(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
Inverted state of bit (0 or 1).

## Registers it touches
- [[TIM1_CR1.UDIS]] (`CR1` `UDIS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
