---
tags: [reference, function, hal, module-tim]
status: stub
gen: b9d26761f8c3
---
# HAL_TIM_Base_Init

**Initializes the TIM Time base Unit according to the specified parameters in the TIM_HandleTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_TIM_Base_Init(TIM_HandleTypeDef *htim);
```

## Parameters
- `htim`: TIM Base handle

## Returns
HAL status

## Notes from ST
- Switching from Center Aligned counter mode to Edge counter mode (or reverse) requires a timer reset to avoid unexpected direction due to DIR bit readonly in center aligned mode. Ex: call @ref HAL_TIM_Base_DeInit() before HAL_TIM_Base_Init()

## Related
- [[HAL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tim.c`
