---
tags: [reference, function, ll, module-comp]
status: stub
gen: e177000279d2
---
# LL_COMP_Lock

**Lock comparator instance.**

```c
void LL_COMP_Lock(COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
None

## Notes from ST
- Once locked, comparator configuration can be accessed in read-only.
- The only way to unlock the comparator is a device hardware reset.

## Registers it touches
- `CSR` `LOCK`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
