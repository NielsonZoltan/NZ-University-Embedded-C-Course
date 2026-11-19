---
tags: [reference, function, hal, module-adc]
status: stub
gen: 7036131ceb08
---
# HAL_ADCEx_Calibration_Start

**Perform an ADC automatic self-calibration Calibration prerequisite: ADC must be disabled (execute this function before HAL_ADC_Start() or after HAL_ADC_Stop() ).**

```c
HAL_StatusTypeDef HAL_ADCEx_Calibration_Start(ADC_HandleTypeDef *hadc, uint32_t SingleDiff);
```

## Parameters
- `hadc`: ADC handle
- `SingleDiff`: Selection of single-ended or differential input This parameter can be one of the following values: ADC_SINGLE_ENDED Channel in mode input single ended ADC_DIFFERENTIAL_ENDED Channel in mode input differential ended

## Returns
HAL status

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
