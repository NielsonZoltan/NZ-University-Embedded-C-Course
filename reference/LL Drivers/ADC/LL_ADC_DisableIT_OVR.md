---
tags: [reference, function, ll, module-adc]
status: stub
gen: 4b9efbfadf9e
---
# LL_ADC_DisableIT_OVR

**Disable interruption ADC group regular overrun.**

```c
void LL_ADC_DisableIT_OVR(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `OVRIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
