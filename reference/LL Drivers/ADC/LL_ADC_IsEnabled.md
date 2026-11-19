---
tags: [reference, function, ll, module-adc]
status: stub
gen: e1df4925f617
---
# LL_ADC_IsEnabled

**Get the selected ADC instance enable state.**

```c
uint32_t LL_ADC_IsEnabled(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: ADC is disabled, 1: ADC is enabled.

## Notes from ST
- On this STM32 series, flag LL_ADC_FLAG_ADRDY is raised when the ADC is enabled and when conversion clock is active. (not only core clock: this ADC has a dual clock domain)

## Registers it touches
- `CR` `ADEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
