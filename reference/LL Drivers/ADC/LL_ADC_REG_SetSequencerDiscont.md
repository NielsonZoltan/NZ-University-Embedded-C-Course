---
tags: [reference, function, ll, module-adc]
status: stub
gen: f614c931c779
---
# LL_ADC_REG_SetSequencerDiscont

**Set ADC group regular sequencer discontinuous mode: sequence subdivided and scan conversions interrupted every selected number of ranks.**

```c
void LL_ADC_REG_SetSequencerDiscont(ADC_TypeDef *ADCx, uint32_t SeqDiscont);
```

## Parameters
- `ADCx`: ADC instance
- `SeqDiscont`: This parameter can be one of the following values: LL_ADC_REG_SEQ_DISCONT_DISABLE LL_ADC_REG_SEQ_DISCONT_1RANK LL_ADC_REG_SEQ_DISCONT_2RANKS LL_ADC_REG_SEQ_DISCONT_3RANKS LL_ADC_REG_SEQ_DISCONT_4RANKS LL_ADC_REG_SEQ_DISCONT_5RANKS LL_ADC_REG_SEQ_DISCONT_6RANKS LL_ADC_REG_SEQ_DISCONT_7RANKS LL_ADC_REG_SEQ_DISCONT_8RANKS

## Returns
None

## Notes from ST
- It is not possible to enable both ADC group regular continuous mode and sequencer discontinuous mode.
- It is not possible to enable both ADC auto-injected mode and ADC group regular sequencer discontinuous mode.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on group regular.

## Registers it touches
- `CFGR` `DISCNUM`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
