---
tags: [reference, function, hal, module-lptim]
status: stub
gen: 0eed072b16f4
---
# HAL_LPTIM_ReadAutoReload

**Return the current Autoreload (Period) value.**

```c
uint32_t HAL_LPTIM_ReadAutoReload(const LPTIM_HandleTypeDef *hlptim);
```

## Parameters
- `hlptim`: LPTIM handle

## Returns
Autoreload value.

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
