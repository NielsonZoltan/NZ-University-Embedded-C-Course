---
tags: [reference, function, hal, module-adc]
status: stub
gen: 13a12751be2f
---
# HAL_ADC_GetState

**Return the ADC handle state.**

```c
uint32_t HAL_ADC_GetState(const ADC_HandleTypeDef *hadc);
```

## Parameters
- `hadc`: ADC handle

## Returns
ADC handle state (bitfield on 32 bits)

## Notes from ST
- ADC state machine is managed by bitfields, ADC status must be compared with states bits. For example: " if ((HAL_ADC_GetState(hadc1) & HAL_ADC_STATE_REG_BUSY) != 0UL) " " if ((HAL_ADC_GetState(hadc1) & HAL_ADC_STATE_AWD1) != 0UL) "

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
