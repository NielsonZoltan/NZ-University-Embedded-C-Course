---
tags: [reference, function, ll, module-adc]
status: stub
gen: 22762864dc72
---
# LL_ADC_INJ_GetQueueMode

**Get ADC group injected context queue mode.**

```c
uint32_t LL_ADC_INJ_GetQueueMode(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CFGR` `JQDIS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
