---
tags: [reference, function, ll, module-adc]
status: stub
gen: 440cfff0e60d
---
# LL_ADC_Disable

**Disable the selected ADC instance.**

```c
void LL_ADC_Disable(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be not disabled. Must be enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CR` `ADDIS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
