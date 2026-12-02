---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 33597606af6d
---
# LL_OPAMP_SetFunctionalMode

**Set OPAMP functional mode by setting internal connections. OPAMP operation in standalone, follower, ...**

```c
void LL_OPAMP_SetFunctionalMode(OPAMP_TypeDef *OPAMPx, uint32_t FunctionalMode);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `FunctionalMode`: This parameter can be one of the following values: LL_OPAMP_MODE_STANDALONE LL_OPAMP_MODE_FOLLOWER LL_OPAMP_MODE_PGA

## Returns
None

## Notes from ST
- This function reset bit of calibration mode to ensure to be in functional mode, in order to have OPAMP parameters (inputs selection, ...) set with the corresponding OPAMP mode to be effective.

## Registers it touches
- `CSR` `OPAMODE`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
