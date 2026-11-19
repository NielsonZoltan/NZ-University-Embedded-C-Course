---
tags: [reference, function, ll, module-adc]
status: stub
gen: 301a84baefec
---
# LL_ADC_INJ_ReadConversionData32

**Get ADC group injected conversion data, range fit for all ADC configurations: all ADC resolutions and all oversampling increased data width (for devices with feature oversampling).**

```c
uint32_t LL_ADC_INJ_ReadConversionData32(const ADC_TypeDef *ADCx, uint32_t Rank);
```

## Parameters
- `ADCx`: ADC instance
- `Rank`: This parameter can be one of the following values: LL_ADC_INJ_RANK_1 LL_ADC_INJ_RANK_2 LL_ADC_INJ_RANK_3 LL_ADC_INJ_RANK_4

## Returns
Value between Min_Data=0x00000000 and Max_Data=0xFFFFFFFF

## Registers it touches
- `JDR4` `JDATA`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
