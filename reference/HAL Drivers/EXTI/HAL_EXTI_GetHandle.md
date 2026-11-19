---
tags: [reference, function, hal, module-exti]
status: stub
gen: 2828221d4c11
---
# HAL_EXTI_GetHandle

**Store line number as handle private field.**

```c
HAL_StatusTypeDef HAL_EXTI_GetHandle(EXTI_HandleTypeDef *hexti, uint32_t ExtiLine);
```

## Parameters
- `hexti`: Exti handle.
- `ExtiLine`: Exti line number. This parameter can be from 0 to @ref EXTI_LINE_NB.

## Returns
HAL Status.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
