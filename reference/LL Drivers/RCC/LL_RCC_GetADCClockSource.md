---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 9ed090f25765
---
# LL_RCC_GetADCClockSource

**Get ADCx clock source**

```c
uint32_t LL_RCC_GetADCClockSource(uint32_t ADCx);
```

## Parameters
- `ADCx`: This parameter can be one of the following values: LL_RCC_ADC_CLKSOURCE

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR.ADCSEL]] (`CCIPR` `ADCSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
