---
tags: [reference, function, hal, module-opamp]
status: stub
gen: 2c13e6a6edc2
---
# HAL_OPAMP_SelfCalibrate

**Run the self calibration of one OPAMP.**

```c
HAL_StatusTypeDef HAL_OPAMP_SelfCalibrate(OPAMP_HandleTypeDef *hopamp);
```

## Parameters
- `hopamp`: handle

## Returns
Updated offset trimming values (PMOS & NMOS), user trimming is enabled HAL status

## Notes from ST
- Calibration is performed in the mode specified in OPAMP init structure (mode normal or low-power). To perform calibration for both modes, repeat this function twice after OPAMP init structure accordingly updated.
- Calibration runs about 10 ms.

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp.c`
