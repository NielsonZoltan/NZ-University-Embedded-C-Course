---
tags: [reference, function, ll, module-opamp]
status: stub
gen: dc874d3a45bb
---
# LL_OPAMP_GetCalibrationSelection

**Get OPAMP offset to calibrate the selected transistors differential pair NMOS or PMOS.**

```c
uint32_t LL_OPAMP_GetCalibrationSelection(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Preliminarily, OPAMP must be set in mode calibration using function @ref LL_OPAMP_SetMode().

## Registers it touches
- `CSR` `CALSEL`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
