---
tags: [reference, function, hal, module-lptim]
status: stub
gen: 3b47fe44e171
---
# HAL_LPTIM_Init

**Initialize the LPTIM according to the specified parameters in the LPTIM_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_LPTIM_Init(LPTIM_HandleTypeDef *hlptim);
```

## Parameters
- `hlptim`: LPTIM handle

## Returns
HAL status

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
