---
tags: [reference, function, hal, module-exti]
status: stub
gen: 6ee3238bf228
---
# HAL_EXTI_GetPending

**Get interrupt pending bit of a dedicated line.**

```c
uint32_t HAL_EXTI_GetPending(EXTI_HandleTypeDef *hexti, uint32_t Edge);
```

## Parameters
- `hexti`: Exti handle.
- `Edge`: Specify which pending edge as to be checked. This parameter can be one of the following values: EXTI_TRIGGER_RISING_FALLING This parameter is kept for compatibility with other series.

## Returns
1 if interrupt is pending else 0.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
