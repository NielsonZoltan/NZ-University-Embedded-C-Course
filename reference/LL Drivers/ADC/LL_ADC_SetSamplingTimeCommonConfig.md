---
tags: [reference, function, ll, module-adc]
status: stub
gen: 365bc12f3caf
---
# LL_ADC_SetSamplingTimeCommonConfig

**Set ADC sampling time common configuration impacting settings of sampling time channel wise.**

```c
void LL_ADC_SetSamplingTimeCommonConfig(ADC_TypeDef *ADCx, uint32_t SamplingTimeCommonConfig);
```

## Parameters
- `ADCx`: ADC instance
- `SamplingTimeCommonConfig`: This parameter can be one of the following values: LL_ADC_SAMPLINGTIME_COMMON_DEFAULT LL_ADC_SAMPLINGTIME_COMMON_3C5_REPL_2C5

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `SMPR1` `SMPPLUS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
