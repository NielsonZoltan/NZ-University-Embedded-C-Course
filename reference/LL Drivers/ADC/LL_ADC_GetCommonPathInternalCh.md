---
tags: [reference, function, ll, module-adc]
status: stub
gen: c0abc39e5cc2
---
# LL_ADC_GetCommonPathInternalCh

**Get parameter common to several ADC: measurement path to internal channels (VrefInt, temperature sensor, ...).**

```c
uint32_t LL_ADC_GetCommonPathInternalCh(const ADC_Common_TypeDef *ADCxy_COMMON);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )

## Returns
Returned value can be a combination of the following values:

## Notes from ST
- One or several values can be selected. Example: (LL_ADC_PATH_INTERNAL_VREFINT | LL_ADC_PATH_INTERNAL_TEMPSENSOR)

## Registers it touches
- `CCR` `VBATEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
