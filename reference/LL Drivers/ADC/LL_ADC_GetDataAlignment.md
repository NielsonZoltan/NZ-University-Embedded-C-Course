---
tags: [reference, function, ll, module-adc]
status: stub
gen: b2160a717cc5
---
# LL_ADC_GetDataAlignment

**Get ADC conversion data alignment.**

```c
uint32_t LL_ADC_GetDataAlignment(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Refer to reference manual for alignments formats dependencies to ADC resolutions.

## Registers it touches
- `CFGR` `ALIGN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
