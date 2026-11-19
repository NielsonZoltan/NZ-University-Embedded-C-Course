---
tags: [reference, function, ll, module-adc]
status: stub
gen: e48809c6c23f
---
# LL_ADC_GetOverSamplingShift

**Get ADC oversampling shift (impacting both ADC groups regular and injected)**

```c
uint32_t LL_ADC_GetOverSamplingShift(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Shift This parameter can be one of the following values:

## Registers it touches
- `CFGR2` `OVSS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
