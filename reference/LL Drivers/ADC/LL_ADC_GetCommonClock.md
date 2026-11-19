---
tags: [reference, function, ll, module-adc]
status: stub
gen: 3d99786526d3
---
# LL_ADC_GetCommonClock

**Get parameter common to several ADC: Clock source and prescaler.**

```c
uint32_t LL_ADC_GetCommonClock(const ADC_Common_TypeDef *ADCxy_COMMON);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CCR` `PRESC`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
