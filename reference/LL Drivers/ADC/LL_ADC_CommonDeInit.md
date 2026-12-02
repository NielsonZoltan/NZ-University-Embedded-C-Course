---
tags: [reference, function, ll, module-adc]
status: stub
gen: 847e4ae943e0
---
# LL_ADC_CommonDeInit

**De-initialize registers of all ADC instances belonging to the same ADC common instance to their default reset values.**

```c
ErrorStatus LL_ADC_CommonDeInit(const ADC_Common_TypeDef *ADCxy_COMMON);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )

## Returns
An ErrorStatus enumeration value: - SUCCESS: ADC common registers are de-initialized - ERROR: not applicable

## Notes from ST
- This function is performing a hard reset, using high level clock source RCC ADC reset. Caution: On this STM32 series, if several ADC instances are available on the selected device, RCC ADC reset will reset all ADC instances belonging to the common ADC instance. To de-initialize only 1 ADC instance, use function @ref LL_ADC_DeInit().

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.c`
