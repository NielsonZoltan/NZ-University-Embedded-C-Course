---
tags: [reference, function, hal, module-adc]
status: stub
gen: 6abc60412ee8
---
# HAL_ADC_GetError

**Return the ADC error code.**

```c
uint32_t HAL_ADC_GetError(const ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
ADC error code (bitfield on 32 bits)

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
