---
tags: [reference, function, ll, module-adc]
status: stub
gen: d01b998c87d0
---
# LL_ADC_REG_GetContinuousMode

**Get ADC continuous conversion mode on ADC group regular.**

```c
uint32_t LL_ADC_REG_GetContinuousMode(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Description of ADC continuous conversion mode: - single mode: one conversion per trigger - continuous mode: after the first trigger, following conversions launched successively automatically.

## Registers it touches
- `CFGR` `CONT`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
