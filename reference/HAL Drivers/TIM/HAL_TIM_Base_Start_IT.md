---
tags: [reference, function, hal, module-tim]
status: stub
gen: a7a1e6db7732
---
# HAL_TIM_Base_Start_IT

**Starts the TIM Base generation in interrupt mode.**

```c
HAL_StatusTypeDef HAL_TIM_Base_Start_IT(TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Base handle

## Returns
HAL status

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
