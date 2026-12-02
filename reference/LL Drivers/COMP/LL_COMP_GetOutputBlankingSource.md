---
tags: [reference, function, ll, module-comp]
status: stub
gen: 5014628f564d
---
# LL_COMP_GetOutputBlankingSource

**Get comparator instance blanking source.**

```c
uint32_t LL_COMP_GetOutputBlankingSource(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
Returned value can be one of the following values: (1) Parameter availability depending on timer availability on the selected device. (2) On STM32L4, parameter available only on comparator instance: COMP1. (3) On STM32L4, parameter available only on comparator instance: COMP2.

## Notes from ST
- Availability of parameters of blanking source from timer depends on timers availability on the selected device.
- Blanking source may be specific to each comparator instance. Refer to description of parameters or to reference manual.

## Registers it touches
- `CSR` `BLANKING`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
