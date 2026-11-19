---
tags: [reference, function, ll, module-adc]
status: stub
gen: 35dda77382e7
---
# LL_ADC_ClearFlag_JQOVF

**Clear flag ADC group injected contexts queue overflow.**

```c
void LL_ADC_ClearFlag_JQOVF(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `ISR` `JQOVF`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
