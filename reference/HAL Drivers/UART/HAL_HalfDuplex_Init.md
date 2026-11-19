---
tags: [reference, function, hal, module-uart]
status: stub
gen: 86dcc1015a25
---
# HAL_HalfDuplex_Init

**Initialize the half-duplex mode according to the specified parameters in the UART_InitTypeDef and creates the associated handle.**

```c
HAL_StatusTypeDef HAL_HalfDuplex_Init(UART_HandleTypeDef *huart);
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
