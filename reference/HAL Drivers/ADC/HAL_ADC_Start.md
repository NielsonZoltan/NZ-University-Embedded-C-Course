---
tags: [reference, function, hal, module-adc]
status: stub
gen: e5e394727d66
---
# HAL_ADC_Start

**Enable ADC, start conversion of regular group.**

```c
HAL_StatusTypeDef HAL_ADC_Start(ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
HAL status

## Notes from ST
- Interruptions enabled in this function: None.
- Case of multimode enabled (when multimode feature is available): if ADC is Slave, ADC is enabled but conversion is not started, if ADC is master, ADC is enabled and multimode conversion is started.

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
