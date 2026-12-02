---
tags: [reference, function, ll, module-comp]
status: stub
gen: 76f873886ed7
---
# LL_COMP_SetOutputPolarity

**Set comparator instance output polarity.**

```c
void LL_COMP_SetOutputPolarity(COMP_TypeDef *COMPx, uint32_t OutputPolarity);
```

## Parameters
- `COMPx`: Comparator instance
- `OutputPolarity`: This parameter can be one of the following values: LL_COMP_OUTPUTPOL_NONINVERTED LL_COMP_OUTPUTPOL_INVERTED

## Returns
None

## Registers it touches
- `CSR` `POLARITY`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
