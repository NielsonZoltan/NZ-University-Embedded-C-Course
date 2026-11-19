---
tags: [reference, function, ll, module-adc]
status: stub
gen: 0a7b2bb6d50e
---
# LL_ADC_GetOffsetState

**Get for the ADC selected offset instance 1, 2, 3 or 4: offset state disabled or enabled.**

```c
uint32_t LL_ADC_GetOffsetState(const ADC_TypeDef *ADCx, uint32_t Offsety);
```

## Parameters
- `ADCx`: ADC instance
- `Offsety`: This parameter can be one of the following values: LL_ADC_OFFSET_1 LL_ADC_OFFSET_2 LL_ADC_OFFSET_3 LL_ADC_OFFSET_4

## Returns
Returned value can be one of the following values:

## Registers it touches
- `OFR4` `OFFSET4_EN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
