---
tags: [reference, function, hal, module-adc]
status: stub
gen: 9a34b57c4a29
---
# HAL_ADCEx_InjectedPollForConversion

**Wait for injected group conversion to be completed.**

```c
HAL_StatusTypeDef HAL_ADCEx_InjectedPollForConversion(ADC_HandleTypeDef *hadc, uint32_t Timeout);
```

## Parameters
- `hadc`: ADC handle
- `Timeout`: Timeout value in millisecond.

## Returns
HAL status

## Notes from ST
- Depending on hadc->Init.EOCSelection, JEOS or JEOC is checked and cleared depending on AUTDLY bit status.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
