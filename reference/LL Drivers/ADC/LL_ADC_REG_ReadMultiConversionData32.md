---
tags: [reference, function, ll, module-adc]
status: stub
gen: 321a9d9e1585
---
# LL_ADC_REG_ReadMultiConversionData32

**Get ADC multimode conversion data of ADC master, ADC slave or raw data with ADC master and slave concatenated.**

```c
uint32_t LL_ADC_REG_ReadMultiConversionData32(const ADC_Common_TypeDef *ADCxy_COMMON, uint32_t ConversionData);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `ConversionData`: This parameter can be one of the following values: LL_ADC_MULTI_MASTER LL_ADC_MULTI_SLAVE LL_ADC_MULTI_MASTER_SLAVE

## Returns
Value between Min_Data=0x00000000 and Max_Data=0xFFFFFFFF

## Notes from ST
- If raw data with ADC master and slave concatenated is retrieved, a macro is available to get the conversion data of ADC master or ADC slave: see helper macro

## Registers it touches
- `CDR` `RDATA_SLV`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
