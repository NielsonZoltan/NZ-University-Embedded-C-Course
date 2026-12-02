---
tags: [reference, function, ll, module-adc]
status: stub
gen: 779c14b5ed53
---
# LL_ADC_IsDeepPowerDownEnabled

**Get the selected ADC instance deep power down state.**

```c
uint32_t LL_ADC_IsDeepPowerDownEnabled(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
0: deep power down is disabled, 1: deep power down is enabled.

## Registers it touches
- `CR` `DEEPPWD`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
