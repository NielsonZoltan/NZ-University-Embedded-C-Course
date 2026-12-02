---
tags: [reference, function, ll, module-adc]
status: stub
gen: 98eca759d0de
---
# LL_ADC_INJ_IsConversionOngoing

**Get ADC group injected conversion state.**

```c
uint32_t LL_ADC_INJ_IsConversionOngoing(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: no conversion is on going on ADC group injected.

## Registers it touches
- `CR` `JADSTART`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
