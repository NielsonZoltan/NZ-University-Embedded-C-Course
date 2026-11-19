---
tags: [reference, function, ll, module-adc]
status: stub
gen: f244d1fbecd7
---
# LL_ADC_INJ_StopConversion

**Stop ADC group injected conversion.**

```c
void LL_ADC_INJ_StopConversion(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be enabled with conversion on going on group injected, without ADC disable command on going.

## Registers it touches
- `CR` `JADSTP`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
