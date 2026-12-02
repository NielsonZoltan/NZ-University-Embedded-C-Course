---
tags: [reference, function, ll, module-comp]
status: stub
gen: 41b8d458db08
---
# LL_COMP_Enable

**Enable comparator instance.**

```c
void LL_COMP_Enable(COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
None

## Notes from ST
- After enable from off state, comparator requires a delay to reach reach propagation delay specification. Refer to device datasheet, parameter "tSTART".

## Registers it touches
- `CSR` `EN`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
