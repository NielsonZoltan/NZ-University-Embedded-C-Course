---
tags: [reference, function, ll, module-rcc]
status: stub
gen: a824a88afc99
---
# LL_RCC_GetADCClockFreq

**Return ADCx clock frequency**

```c
uint32_t LL_RCC_GetADCClockFreq(uint32_t ADCxSource);
```

## Parameters
- `ADCxSource`: This parameter can be one of the following values: LL_RCC_ADC_CLKSOURCE

## Returns
ADC clock frequency (in Hz) - @ref LL_RCC_PERIPH_FREQUENCY_NO indicates that oscillator (MSI) or PLL is not ready - @ref LL_RCC_PERIPH_FREQUENCY_NA indicates that no clock source selected

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
