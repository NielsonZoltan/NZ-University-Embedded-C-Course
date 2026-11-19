---
tags: [reference, function, ll, module-adc]
status: stub
gen: 1f11b66dcbf8
---
# LL_ADC_SetDataAlignment

**Set ADC conversion data alignment.**

```c
void LL_ADC_SetDataAlignment(ADC_TypeDef *ADCx, uint32_t DataAlignment);
```

## Parameters
- `ADCx`: ADC instance
- `DataAlignment`: This parameter can be one of the following values: LL_ADC_DATA_ALIGN_RIGHT LL_ADC_DATA_ALIGN_LEFT

## Returns
None

## Notes from ST
- Refer to reference manual for alignments formats dependencies to ADC resolutions.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CFGR` `ALIGN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
