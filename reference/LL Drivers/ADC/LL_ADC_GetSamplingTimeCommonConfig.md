---
tags: [reference, function, ll, module-adc]
status: stub
gen: 132e36db2d89
---
# LL_ADC_GetSamplingTimeCommonConfig

**Get ADC sampling time common configuration impacting settings of sampling time channel wise.**

```c
uint32_t LL_ADC_GetSamplingTimeCommonConfig(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `SMPR1` `SMPPLUS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
