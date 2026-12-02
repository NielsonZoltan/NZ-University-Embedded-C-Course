---
tags: [reference, function, ll, module-adc]
status: stub
gen: b7697fe4a9ff
---
# LL_ADC_DisableIT_EOS

**Disable interruption ADC group regular end of sequence conversions.**

```c
void LL_ADC_DisableIT_EOS(ADC_TypeDef *ADCx);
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
