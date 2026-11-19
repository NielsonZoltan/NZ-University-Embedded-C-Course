---
tags: [reference, function, ll, module-adc]
status: stub
gen: ee5174d61528
---
# LL_ADC_ConfigOverSamplingRatioShift

**Set ADC oversampling (impacting both ADC groups regular and injected)**

```c
void LL_ADC_ConfigOverSamplingRatioShift(ADC_TypeDef *ADCx, uint32_t Ratio, uint32_t Shift);
```

## Parameters
- `ADCx`: ADC instance
- `Ratio`: This parameter can be one of the following values: LL_ADC_OVS_RATIO_2 LL_ADC_OVS_RATIO_4 LL_ADC_OVS_RATIO_8 LL_ADC_OVS_RATIO_16 LL_ADC_OVS_RATIO_32 LL_ADC_OVS_RATIO_64 LL_ADC_OVS_RATIO_128 LL_ADC_OVS_RATIO_256
- `Shift`: This parameter can be one of the following values: LL_ADC_OVS_SHIFT_NONE LL_ADC_OVS_SHIFT_RIGHT_1 LL_ADC_OVS_SHIFT_RIGHT_2 LL_ADC_OVS_SHIFT_RIGHT_3 LL_ADC_OVS_SHIFT_RIGHT_4 LL_ADC_OVS_SHIFT_RIGHT_5 LL_ADC_OVS_SHIFT_RIGHT_6 LL_ADC_OVS_SHIFT_RIGHT_7 LL_ADC_OVS_SHIFT_RIGHT_8

## Returns
None

## Notes from ST
- This function set the 2 items of oversampling configuration: - ratio - shift
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CFGR2` `OVSR`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
