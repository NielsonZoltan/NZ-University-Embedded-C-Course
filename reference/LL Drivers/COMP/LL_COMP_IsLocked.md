---
tags: [reference, function, ll, module-comp]
status: stub
gen: d52ce2893468
---
# LL_COMP_IsLocked

**Get comparator lock state (0: COMP is unlocked, 1: COMP is locked).**

```c
uint32_t LL_COMP_IsLocked(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
State of bit (1 or 0).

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
