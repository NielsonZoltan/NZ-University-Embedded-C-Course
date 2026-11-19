---
tags: [reference, function, ll, module-adc]
status: stub
gen: 4dca933f544c
---
# LL_ADC_REG_StopConversion

**Stop ADC group regular conversion.**

```c
void LL_ADC_REG_StopConversion(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be enabled with conversion on going on group regular, without ADC disable command on going.

## Registers it touches
- `CR` `ADSTP`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
