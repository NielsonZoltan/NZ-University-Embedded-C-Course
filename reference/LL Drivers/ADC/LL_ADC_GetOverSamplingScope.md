---
tags: [reference, function, ll, module-adc]
status: stub
gen: 18234a3b0a5b
---
# LL_ADC_GetOverSamplingScope

**Get ADC oversampling scope: ADC groups regular and-or injected (availability of ADC group injected depends on STM32 series).**

```c
uint32_t LL_ADC_GetOverSamplingScope(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- If both groups regular and injected are selected, specify behavior of ADC group injected interrupting group regular: when ADC group injected is triggered, the oversampling on ADC group regular is either temporary stopped and continued, or resumed from start (oversampler buffer reset).

## Registers it touches
- `CFGR2` `ROVSM`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
