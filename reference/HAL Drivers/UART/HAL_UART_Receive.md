---
tags: [reference, function, hal, module-uart]
status: stub
gen: 1576a5898d38
---
# HAL_UART_Receive

**Receive an amount of data in blocking mode.**

```c
HAL_StatusTypeDef HAL_UART_Receive(UART_HandleTypeDef *huart, uint8_t *pData, uint16_t Size, uint32_t Timeout);
```

## Parameters
- `huart`: UART handle.
- `pData`: Pointer to data buffer (u8 or u16 data elements).
- `Size`: Amount of data elements (u8 or u16) to be received.
- `Timeout`: Timeout duration.

## Returns
HAL status

## Notes from ST
- When UART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of u16. In this case, Size must indicate the number of u16 available through pData.
- When FIFO mode is enabled, the RXFNE flag is set as long as the RXFIFO is not empty. Read operations from the RDR register are performed when RXFNE flag is set. From hardware perspective, RXFNE flag and RXNE are mapped on the same bit-field.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
