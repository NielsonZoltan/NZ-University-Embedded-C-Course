---
tags: [reference, function, ll, module-adc]
status: stub
gen: 7b512d50034b
---
# LL_ADC_REG_ReadConversionData12

**Get ADC group regular conversion data, range fit for ADC resolution 12 bits.**

```c
uint16_t LL_ADC_REG_ReadConversionData12(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Value between Min_Data=0x000 and Max_Data=0xFFF

## Notes from ST
- For devices with feature oversampling: Oversampling can increase data width, function for extended range may be needed: @ref LL_ADC_REG_ReadConversionData32.

## Registers it touches
- `DR` `RDATA`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
