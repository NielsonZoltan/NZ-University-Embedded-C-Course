---
tags: [reference, function, ll, module-adc]
status: stub
gen: 4a666abcccbb
---
# LL_ADC_INJ_SetSequencerLength

**Set ADC group injected sequencer length and scan direction.**

```c
void LL_ADC_INJ_SetSequencerLength(ADC_TypeDef *ADCx, uint32_t SequencerNbRanks);
```

## Parameters
- `ADCx`: ADC instance
- `SequencerNbRanks`: This parameter can be one of the following values: LL_ADC_INJ_SEQ_SCAN_DISABLE LL_ADC_INJ_SEQ_SCAN_ENABLE_2RANKS LL_ADC_INJ_SEQ_SCAN_ENABLE_3RANKS LL_ADC_INJ_SEQ_SCAN_ENABLE_4RANKS

## Returns
None

## Notes from ST
- This function performs configuration of: - Sequence length: Number of ranks in the scan sequence. - Sequence direction: Unless specified in parameters, sequencer scan direction is forward (from rank 1 to rank n).
- Sequencer disabled is equivalent to sequencer of 1 rank: ADC conversion on only 1 channel.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must not be disabled. Can be enabled with or without conversion on going on either groups regular or injected.

## Registers it touches
- `JSQR` `JL`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
