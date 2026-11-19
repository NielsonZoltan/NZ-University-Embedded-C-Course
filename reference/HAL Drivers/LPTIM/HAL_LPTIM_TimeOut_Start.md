---
tags: [reference, function, hal, module-lptim]
status: stub
gen: 32bc25fbf914
---
# HAL_LPTIM_TimeOut_Start

**Start the Timeout function.**

```c
HAL_StatusTypeDef HAL_LPTIM_TimeOut_Start(LPTIM_HandleTypeDef *hlptim, uint32_t Period, uint32_t Timeout);
```

## Parameters
- `hlptim`: LPTIM handle
- `Period`: Specifies the Autoreload value. This parameter must be a value between 0x0001 and 0xFFFF.
- `Timeout`: Specifies the TimeOut value to reset the counter. This parameter must be a value between 0x0000 and 0xFFFF.

## Returns
HAL status

## Notes from ST
- The first trigger event will start the timer, any successive trigger event will reset the counter and the timer restarts.

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
