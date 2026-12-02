---
tags: [reference, function, hal, module-adc]
status: stub
gen: b8f0c11638e3
---
# HAL_ADC_MspDeInit

**DeInitialize the ADC MSP.**

```c
void HAL_ADC_MspDeInit(ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
None

## Notes from ST
- All ADC instances use the same core clock at RCC level, disabling the core clock reset all ADC instances).

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
