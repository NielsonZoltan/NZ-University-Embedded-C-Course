---
tags: [reference, function, ll, module-tim]
status: stub
gen: 5ec62c5fa0c5
---
# LL_TIM_IsEnabledAutomaticOutput

**Indicate whether automatic output is enabled.**

```c
uint32_t LL_TIM_IsEnabledAutomaticOutput(const TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a break input.

## Registers it touches
- [[TIM1_BDTR.AOE]] (`BDTR` `AOE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
