---
tags: [reference, function, ll, module-adc]
status: stub
gen: e2a6fbb5f1db
---
# LL_ADC_EnableIT_EOS

**Enable interruption ADC group regular end of sequence conversions.**

```c
void LL_ADC_EnableIT_EOS(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `EOSIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
