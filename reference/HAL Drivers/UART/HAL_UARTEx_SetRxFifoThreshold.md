---
tags: [reference, function, hal, module-uart]
status: stub
gen: f102b4be88be
---
# HAL_UARTEx_SetRxFifoThreshold

**Set the RXFIFO threshold.**

```c
HAL_StatusTypeDef HAL_UARTEx_SetRxFifoThreshold(UART_HandleTypeDef *huart, uint32_t Threshold);
```

## Parameters
- `huart`: UART handle.
- `Threshold`: RX FIFO threshold value This parameter can be one of the following values: UART_RXFIFO_THRESHOLD_1_8 UART_RXFIFO_THRESHOLD_1_4 UART_RXFIFO_THRESHOLD_1_2 UART_RXFIFO_THRESHOLD_3_4 UART_RXFIFO_THRESHOLD_7_8 UART_RXFIFO_THRESHOLD_8_8

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
