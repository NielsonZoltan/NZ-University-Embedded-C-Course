---
tags: [reference, function, ll, module-adc]
status: stub
gen: d949c6bfe812
---
# LL_ADC_GetCalibrationFactor

**Get ADC calibration factor in the mode single-ended or differential (for devices with differential mode available).**

```c
uint32_t LL_ADC_GetCalibrationFactor(const ADC_TypeDef *ADCx, uint32_t SingleDiff);
```

## Parameters
- `ADCx`: ADC instance
- `SingleDiff`: This parameter can be one of the following values: LL_ADC_SINGLE_ENDED LL_ADC_DIFFERENTIAL_ENDED

## Returns
Value between Min_Data=0x00 and Max_Data=0x7F

## Notes from ST
- Calibration factors are set by hardware after performing a calibration run using function @ref LL_ADC_StartCalibration().
- For devices with differential mode available: Calibration of offset is specific to each of single-ended and differential modes

## Registers it touches
- `CALFACT` `CALFACT_D`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
