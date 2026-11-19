---
tags: [reference, function, ll, module-adc]
status: stub
gen: 87c0f80491f9
---
# LL_ADC_DisableIT_EOC

**Disable interruption ADC group regular end of unitary conversion.**

```c
void LL_ADC_DisableIT_EOC(ADC_TypeDef *ADCx);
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
