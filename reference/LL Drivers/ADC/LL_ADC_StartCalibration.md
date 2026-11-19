---
tags: [reference, function, ll, module-adc]
status: stub
gen: c93430813cfb
---
# LL_ADC_StartCalibration

**Start ADC calibration in the mode single-ended or differential (for devices with differential mode available).**

```c
void LL_ADC_StartCalibration(ADC_TypeDef *ADCx, uint32_t SingleDiff);
```

## Parameters
- `ADCx`: ADC instance
- `SingleDiff`: This parameter can be one of the following values: LL_ADC_SINGLE_ENDED LL_ADC_DIFFERENTIAL_ENDED

## Returns
None

## Notes from ST
- On this STM32 series, a minimum number of ADC clock cycles are required between ADC end of calibration and ADC enable. Refer to literal @ref LL_ADC_DELAY_CALIB_ENABLE_ADC_CYCLES.
- For devices with differential mode available: Calibration of offset is specific to each of single-ended and differential modes (calibration run must be performed for each of these differential modes, if used afterwards and if the application requires their calibration).
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be ADC disabled.

## Registers it touches
- `CR` `ADCALDIF`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
