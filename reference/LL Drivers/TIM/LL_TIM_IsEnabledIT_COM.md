---
tags: [reference, function, ll, module-tim]
status: stub
gen: 020802097067
---
# LL_TIM_IsEnabledIT_COM

**Indicates whether the commutation interrupt (COMIE) is enabled.**

```c
uint32_t LL_TIM_IsEnabledIT_COM(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[TIM1_DIER.COMIE]] (`DIER` `COMIE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
