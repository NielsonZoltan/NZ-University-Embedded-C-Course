---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 79dace77bf93
---
# LL_OPAMP_Init

**Initialize some features of OPAMP instance.**

```c
ErrorStatus LL_OPAMP_Init(OPAMP_TypeDef *OPAMPx, LL_OPAMP_InitTypeDef *OPAMP_InitStruct);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `OPAMP_InitStruct`: Pointer to a @ref LL_OPAMP_InitTypeDef structure

## Returns
An ErrorStatus enumeration value: - SUCCESS: OPAMP registers are initialized - ERROR: OPAMP registers are not initialized

## Notes from ST
- This function reset bit of calibration mode to ensure to be in functional mode, in order to have OPAMP parameters (inputs selection, ...) set with the corresponding OPAMP mode to be effective.
- This function configures features of the selected OPAMP instance. Some features are also available at scope OPAMP common instance (common to several OPAMP instances). Refer to functions having argument "OPAMPxy_COMMON" as parameter.

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.c`
