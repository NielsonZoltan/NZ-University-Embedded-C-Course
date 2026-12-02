---
tags: [reference, function, ll, module-comp]
status: stub
gen: e81293b2b853
---
# LL_COMP_DeInit

**De-initialize registers of the selected COMP instance to their default reset values.**

```c
ErrorStatus LL_COMP_DeInit(COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: COMP instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: COMP registers are de-initialized - ERROR: COMP registers are not de-initialized

## Notes from ST
- If comparator is locked, de-initialization by software is not possible. The only way to unlock the comparator is a device hardware reset.

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.c`
