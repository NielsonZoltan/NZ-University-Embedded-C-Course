---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 04b958824b53
---
# LL_RCC_SetADCClockSource

**Configure ADC clock source**

```c
void LL_RCC_SetADCClockSource(uint32_t ADCxSource);
```

## Parameters
- `ADCxSource`: This parameter can be one of the following values: LL_RCC_ADC_CLKSOURCE_NONE LL_RCC_ADC_CLKSOURCE_PLLSAI1 (*) LL_RCC_ADC_CLKSOURCE_PLLSAI2 (*) LL_RCC_ADC_CLKSOURCE_SYSCLK (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR.ADCSEL]] (`CCIPR` `ADCSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
