---
tags: [reference, function, ll, module-adc]
status: stub
gen: 58c32ecfd4d2
---
# LL_ADC_IsEnabledIT_JEOS

**Get state of interruption ADC group injected end of sequence conversions (0: interrupt disabled, 1: interrupt enabled).**

```c
uint32_t LL_ADC_IsEnabledIT_JEOS(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `IER` `JEOSIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
