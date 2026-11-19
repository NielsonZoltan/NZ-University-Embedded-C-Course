---
tags: [reference, function, hal, module-uart]
status: stub
gen: 222a247c61cb
---
# HAL_UARTEx_DisableClockStopMode

**Disable UART Clock when in Stop Mode.**

```c
HAL_StatusTypeDef HAL_UARTEx_DisableClockStopMode(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
