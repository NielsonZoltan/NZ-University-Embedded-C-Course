---
tags: [reference, function, ll, module-tim]
status: stub
gen: ad751cccb955
---
# LL_TIM_DisableAutomaticOutput

**Disable automatic output (MOE can be set only by software).**

```c
void LL_TIM_DisableAutomaticOutput(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a break input.

## Registers it touches
- [[TIM1_BDTR.AOE]] (`BDTR` `AOE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
