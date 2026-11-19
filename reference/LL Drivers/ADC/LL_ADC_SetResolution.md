---
tags: [reference, function, ll, module-adc]
status: stub
gen: f3c17d0c254a
---
# LL_ADC_SetResolution

**Set ADC resolution. Refer to reference manual for alignments formats dependencies to ADC resolutions.**

```c
void LL_ADC_SetResolution(ADC_TypeDef *ADCx, uint32_t Resolution);
```

## Parameters
- `ADCx`: ADC instance
- `Resolution`: This parameter can be one of the following values: LL_ADC_RESOLUTION_12B LL_ADC_RESOLUTION_10B LL_ADC_RESOLUTION_8B LL_ADC_RESOLUTION_6B

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CFGR` `RES`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
