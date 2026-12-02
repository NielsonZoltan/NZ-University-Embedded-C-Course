---
tags: [reference, function, hal, module-uart]
status: stub
gen: 2b3e6cf1be2f
---
# HAL_HalfDuplex_EnableTransmitter

**Enable the UART transmitter and disable the UART receiver.**

```c
HAL_StatusTypeDef HAL_HalfDuplex_EnableTransmitter(UART_HandleTypeDef *huart);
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
