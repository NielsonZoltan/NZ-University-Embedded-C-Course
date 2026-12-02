---
tags: [reference, function, hal, module-lptim]
status: stub
gen: a30084ca9c89
---
# HAL_LPTIM_OnePulse_Start_IT

**Start the LPTIM One pulse generation in interrupt mode.**

```c
HAL_StatusTypeDef HAL_LPTIM_OnePulse_Start_IT(LPTIM_HandleTypeDef *hlptim, uint32_t Period, uint32_t Pulse);
```

## Parameters
- `hlptim`: LPTIM handle
- `Period`: Specifies the Autoreload value. This parameter must be a value between 0x0001 and 0xFFFF.
- `Pulse`: Specifies the compare value. This parameter must be a value between 0x0000 and 0xFFFF.

## Returns
HAL status

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
