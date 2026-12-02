---
tags: [reference, function, ll, module-adc]
status: stub
gen: 96751b53126f
---
# LL_ADC_GetMultiTwoSamplingDelay

**Get ADC multimode delay between 2 sampling phases.**

```c
uint32_t LL_ADC_GetMultiTwoSamplingDelay(const ADC_Common_TypeDef *ADCxy_COMMON);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )

## Returns
Returned value can be one of the following values: (1) Parameter available only if ADC resolution is 12, 10 or 8 bits.\n (2) Parameter available only if ADC resolution is 12 or 10 bits.\n (3) Parameter available only if ADC resolution is 12 bits.

## Registers it touches
- `CCR` `DELAY`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
