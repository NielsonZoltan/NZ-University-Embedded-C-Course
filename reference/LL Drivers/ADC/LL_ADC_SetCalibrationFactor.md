---
tags: [reference, function, ll, module-adc]
status: stub
gen: 6558a2985c1f
---
# LL_ADC_SetCalibrationFactor

**Set ADC calibration factor in the mode single-ended or differential (for devices with differential mode available).**

```c
void LL_ADC_SetCalibrationFactor(ADC_TypeDef *ADCx, uint32_t SingleDiff, uint32_t CalibrationFactor);
```

## Parameters
- `ADCx`: ADC instance
- `SingleDiff`: This parameter can be one of the following values: LL_ADC_SINGLE_ENDED LL_ADC_DIFFERENTIAL_ENDED LL_ADC_BOTH_SINGLE_DIFF_ENDED
- `CalibrationFactor`: Value between Min_Data=0x00 and Max_Data=0x7F

## Returns
None

## Notes from ST
- This function is intended to set calibration parameters without having to perform a new calibration using
- For devices with differential mode available: Calibration of offset is specific to each of single-ended and differential modes (calibration factor must be specified for each of these differential modes, if used afterwards and if the application requires their calibration).
- In case of setting calibration factors of both modes single ended and differential (parameter LL_ADC_BOTH_SINGLE_DIFF_ENDED): both calibration factors must be concatenated. To perform this processing, use helper macro
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be enabled, without calibration on going, without conversion on going on group regular.

## Registers it touches
- `CALFACT` `CALFACT_D`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
