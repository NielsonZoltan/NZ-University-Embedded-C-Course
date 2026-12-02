---
tags: [reference, function, ll, module-adc]
status: stub
gen: b4f10ff3292c
---
# LL_ADC_EnableInternalRegulator

**Enable ADC instance internal voltage regulator.**

```c
void LL_ADC_EnableInternalRegulator(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, after ADC internal voltage regulator enable, a delay for ADC internal voltage regulator stabilization is required before performing a ADC calibration or ADC enable. Refer to device datasheet, parameter tADCVREG_STUP. Refer to literal @ref LL_ADC_DELAY_INTERNAL_REGUL_STAB_US.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be ADC disabled.

## Registers it touches
- `CR` `ADVREGEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
