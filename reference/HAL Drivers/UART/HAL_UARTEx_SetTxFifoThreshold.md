---
tags: [reference, function, hal, module-uart]
status: stub
gen: aaac9f1eda0f
---
# HAL_UARTEx_SetTxFifoThreshold

**Set the TXFIFO threshold.**

```c
HAL_StatusTypeDef HAL_UARTEx_SetTxFifoThreshold(UART_HandleTypeDef *huart, uint32_t Threshold);
```

## Parameters
- `huart`: UART handle.
- `Threshold`: TX FIFO threshold value This parameter can be one of the following values: UART_TXFIFO_THRESHOLD_1_8 UART_TXFIFO_THRESHOLD_1_4 UART_TXFIFO_THRESHOLD_1_2 UART_TXFIFO_THRESHOLD_3_4 UART_TXFIFO_THRESHOLD_7_8 UART_TXFIFO_THRESHOLD_8_8

## Returns
HAL status

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
