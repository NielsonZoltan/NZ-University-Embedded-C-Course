---
tags: [reference, function, hal, module-adc]
status: stub
gen: e83d283e64ba
---
# HAL_ADCEx_Calibration_SetValue

**Set the calibration factor to overwrite automatic conversion result. ADC must be enabled and no conversion is ongoing.**

```c
HAL_StatusTypeDef HAL_ADCEx_Calibration_SetValue(ADC_HandleTypeDef *hadc, uint32_t SingleDiff, uint32_t CalibrationFactor);
```

## Parameters
- `hadc`: ADC handle
- `SingleDiff`: This parameter can be only: ADC_SINGLE_ENDED Channel in mode input single ended ADC_DIFFERENTIAL_ENDED Channel in mode input differential ended
- `CalibrationFactor`: Calibration factor (coded on 7 bits maximum)

## Returns
HAL state

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
