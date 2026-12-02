---
tags: [reference, function, ll, module-adc]
status: stub
gen: e965c43f1238
---
# LL_ADC_REG_IsConversionOngoing

**Get ADC group regular conversion state.**

```c
uint32_t LL_ADC_REG_IsConversionOngoing(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: no conversion is on going on ADC group regular.

## Registers it touches
- `CR` `ADSTART`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
