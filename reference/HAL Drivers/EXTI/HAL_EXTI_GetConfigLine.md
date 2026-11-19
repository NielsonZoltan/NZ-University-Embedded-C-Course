---
tags: [reference, function, hal, module-exti]
status: stub
gen: 64af9bb73b56
---
# HAL_EXTI_GetConfigLine

**Get configuration of a dedicated Exti line.**

```c
HAL_StatusTypeDef HAL_EXTI_GetConfigLine(EXTI_HandleTypeDef *hexti, EXTI_ConfigTypeDef *pExtiConfig);
```

## Parameters
- `hexti`: Exti handle.
- `pExtiConfig`: Pointer on structure to store Exti configuration.

## Returns
HAL Status.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
