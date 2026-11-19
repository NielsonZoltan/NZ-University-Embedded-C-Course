---
tags: [reference, function, ll, module-adc]
status: stub
gen: 21711d21d2ac
---
# LL_ADC_CommonInit

**Initialize some features of ADC common parameters (all ADC instances belonging to the same ADC common instance) and multimode (for devices with several ADC instances available).**

```c
ErrorStatus LL_ADC_CommonInit(ADC_Common_TypeDef *ADCxy_COMMON, const LL_ADC_CommonInitTypeDef *pADC_CommonInitStruct);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `pADC_CommonInitStruct`: Pointer to a @ref LL_ADC_CommonInitTypeDef structure

## Returns
An ErrorStatus enumeration value: - SUCCESS: ADC common registers are initialized - ERROR: ADC common registers are not initialized

## Notes from ST
- The setting of ADC common parameters is conditioned to ADC instances state: All ADC instances belonging to the same ADC common instance must be disabled.

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.c`
