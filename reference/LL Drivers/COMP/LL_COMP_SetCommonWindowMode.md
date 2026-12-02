---
tags: [reference, function, ll, module-comp]
status: stub
gen: 3adc7eb123df
---
# LL_COMP_SetCommonWindowMode

**Set window mode of a pair of comparators instances (2 consecutive COMP instances COMP<x> and COMP<x+1>).**

```c
void LL_COMP_SetCommonWindowMode(COMP_Common_TypeDef *COMPxy_COMMON, uint32_t WindowMode);
```

## Parameters
- `COMPxy_COMMON`: Comparator common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_COMP_COMMON_INSTANCE() )
- `WindowMode`: This parameter can be one of the following values: LL_COMP_WINDOWMODE_DISABLE LL_COMP_WINDOWMODE_COMP1_INPUT_PLUS_COMMON

## Returns
None

## Registers it touches
- `CSR` `WINMODE`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
