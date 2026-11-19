---
tags: [reference, function, ll, module-adc]
status: stub
gen: e0e5170a314a
---
# LL_ADC_DisableIT_AWD1

**Disable interruption ADC analog watchdog 1.**

```c
void LL_ADC_DisableIT_AWD1(ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
None

## Registers it touches
- `IER` `AWD1IE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
