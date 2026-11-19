---
tags: [reference, function, ll, module-adc]
status: stub
gen: 87bf8d21c1b2
---
# LL_ADC_DisableIT_EOSMP

**Disable interruption ADC group regular end of sampling.**

```c
void LL_ADC_DisableIT_EOSMP(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `EOSMPIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
