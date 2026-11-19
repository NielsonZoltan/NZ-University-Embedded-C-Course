---
tags: [reference, function, ll, module-adc]
status: stub
gen: b49edd825f55
---
# LL_ADC_INJ_ReadConversionData10

**Get ADC group injected conversion data, range fit for ADC resolution 10 bits.**

```c
uint16_t LL_ADC_INJ_ReadConversionData10(const ADC_TypeDef *ADCx, uint32_t Rank);
```

## Parameters
- `ADCx`: ADC instance
- `Rank`: This parameter can be one of the following values: LL_ADC_INJ_RANK_1 LL_ADC_INJ_RANK_2 LL_ADC_INJ_RANK_3 LL_ADC_INJ_RANK_4

## Returns
Value between Min_Data=0x000 and Max_Data=0x3FF

## Notes from ST
- For devices with feature oversampling: Oversampling can increase data width, function for extended range may be needed: @ref LL_ADC_INJ_ReadConversionData32.

## Registers it touches
- `JDR4` `JDATA`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
