---
tags: [reference, function, ll, module-adc]
status: stub
gen: 0d799045ee2c
---
# LL_ADC_SetCommonPathInternalChAdd

**Set parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...). Add paths to the current configuration.**

```c
void LL_ADC_SetCommonPathInternalChAdd(ADC_Common_TypeDef *ADCxy_COMMON, uint32_t PathInternal);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `PathInternal`: This parameter can be a combination of the following values: LL_ADC_PATH_INTERNAL_NONE LL_ADC_PATH_INTERNAL_VREFINT LL_ADC_PATH_INTERNAL_TEMPSENSOR LL_ADC_PATH_INTERNAL_VBAT

## Returns
None

## Notes from ST
- One or several values can be selected. Example: (LL_ADC_PATH_INTERNAL_VREFINT | LL_ADC_PATH_INTERNAL_TEMPSENSOR)
- Stabilization time of measurement path to internal channel: After enabling internal paths, before starting ADC conversion, a delay is required for internal voltage reference and temperature sensor stabilization time. Refer to device datasheet. Refer to literal @ref LL_ADC_DELAY_VREFINT_STAB_US. Refer to literals @ref LL_ADC_DELAY_TEMPSENSOR_STAB_US,
- ADC internal channel sampling time constraint: For ADC conversion of internal channels, a sampling time minimum value is required. Refer to device datasheet.

## Registers it touches
- `CCR` `VBATEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
