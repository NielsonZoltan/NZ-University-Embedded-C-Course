---
tags: [reference, function, hal, module-adc]
status: stub
gen: 654d1a4fa214
---
# HAL_ADC_AnalogWDGConfig

**Configure the analog watchdog.**

```c
HAL_StatusTypeDef HAL_ADC_AnalogWDGConfig(ADC_HandleTypeDef *hadc, const ADC_AnalogWDGConfTypeDef *pAnalogWDGConfig);
```

## Parameters
- `hadc`: ADC handle
- `pAnalogWDGConfig`: Structure of ADC analog watchdog configuration

## Returns
HAL status

## Notes from ST
- Possibility to update parameters on the fly: This function initializes the selected analog watchdog, successive calls to this function can be used to reconfigure some parameters of structure "ADC_AnalogWDGConfTypeDef" on the fly, without resetting the ADC. The setting of these parameters is conditioned to ADC state. For parameters constraints, see comments of structure "ADC_AnalogWDGConfTypeDef".
- On this STM32 series, analog watchdog thresholds cannot be modified while ADC conversion is on going.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
