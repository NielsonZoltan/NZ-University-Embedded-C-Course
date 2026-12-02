---
tags: [reference, function, ll, module-adc]
status: stub
gen: 438d0e7fd9c1
---
# LL_ADC_EnableIT_JQOVF

**Enable interruption ADC group injected context queue overflow.**

```c
void LL_ADC_EnableIT_JQOVF(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `JQOVFIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
