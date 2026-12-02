---
tags: [reference, function, hal, module-exti]
status: stub
gen: 784ae9265b66
---
# HAL_EXTI_ClearPending

**Clear interrupt pending bit of a dedicated line.**

```c
void HAL_EXTI_ClearPending(EXTI_HandleTypeDef *hexti, uint32_t Edge);
```

## Parameters
- `hexti`: Exti handle.
- `Edge`: Specify which pending edge as to be clear. This parameter can be one of the following values: EXTI_TRIGGER_RISING_FALLING This parameter is kept for compatibility with other series.

## Returns
None.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
