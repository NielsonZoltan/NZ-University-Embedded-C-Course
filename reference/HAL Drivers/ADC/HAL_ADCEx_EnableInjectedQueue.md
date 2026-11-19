---
tags: [reference, function, hal, module-adc]
status: stub
gen: 2ceb04b489e9
---
# HAL_ADCEx_EnableInjectedQueue

**Enable Injected Queue**

```c
HAL_StatusTypeDef HAL_ADCEx_EnableInjectedQueue(ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
HAL status

## Notes from ST
- This function resets CFGR register JQDIS bit in order to enable the Injected Queue. JQDIS can be written only when ADSTART and JDSTART are both equal to 0 to ensure that no regular nor injected conversion is ongoing.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
