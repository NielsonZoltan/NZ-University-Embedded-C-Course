---
tags: [reference, function, ll, module-adc]
status: stub
gen: fe8b76745ad3
---
# LL_ADC_REG_GetTriggerEdge

**Get ADC group regular conversion trigger polarity.**

```c
uint32_t LL_ADC_REG_GetTriggerEdge(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Applicable only for trigger source set to external trigger.

## Registers it touches
- `CFGR` `EXTEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
