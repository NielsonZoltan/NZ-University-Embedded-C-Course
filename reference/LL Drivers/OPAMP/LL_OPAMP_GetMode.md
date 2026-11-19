---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 829945c8c064
---
# LL_OPAMP_GetMode

**Get OPAMP mode calibration or functional.**

```c
uint32_t LL_OPAMP_GetMode(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- OPAMP mode corresponds to functional or calibration mode: - functional mode: OPAMP operation in standalone, follower, ... Set functional mode using function

## Registers it touches
- `CSR` `CALON`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
