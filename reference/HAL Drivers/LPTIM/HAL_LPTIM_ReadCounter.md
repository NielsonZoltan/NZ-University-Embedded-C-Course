---
tags: [reference, function, hal, module-lptim]
status: stub
gen: d0a5b6bab6fb
---
# HAL_LPTIM_ReadCounter

**Return the current counter value.**

```c
uint32_t HAL_LPTIM_ReadCounter(const LPTIM_HandleTypeDef *hlptim);
```

## Parameters
- `hlptim`: LPTIM handle

## Returns
Counter value.

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
