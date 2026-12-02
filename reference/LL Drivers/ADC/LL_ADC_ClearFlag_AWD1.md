---
tags: [reference, function, ll, module-adc]
status: stub
gen: 540c25fff5e2
---
# LL_ADC_ClearFlag_AWD1

**Clear flag ADC analog watchdog 1.**

```c
void LL_ADC_ClearFlag_AWD1(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `ISR` `AWD1`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
