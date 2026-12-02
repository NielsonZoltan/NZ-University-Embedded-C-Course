---
tags: [reference, function, ll, module-adc]
status: stub
gen: f43a1b6ec650
---
# LL_ADC_DisableIT_AWD2

**Disable interruption ADC analog watchdog 2.**

```c
void LL_ADC_DisableIT_AWD2(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `AWD2IE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
