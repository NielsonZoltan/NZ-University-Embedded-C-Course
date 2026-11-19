---
tags: [reference, function, ll, module-comp]
status: stub
gen: 983aaba6a7d7
---
# LL_COMP_Init

**Initialize some features of COMP instance.**

```c
ErrorStatus LL_COMP_Init(COMP_TypeDef *COMPx, const LL_COMP_InitTypeDef *COMP_InitStruct);
```

## Parameters
- `COMPx`: COMP instance
- `COMP_InitStruct`: Pointer to a @ref LL_COMP_InitTypeDef structure

## Returns
An ErrorStatus enumeration value: - SUCCESS: COMP registers are initialized - ERROR: COMP registers are not initialized

## Notes from ST
- This function configures features of the selected COMP instance. Some features are also available at scope COMP common instance (common to several COMP instances). Refer to functions having argument "COMPxy_COMMON" as parameter.

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.c`
