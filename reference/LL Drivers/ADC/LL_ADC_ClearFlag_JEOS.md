---
tags: [reference, function, ll, module-adc]
status: stub
gen: 27e0fb4a4d1c
---
# LL_ADC_ClearFlag_JEOS

**Clear flag ADC group injected end of sequence conversions.**

```c
void LL_ADC_ClearFlag_JEOS(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `ISR` `JEOS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
