---
tags: [reference, function, ll, module-adc]
status: stub
gen: 60b4928b031c
---
# LL_ADC_ClearFlag_AWD2

**Clear flag ADC analog watchdog 2.**

```c
void LL_ADC_ClearFlag_AWD2(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `ISR` `AWD2`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
