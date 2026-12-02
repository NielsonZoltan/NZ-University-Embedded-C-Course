---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 8602e3f885ae
---
# HAL_PWREx_ConfigPVM

**Configure the Peripheral Voltage Monitoring (PVM).**

```c
HAL_StatusTypeDef HAL_PWREx_ConfigPVM(PWR_PVMTypeDef *sConfigPVM);
```

## Parameters
- `sConfigPVM`: : pointer to a PWR_PVMTypeDef structure that contains the PVM configuration information.

## Returns
HAL status

## Notes from ST
- The API configures a single PVM according to the information contained in the input structure. To configure several PVMs, the API must be singly called for each PVM used.
- Refer to the electrical characteristics of your device datasheet for more details about the voltage thresholds corresponding to each detection level and to each monitored supply.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
