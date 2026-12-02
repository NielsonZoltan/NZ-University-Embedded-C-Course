---
tags: [reference, function, ll, module-tim]
status: stub
gen: 909319c32b20
---
# LL_TIM_IsEnabledARRPreload

**Indicates whether auto-reload (ARR) preload is enabled.**

```c
uint32_t LL_TIM_IsEnabledARRPreload(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_CR1.ARPE]] (`CR1` `ARPE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
