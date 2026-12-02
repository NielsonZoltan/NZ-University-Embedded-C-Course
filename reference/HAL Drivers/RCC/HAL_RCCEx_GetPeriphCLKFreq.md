---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 5282cc250d37
---
# HAL_RCCEx_GetPeriphCLKFreq

**Return the peripheral clock frequency for peripherals with clock source from PLLSAIs**

```c
uint32_t HAL_RCCEx_GetPeriphCLKFreq(uint32_t PeriphClk);
```

## Parameters
- `PeriphClk`: Peripheral clock identifier This parameter can be one of the following values: RCC_PERIPHCLK_RTC RTC peripheral clock RCC_PERIPHCLK_ADC ADC peripheral clock

## Returns
Frequency in Hz

## Notes from ST
- Return 0 if peripheral clock identifier not managed by this API

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
