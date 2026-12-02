---
tags: [reference, function, ll, module-tim]
status: stub
gen: 4da4beffe2a7
---
# LL_TIM_EnableARRPreload

**Enable auto-reload (ARR) preload.**

```c
void LL_TIM_EnableARRPreload(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Registers it touches
- [[TIM1_CR1.ARPE]] (`CR1` `ARPE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
