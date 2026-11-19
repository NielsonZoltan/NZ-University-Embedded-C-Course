---
tags: [reference, function, ll, module-adc]
status: stub
gen: 9674b4b669bd
---
# LL_ADC_DisableIT_JEOS

**Disable interruption ADC group injected end of sequence conversions.**

```c
void LL_ADC_DisableIT_JEOS(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `JEOSIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
