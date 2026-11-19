---
tags: [reference, function, hal, module-uart]
status: stub
gen: 438b5e63e7ff
---
# HAL_UART_Init

**Initialize the UART mode according to the specified parameters in the UART_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_UART_Init(UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
