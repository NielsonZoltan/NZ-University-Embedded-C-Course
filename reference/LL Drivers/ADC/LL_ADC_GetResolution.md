---
tags: [reference, function, ll, module-adc]
status: stub
gen: 4add67985ff3
---
# LL_ADC_GetResolution

**Get ADC resolution. Refer to reference manual for alignments formats dependencies to ADC resolutions.**

```c
uint32_t LL_ADC_GetResolution(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CFGR` `RES`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
