---
tags: [reference, function, ll, module-tim]
status: stub
gen: 0e4fe0864595
---
# LL_TIM_IsEnabledAllOutputs

**Indicates whether outputs are enabled.**

```c
uint32_t LL_TIM_IsEnabledAllOutputs(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a break input.

## Registers it touches
- [[TIM1_BDTR.MOE]] (`BDTR` `MOE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
