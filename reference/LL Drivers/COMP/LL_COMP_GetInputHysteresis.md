---
tags: [reference, function, ll, module-comp]
status: stub
gen: c0df80a32b04
---
# LL_COMP_GetInputHysteresis

**Get comparator instance hysteresis mode of the minus (inverting) input.**

```c
uint32_t LL_COMP_GetInputHysteresis(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `HYST`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
