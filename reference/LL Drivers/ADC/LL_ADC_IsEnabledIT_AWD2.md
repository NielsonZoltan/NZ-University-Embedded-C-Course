---
tags: [reference, function, ll, module-adc]
status: stub
gen: f70fb439a5c8
---
# LL_ADC_IsEnabledIT_AWD2

**Get state of interruption Get ADC analog watchdog 2 (0: interrupt disabled, 1: interrupt enabled).**

```c
uint32_t LL_ADC_IsEnabledIT_AWD2(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `IER` `AWD2IE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
