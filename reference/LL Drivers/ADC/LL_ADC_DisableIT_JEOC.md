---
tags: [reference, function, ll, module-adc]
status: stub
gen: 5d391c2c5a0d
---
# LL_ADC_DisableIT_JEOC

**Disable interruption ADC group regular end of unitary conversion.**

```c
void LL_ADC_DisableIT_JEOC(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `JEOCIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
