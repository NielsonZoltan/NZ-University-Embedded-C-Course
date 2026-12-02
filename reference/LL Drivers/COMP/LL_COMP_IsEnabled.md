---
tags: [reference, function, ll, module-comp]
status: stub
gen: 005c008f700f
---
# LL_COMP_IsEnabled

**Get comparator enable state (0: COMP is disabled, 1: COMP is enabled)**

```c
uint32_t LL_COMP_IsEnabled(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `CSR` `EN`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
