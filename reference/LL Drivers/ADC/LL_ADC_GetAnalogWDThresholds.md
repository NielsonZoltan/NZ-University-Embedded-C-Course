---
tags: [reference, function, ll, module-adc]
status: stub
gen: 214c88708a35
---
# LL_ADC_GetAnalogWDThresholds

**Get ADC analog watchdog threshold value of threshold high, threshold low or raw data with ADC thresholds high and low concatenated.**

```c
uint32_t LL_ADC_GetAnalogWDThresholds(const ADC_TypeDef *ADCx, uint32_t AWDy, uint32_t AWDThresholdsHighLow);
```

## Parameters
- `ADCx`: ADC instance
- `AWDy`: This parameter can be one of the following values: LL_ADC_AWD1 LL_ADC_AWD2 LL_ADC_AWD3
- `AWDThresholdsHighLow`: This parameter can be one of the following values: LL_ADC_AWD_THRESHOLD_HIGH LL_ADC_AWD_THRESHOLD_LOW LL_ADC_AWD_THRESHOLDS_HIGH_LOW

## Returns
Value between Min_Data=0x000 and Max_Data=0xFFF

## Notes from ST
- If raw data with ADC thresholds high and low is retrieved, the data of each threshold high or low can be isolated using helper macro:
- In case of ADC resolution different of 12 bits, analog watchdog thresholds data require a specific shift. Use helper macro @ref __LL_ADC_ANALOGWD_GET_THRESHOLD_RESOLUTION().

## Registers it touches
- `TR3` `LT3`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
