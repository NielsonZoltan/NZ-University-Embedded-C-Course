---
tags: [reference, function, ll, module-adc]
status: stub
gen: 9b468407265d
---
# LL_ADC_IsEnabledIT_JQOVF

**Get state of interruption ADC group injected context queue overflow interrupt state (0: interrupt disabled, 1: interrupt enabled).**

```c
uint32_t LL_ADC_IsEnabledIT_JQOVF(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `IER` `JQOVFIE`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
