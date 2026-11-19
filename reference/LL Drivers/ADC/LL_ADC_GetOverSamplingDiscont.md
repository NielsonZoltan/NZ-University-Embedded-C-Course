---
tags: [reference, function, ll, module-adc]
status: stub
gen: 4790f024d57d
---
# LL_ADC_GetOverSamplingDiscont

**Get ADC oversampling discontinuous mode (triggered mode) on the selected ADC group.**

```c
uint32_t LL_ADC_GetOverSamplingDiscont(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Number of oversampled conversions are done either in: - continuous mode (all conversions of oversampling ratio are done from 1 trigger) - discontinuous mode (each conversion of oversampling ratio needs a trigger)

## Registers it touches
- `CFGR2` `TROVS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
