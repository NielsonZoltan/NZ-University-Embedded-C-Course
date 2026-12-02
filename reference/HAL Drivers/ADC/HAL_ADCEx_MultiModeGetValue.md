---
tags: [reference, function, hal, module-adc]
status: stub
gen: 5adff35d12d1
---
# HAL_ADCEx_MultiModeGetValue

**Return the last ADC Master and Slave regular conversions results when in multimode configuration.**

```c
uint32_t HAL_ADCEx_MultiModeGetValue(const ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle of ADC Master (handle of ADC Slave must not be used)

## Returns
The converted data values.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc_ex.c`
