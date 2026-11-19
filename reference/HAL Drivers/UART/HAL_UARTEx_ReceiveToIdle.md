---
tags: [reference, function, hal, module-uart]
status: stub
gen: 718420d4a216
---
# HAL_UARTEx_ReceiveToIdle

**Receive an amount of data in blocking mode till either the expected number of data is received or an IDLE event occurs.**

```c
HAL_StatusTypeDef HAL_UARTEx_ReceiveToIdle(UART_HandleTypeDef *huart, uint8_t *pData, uint16_t Size, uint16_t *RxLen, uint32_t Timeout);
```

## Parameters
- `huart`: UART handle.
- `pData`: Pointer to data buffer (uint8_t or uint16_t data elements).
- `Size`: Amount of data elements (uint8_t or uint16_t) to be received.
- `RxLen`: Number of data elements finally received (could be lower than Size, in case reception ends on IDLE event)
- `Timeout`: Timeout duration expressed in ms (covers the whole reception sequence).

## Returns
HAL status

## Notes from ST
- HAL_OK is returned if reception is completed (expected number of data has been received) or if reception is stopped after IDLE event (less than the expected number of data has been received) In this case, RxLen output parameter indicates number of data available in reception buffer.
- When UART parity is not enabled (PCE = 0), and Word Length is configured to 9 bits (M1-M0 = 01), the received data is handled as a set of uint16_t. In this case, Size must indicate the number of uint16_t available through pData.
- When FIFO mode is enabled, the RXFNE flag is set as long as the RXFIFO is not empty. Read operations from the RDR register are performed when RXFNE flag is set. From hardware perspective, RXFNE flag and RXNE are mapped on the same bit-field.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
