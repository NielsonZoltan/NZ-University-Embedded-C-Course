---
tags: [reference, function, hal, module-exti]
status: stub
gen: ff009cfdb504
---
# HAL_EXTI_SetConfigLine

**Set configuration of a dedicated Exti line.**

```c
HAL_StatusTypeDef HAL_EXTI_SetConfigLine(EXTI_HandleTypeDef *hexti, EXTI_ConfigTypeDef *pExtiConfig);
```

## Parameters
- `hexti`: Exti handle.
- `pExtiConfig`: Pointer on EXTI configuration to be set.

## Returns
HAL Status.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
