---
tags: [reference, function, ll, module-adc]
status: stub
gen: 68e10f1cfe1a
---
# LL_ADC_SetCommonPathInternalChRem

**Set parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...). Remove paths to the current configuration.**

```c
void LL_ADC_SetCommonPathInternalChRem(ADC_Common_TypeDef *ADCxy_COMMON, uint32_t PathInternal);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `PathInternal`: This parameter can be a combination of the following values: LL_ADC_PATH_INTERNAL_NONE LL_ADC_PATH_INTERNAL_VREFINT LL_ADC_PATH_INTERNAL_TEMPSENSOR LL_ADC_PATH_INTERNAL_VBAT

## Returns
None

## Notes from ST
- One or several values can be selected. Example: (LL_ADC_PATH_INTERNAL_VREFINT | LL_ADC_PATH_INTERNAL_TEMPSENSOR)

## Registers it touches
- `CCR` `VBATEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
