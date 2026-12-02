---
tags: [reference, function, hal, module-uart]
status: stub
gen: 6cae568dec99
---
# HAL_UART_GetState

**Return the UART handle state.**

```c
HAL_UART_StateTypeDef HAL_UART_GetState(const UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: Pointer to a UART_HandleTypeDef structure that contains the configuration information for the specified UART.

## Returns
HAL state

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
