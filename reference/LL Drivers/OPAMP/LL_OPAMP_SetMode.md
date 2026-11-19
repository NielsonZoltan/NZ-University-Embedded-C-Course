---
tags: [reference, function, ll, module-opamp]
status: stub
gen: a9a9e80cdd10
---
# LL_OPAMP_SetMode

**Set OPAMP mode calibration or functional.**

```c
void LL_OPAMP_SetMode(OPAMP_TypeDef *OPAMPx, uint32_t Mode);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `Mode`: This parameter can be one of the following values: LL_OPAMP_MODE_FUNCTIONAL LL_OPAMP_MODE_CALIBRATION

## Returns
None

## Notes from ST
- OPAMP mode corresponds to functional or calibration mode: - functional mode: OPAMP operation in standalone, follower, ... Set functional mode using function
- On this STM32 series, during calibration, OPAMP functional mode must be set to standalone or follower mode (in order to open internal connections to resistors of PGA mode). Refer to function @ref LL_OPAMP_SetFunctionalMode().

## Registers it touches
- `CSR` `CALON`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
