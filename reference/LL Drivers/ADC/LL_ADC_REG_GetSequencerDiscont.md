---
tags: [reference, function, ll, module-adc]
status: stub
gen: 6dcd3edc6435
---
# LL_ADC_REG_GetSequencerDiscont

**Get ADC group regular sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks.**

```c
uint32_t LL_ADC_REG_GetSequencerDiscont(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CFGR` `DISCNUM`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
