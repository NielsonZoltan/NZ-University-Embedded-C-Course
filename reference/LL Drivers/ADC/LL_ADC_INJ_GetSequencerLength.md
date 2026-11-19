---
tags: [reference, function, ll, module-adc]
status: stub
gen: 3f2b3f7288a5
---
# LL_ADC_INJ_GetSequencerLength

**Get ADC group injected sequencer length and scan direction.**

```c
uint32_t LL_ADC_INJ_GetSequencerLength(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- This function retrieves: - Sequence length: Number of ranks in the scan sequence. - Sequence direction: Unless specified in parameters, sequencer scan direction is forward (from rank 1 to rank n).
- Sequencer disabled is equivalent to sequencer of 1 rank: ADC conversion on only 1 channel.

## Registers it touches
- `JSQR` `JL`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
