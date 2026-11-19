---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 1b7de71279d9
---
# LL_OPAMP_GetPGAGain

**Get OPAMP PGA gain.**

```c
uint32_t LL_OPAMP_GetPGAGain(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Preliminarily, OPAMP must be set in mode PGA using function @ref LL_OPAMP_SetFunctionalMode().

## Registers it touches
- `CSR` `PGGAIN`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
