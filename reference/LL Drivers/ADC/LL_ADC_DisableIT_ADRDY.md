---
tags: [reference, function, ll, module-adc]
status: stub
gen: bc5cf91d0e9d
---
# LL_ADC_DisableIT_ADRDY

**Disable interruption ADC ready.**

```c
void LL_ADC_DisableIT_ADRDY(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `ADRDYIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
