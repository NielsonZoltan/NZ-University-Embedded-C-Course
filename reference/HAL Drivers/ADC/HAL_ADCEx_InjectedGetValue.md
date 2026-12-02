---
tags: [reference, function, hal, module-adc]
status: stub
gen: ca69b329c39e
---
# HAL_ADCEx_InjectedGetValue

**Get ADC injected group conversion result.**

```c
uint32_t HAL_ADCEx_InjectedGetValue(const ADC_HandleTypeDef *hadc, uint32_t InjectedRank);
```

## Parameters
- `hadc`: ADC handle
- `InjectedRank`: the converted ADC injected rank. This parameter can be one of the following values: ADC_INJECTED_RANK_1 ADC group injected rank 1 ADC_INJECTED_RANK_2 ADC group injected rank 2 ADC_INJECTED_RANK_3 ADC group injected rank 3 ADC_INJECTED_RANK_4 ADC group injected rank 4

## Returns
ADC group injected conversion data

## Notes from ST
- Reading register JDRx automatically clears ADC flag JEOC (ADC group injected end of unitary conversion).
- This function does not clear ADC flag JEOS (ADC group injected end of sequence conversion) Occurrence of flag JEOS rising: - If sequencer is composed of 1 rank, flag JEOS is equivalent to flag JEOC. - If sequencer is composed of several ranks, during the scan sequence flag JEOC only is raised, at the end of the scan sequence both flags JEOC and EOS are raised. Flag JEOS must not be cleared by this function because it would not be compliant with low power features (feature low power auto-wait, not available on all STM32 series). To clear this flag, either use function: in programming model IT: @ref HAL_ADC_IRQHandler(), in programming model polling: @ref HAL_ADCEx_InjectedPollForConversion() or @ref __HAL_ADC_CLEAR_FLAG(&hadc, ADC_FLAG_JEOS).

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
