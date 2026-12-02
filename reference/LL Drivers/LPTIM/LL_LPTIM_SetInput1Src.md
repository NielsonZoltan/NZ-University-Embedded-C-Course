---
tags: [reference, function, ll, module-lptim]
status: stub
gen: b4140925bb38
---
# LL_LPTIM_SetInput1Src

**Set LPTIM input 1 source (default GPIO).**

```c
void LL_LPTIM_SetInput1Src(LPTIM_TypeDef *LPTIMx, uint32_t Src);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Src`: This parameter can be one of the following values: LL_LPTIM_INPUT1_SRC_GPIO LL_LPTIM_INPUT1_SRC_COMP1 LL_LPTIM_INPUT1_SRC_COMP2 LL_LPTIM_INPUT1_SRC_COMP1_COMP2

## Returns
None

## Registers it touches
- [[LPTIM1_OR]] (`OR` `OR`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
