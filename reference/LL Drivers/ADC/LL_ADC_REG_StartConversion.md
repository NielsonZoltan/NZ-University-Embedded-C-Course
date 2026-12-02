---
tags: [reference, function, ll, module-adc]
status: stub
gen: 0359efbd7759
---
# LL_ADC_REG_StartConversion

**Start ADC group regular conversion.**

```c
void LL_ADC_REG_StartConversion(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, this function is relevant for both internal trigger (SW start) and external trigger: - If ADC trigger has been set to software start, ADC conversion starts immediately. - If ADC trigger has been set to external trigger, ADC conversion will start at next trigger event (on the selected trigger edge) following the ADC start conversion command.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be enabled without conversion on going on group regular, without conversion stop command on going on group regular, without ADC disable command on going.

## Registers it touches
- `CR` `ADSTART`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
