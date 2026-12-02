---
tags: [reference, function, ll, module-adc]
status: stub
gen: 5376798eb405
---
# LL_ADC_INJ_IsStopConversionOngoing

**Get ADC group injected command of conversion stop state**

```c
uint32_t LL_ADC_INJ_IsStopConversionOngoing(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: no command of conversion stop is on going on ADC group injected.

## Registers it touches
- `CR` `JADSTP`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
