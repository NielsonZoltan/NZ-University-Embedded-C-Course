---
tags: [reference, function, ll, module-adc]
status: stub
gen: bb8d9daa5ace
---
# LL_ADC_ClearFlag_ADRDY

**Clear flag ADC ready.**

```c
void LL_ADC_ClearFlag_ADRDY(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Notes from ST
- On this STM32 series, flag LL_ADC_FLAG_ADRDY is raised when the ADC is enabled and when conversion clock is active. (not only core clock: this ADC has a dual clock domain)

## Registers it touches
- `ISR` `ADRDY`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
