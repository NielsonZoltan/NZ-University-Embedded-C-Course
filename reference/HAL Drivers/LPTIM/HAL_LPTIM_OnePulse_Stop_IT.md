---
tags: [reference, function, hal, module-lptim]
status: stub
gen: a273ed2516cf
---
# HAL_LPTIM_OnePulse_Stop_IT

**Stop the LPTIM One pulse generation in interrupt mode.**

```c
HAL_StatusTypeDef HAL_LPTIM_OnePulse_Stop_IT(LPTIM_HandleTypeDef *hlptim);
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
