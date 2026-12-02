---
tags: [reference, function, ll, module-adc]
status: stub
gen: bdd1c120e718
---
# LL_ADC_EnableIT_EOSMP

**Enable interruption ADC group regular end of sampling.**

```c
void LL_ADC_EnableIT_EOSMP(ADC_TypeDef *ADCx);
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
