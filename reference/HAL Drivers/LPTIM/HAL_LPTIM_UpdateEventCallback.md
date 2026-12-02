---
tags: [reference, function, hal, module-lptim]
status: stub
gen: 728baa90cffc
---
# HAL_LPTIM_UpdateEventCallback

**Repetition counter underflowed (or contains zero) and LPTIM counter overflowed callback in non-blocking mode.**

```c
void HAL_LPTIM_UpdateEventCallback(LPTIM_HandleTypeDef *hlptim);
```

## Parameters
- `hlptim`: LPTIM handle

## Returns
None

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
