---
tags: [reference, function, ll, module-adc]
status: stub
gen: 305134668735
---
# LL_ADC_IsInternalRegulatorEnabled

**Get the selected ADC instance internal voltage regulator state.**

```c
uint32_t LL_ADC_IsInternalRegulatorEnabled(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: internal regulator is disabled, 1: internal regulator is enabled.

## Registers it touches
- `CR` `ADVREGEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
