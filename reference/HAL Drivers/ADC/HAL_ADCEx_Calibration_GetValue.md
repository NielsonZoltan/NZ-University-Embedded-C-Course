---
tags: [reference, function, hal, module-adc]
status: stub
gen: 0b0daeb12fd2
---
# HAL_ADCEx_Calibration_GetValue

**Get the calibration factor.**

```c
uint32_t HAL_ADCEx_Calibration_GetValue(const ADC_HandleTypeDef *hadc, uint32_t SingleDiff);
```

## Parameters
- `hadc`: ADC handle.
- `SingleDiff`: This parameter can be only: ADC_SINGLE_ENDED Channel in mode input single ended ADC_DIFFERENTIAL_ENDED Channel in mode input differential ended

## Returns
Calibration value.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
