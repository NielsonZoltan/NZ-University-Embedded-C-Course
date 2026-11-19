---
tags: [reference, function, ll, module-adc]
status: stub
gen: 11ddb7fffcf3
---
# LL_ADC_INJ_SetSequencerDiscont

**Set ADC group injected sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks.**

```c
void LL_ADC_INJ_SetSequencerDiscont(ADC_TypeDef *ADCx, uint32_t SeqDiscont);
```

## Parameters
- `ADCx`: ADC instance
- `SeqDiscont`: This parameter can be one of the following values: LL_ADC_INJ_SEQ_DISCONT_DISABLE LL_ADC_INJ_SEQ_DISCONT_1RANK

## Returns
None

## Notes from ST
- It is not possible to enable both ADC group injected auto-injected mode and sequencer discontinuous mode.

## Registers it touches
- `CFGR` `JDISCEN`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
