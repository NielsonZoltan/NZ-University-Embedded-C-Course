---
tags: [reference, function, ll, module-adc]
status: stub
gen: e6fe4bb99cd7
---
# LL_ADC_REG_ReadConversionData10

**Get ADC group regular conversion data, range fit for ADC resolution 10 bits.**

```c
uint16_t LL_ADC_REG_ReadConversionData10(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Value between Min_Data=0x000 and Max_Data=0x3FF

## Notes from ST
- For devices with feature oversampling: Oversampling can increase data width, function for extended range may be needed: @ref LL_ADC_REG_ReadConversionData32.

## Registers it touches
- `DR` `RDATA`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
