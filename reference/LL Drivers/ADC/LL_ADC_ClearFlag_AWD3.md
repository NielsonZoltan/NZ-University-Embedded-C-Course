---
tags: [reference, function, ll, module-adc]
status: stub
gen: f4bd6e9eb7f3
---
# LL_ADC_ClearFlag_AWD3

**Clear flag ADC analog watchdog 3.**

```c
void LL_ADC_ClearFlag_AWD3(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `ISR` `AWD3`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
