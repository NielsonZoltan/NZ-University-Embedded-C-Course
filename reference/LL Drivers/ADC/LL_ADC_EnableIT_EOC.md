---
tags: [reference, function, ll, module-adc]
status: stub
gen: d385ce6c2ad4
---
# LL_ADC_EnableIT_EOC

**Enable interruption ADC group regular end of unitary conversion.**

```c
void LL_ADC_EnableIT_EOC(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `EOCIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
