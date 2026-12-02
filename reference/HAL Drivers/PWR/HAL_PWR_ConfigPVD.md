---
tags: [reference, function, hal, module-pwr]
status: stub
gen: d3e4763018a2
---
# HAL_PWR_ConfigPVD

**Configure the voltage threshold detected by the Power Voltage Detector (PVD).**

```c
HAL_StatusTypeDef HAL_PWR_ConfigPVD(PWR_PVDTypeDef *sConfigPVD);
```

## Parameters
- `sConfigPVD`: : pointer to a PWR_PVDTypeDef structure that contains the PVD configuration information.

## Returns
None

## Notes from ST
- Refer to the electrical characteristics of your device datasheet for more details about the voltage thresholds corresponding to each detection level.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
