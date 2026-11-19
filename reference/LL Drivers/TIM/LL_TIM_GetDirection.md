---
tags: [reference, function, ll, module-tim]
status: stub
gen: cbaee29af297
---
# LL_TIM_GetDirection

**Get the current direction of the counter**

```c
uint32_t LL_TIM_GetDirection(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[TIM1_CR1.DIR]] (`CR1` `DIR`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
