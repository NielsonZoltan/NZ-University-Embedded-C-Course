---
tags: [reference, function, ll, module-adc]
status: stub
gen: 898d2ee46d4c
---
# LL_ADC_DisableInternalRegulator

**Disable ADC internal voltage regulator.**

```c
void LL_ADC_DisableInternalRegulator(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be ADC disabled.

## Registers it touches
- `CR` `ADVREGEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
