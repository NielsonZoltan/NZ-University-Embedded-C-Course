---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 5884ebcb53de
---
# LL_OPAMP_IsCalibrationOutputSet

**Get OPAMP calibration result of toggling output.**

```c
uint32_t LL_OPAMP_IsCalibrationOutputSet(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
State of bit (1 or 0).

## Notes from ST
- This functions returns: 0 if OPAMP calibration output is reset 1 if OPAMP calibration output is set

## Registers it touches
- `CSR` `CALOUT`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
