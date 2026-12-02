---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 08f03061a7aa
---
# LL_OPAMP_SetCalibrationSelection

**Set OPAMP offset to calibrate the selected transistors differential pair NMOS or PMOS.**

```c
void LL_OPAMP_SetCalibrationSelection(OPAMP_TypeDef *OPAMPx, uint32_t TransistorsDiffPair);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `TransistorsDiffPair`: This parameter can be one of the following values: LL_OPAMP_TRIMMING_NMOS LL_OPAMP_TRIMMING_PMOS

## Returns
None

## Notes from ST
- Preliminarily, OPAMP must be set in mode calibration using function @ref LL_OPAMP_SetMode().

## Registers it touches
- `CSR` `CALSEL`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
