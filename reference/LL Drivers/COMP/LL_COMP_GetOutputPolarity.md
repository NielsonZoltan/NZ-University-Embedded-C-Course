---
tags: [reference, function, ll, module-comp]
status: stub
gen: 9d99fbc1a63d
---
# LL_COMP_GetOutputPolarity

**Get comparator instance output polarity.**

```c
uint32_t LL_COMP_GetOutputPolarity(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `POLARITY`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
