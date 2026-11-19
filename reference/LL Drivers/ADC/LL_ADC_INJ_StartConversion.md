---
tags: [reference, function, ll, module-adc]
status: stub
gen: 90b88686a1c5
---
# LL_ADC_INJ_StartConversion

**Start ADC group injected conversion.**

```c
void LL_ADC_INJ_StartConversion(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, this function is relevant for both internal trigger (SW start) and external trigger: - If ADC trigger has been set to software start, ADC conversion starts immediately. - If ADC trigger has been set to external trigger, ADC conversion will start at next trigger event (on the selected trigger edge) following the ADC start conversion command.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be enabled without conversion on going on group injected, without conversion stop command on going on group injected, without ADC disable command on going.

## Registers it touches
- `CR` `JADSTART`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
