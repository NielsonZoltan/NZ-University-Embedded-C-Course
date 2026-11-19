---
tags: [reference, function, hal, module-lptim]
status: stub
gen: eb4f769ed46f
---
# HAL_LPTIM_ReadCompare

**Return the current Compare (Pulse) value.**

```c
uint32_t HAL_LPTIM_ReadCompare(const LPTIM_HandleTypeDef *hlptim);
```

## Parameters
- `hlptim`: LPTIM handle

## Returns
Compare value.

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
