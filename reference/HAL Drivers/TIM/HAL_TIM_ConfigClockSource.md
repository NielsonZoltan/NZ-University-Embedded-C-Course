---
tags: [reference, function, hal, module-tim]
status: stub
gen: cde03ecdbf70
---
# HAL_TIM_ConfigClockSource

**Configures the clock source to be used**

```c
HAL_StatusTypeDef HAL_TIM_ConfigClockSource(TIM_HandleTypeDef *htim, const TIM_ClockConfigTypeDef *sClockSourceConfig);
```

## Parameters
- `htim`: TIM handle
- `sClockSourceConfig`: pointer to a TIM_ClockConfigTypeDef structure that contains the clock source information for the TIM peripheral.

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
