---
tags: [reference, function, ll, module-adc]
status: stub
gen: 0c57148f8ce9
---
# LL_ADC_REG_ReadConversionData32

**Get ADC group regular conversion data, range fit for all ADC configurations: all ADC resolutions and all oversampling increased data width (for devices with feature oversampling).**

```c
uint32_t LL_ADC_REG_ReadConversionData32(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Value between Min_Data=0x00000000 and Max_Data=0xFFFFFFFF

## Registers it touches
- `DR` `RDATA`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
