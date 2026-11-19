---
tags: [reference, function, ll, module-adc]
status: stub
gen: 346007fcefa5
---
# LL_ADC_IsCalibrationOnGoing

**Get ADC calibration state.**

```c
uint32_t LL_ADC_IsCalibrationOnGoing(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: calibration complete, 1: calibration in progress.

## Registers it touches
- `CR` `ADCAL`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
