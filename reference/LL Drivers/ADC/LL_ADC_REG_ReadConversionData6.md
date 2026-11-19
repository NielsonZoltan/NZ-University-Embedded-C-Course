---
tags: [reference, function, ll, module-adc]
status: stub
gen: 690d7c9d131d
---
# LL_ADC_REG_ReadConversionData6

**Get ADC group regular conversion data, range fit for ADC resolution 6 bits.**

```c
uint8_t LL_ADC_REG_ReadConversionData6(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Value between Min_Data=0x00 and Max_Data=0x3F

## Notes from ST
- For devices with feature oversampling: Oversampling can increase data width, function for extended range may be needed: @ref LL_ADC_REG_ReadConversionData32.

## Registers it touches
- `DR` `RDATA`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
