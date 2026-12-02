---
tags: [reference, function, hal, module-exti]
status: stub
gen: c752902113f1
---
# HAL_EXTI_ClearConfigLine

**Clear whole configuration of a dedicated Exti line.**

```c
HAL_StatusTypeDef HAL_EXTI_ClearConfigLine(EXTI_HandleTypeDef *hexti);
```

## Parameters
- `hexti`: Exti handle.

## Returns
HAL Status.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
