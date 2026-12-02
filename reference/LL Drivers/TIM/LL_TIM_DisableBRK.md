---
tags: [reference, function, ll, module-tim]
status: stub
gen: fc0354b0cb77
---
# LL_TIM_DisableBRK

**Disable the break function.**

```c
void LL_TIM_DisableBRK(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- Macro IS_TIM_BREAK_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a break input.

## Registers it touches
- [[TIM1_BDTR.BKE]] (`BDTR` `BKE`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
