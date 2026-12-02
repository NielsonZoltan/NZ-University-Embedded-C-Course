---
tags: [reference, function, ll, module-adc]
status: stub
gen: b93d72230ca1
---
# LL_ADC_ClearFlag_JEOC

**Clear flag ADC group injected end of unitary conversion.**

```c
void LL_ADC_ClearFlag_JEOC(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `ISR` `JEOC`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
