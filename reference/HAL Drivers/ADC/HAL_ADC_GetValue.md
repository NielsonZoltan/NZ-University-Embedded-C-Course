---
tags: [reference, function, hal, module-adc]
status: stub
gen: c520c99c0895
---
# HAL_ADC_GetValue

**Get ADC regular group conversion result.**

```c
uint32_t HAL_ADC_GetValue(const ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
ADC group regular conversion data

## Notes from ST
- Reading register DR automatically clears ADC flag EOC (ADC group regular end of unitary conversion).
- This function does not clear ADC flag EOS (ADC group regular end of sequence conversion). Occurrence of flag EOS rising: - If sequencer is composed of 1 rank, flag EOS is equivalent to flag EOC. - If sequencer is composed of several ranks, during the scan sequence flag EOC only is raised, at the end of the scan sequence both flags EOC and EOS are raised. To clear this flag, either use function: in programming model IT: @ref HAL_ADC_IRQHandler(), in programming model polling: @ref HAL_ADC_PollForConversion() or @ref __HAL_ADC_CLEAR_FLAG(&hadc, ADC_FLAG_EOS).

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
